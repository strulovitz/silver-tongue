"""A clock-free Live/Wire/Phone oracle for synthetic fixtures, not a microphone service."""
from dataclasses import dataclass, field
from math import isfinite, sqrt
from collections import Counter
import re


def split_frames(voiced, silence=6, maximum=120, minimum=4):
    """Indices into 100ms blocks. End exclusive. Preserve internal, trim trailing pauses."""
    if not 0 < minimum <= maximum or not 0 < silence <= maximum:
        raise ValueError('Bad segment policy')
    start = last = None
    for i, speech in enumerate(voiced):
        if speech:
            if start is None:
                start = i
            last = i
        if start is not None and (i-last >= silence or i+1-start >= maximum):
            if last+1-start >= minimum:
                yield start, last+1
            start = last = None
    if start is not None and last+1-start >= minimum:
        yield start, last+1


def pool(rows, mask):
    if not rows or len(rows) != len(mask) or not any(mask) or not all(x in (0, 1) for x in mask):
        raise ValueError('Invalid mask')
    if any(len(row) != len(rows[0]) for row in rows):
        raise ValueError('Ragged model output')
    values = [sum(x for x, keep in zip(column, mask) if keep)/sum(mask) for column in zip(*rows)]
    norm = sqrt(sum(x*x for x in values))
    if not norm or not isfinite(norm):
        raise ValueError('Unusable embedding')
    return tuple(x/norm for x in values)


def nearest(queries, index, count=3):
    """index: (moment id or None for background, normalized vector)."""
    best = {}
    for q in queries:
        for key, row in index:
            sim = sum(a*b for a, b in zip(q, row, strict=True))
            if not isfinite(sim):
                raise ValueError('Bad similarity')
            best[key] = max(best.get(key, float('-inf')), sim)
    ordered = sorted((k for k in best if k is not None), key=lambda k: (-best[k], k))[:count]
    hit = ordered[0] if ordered and best[ordered[0]] > best.get(None, float('-inf')) else None
    return hit, ordered


def words(s):
    return Counter(re.findall(r"[a-z0-9]+(?:'[a-z]+)?", s.lower().replace('’', "'")))


def distractions(sheet, query, exclude):
    """Word-overlap decoys for human drills only; not a substitute for MiniLM."""
    q = words(query)
    rows = []
    for m in sheet['moments']:
        if m['id'] == exclude:
            continue
        common = q & words(m['cue'])
        overlap = sum(common.values()) / max(1, sum((q | words(m['cue'])).values()))
        rows.append((-overlap, m['id'], sorted(common)))
    return sorted(rows)[:2]


def valid(data, keys):
    if not isinstance(data, dict) or not isinstance(data.get('lines'), dict):
        return False
    lines = data['lines']
    return (len(keys) == 4 and lines.keys() == set(keys) and isinstance(data.get('best'), str)
            and data['best'] in lines and all(isinstance(s, str) and 0 < len(s.split()) <= 14
                                             and '\n' not in s for s in lines.values()))


def packet(n, kind, source):
    return {'type': 'lines', 'n': n, 'kind': kind, 'best': source['best'], 'lines': dict(source['lines'])}


@dataclass
class Session:
    sheet: dict
    epoch: int = 0
    state: str = 'idle'
    n: int = 0
    recent: list = field(default_factory=list)
    current: dict | None = None
    waiting: bool = False

    @property
    def keys(self):
        return [t['key'] for t in self.sheet['tones']]

    def start(self):
        if self.state != 'idle':
            raise ValueError('Already started')
        self.epoch += 1
        self.state = 'session'

    def pause(self):
        if self.state != 'session':
            raise ValueError('Pause out of order')
        self.state = 'paused'
        self.epoch += 1
        self.waiting = False

    def resume(self):
        if self.state != 'paused':
            raise ValueError('Resume out of order')
        self.state = 'session'

    def hear(self, sentence, match=None):
        if self.state != 'session' or not sentence.strip():
            raise ValueError('No active input')
        if match is not None and not valid(match, self.keys):
            raise ValueError('Corrupt match')
        self.n += 1
        self.recent = (self.recent + [sentence])[-12:]
        self.waiting = True
        self.current = (packet(self.n, 'instant', match) if match is not None
                        else {'type': 'pending', 'n': self.n})
        return (self.epoch, self.n), self.snapshot()

    def snapshot(self):
        if not self.n:
            return []
        return [{'type': 'heard', 'n': self.n, 'text': self.recent[-1]}, self.current]

    def finish(self, ticket, result):
        if self.state != 'session' or not self.waiting or ticket != (self.epoch, self.n):
            return []
        self.waiting = False
        if valid(result, self.keys):
            self.current = packet(self.n, 'refined', result)
        elif self.current['type'] == 'pending':
            fallback = {k: self.sheet['last_resort'][k][(self.n-1) % len(self.sheet['last_resort'][k])] for k in self.keys}
            self.current = packet(self.n, 'last_resort', {'lines': fallback, 'best': self.keys[0]})
        else:
            return []
        return [self.current]

    def end(self):
        self.epoch += 1
        self.recent.clear()
        self.current = None
        self.n = 0
        self.waiting = False
        self.state = 'idle'
        return {'type': 'session_ended'}


@dataclass
class Display:
    keys: list
    n: int = 0
    heard: str = ''
    lines: dict | None = None
    active: bool = True

    def accept(self, frame):
        if frame.get('type') == 'session_ended':
            self.n, self.heard, self.lines, self.active = 0, '', None, False
            return
        n, kind = frame.get('n'), frame.get('type')
        if not self.active or type(n) is not int or n < 1 or n < self.n:
            return
        if kind == 'lines':
            if frame.get('kind') not in ('refined', 'instant', 'last_resort') or not valid(frame, self.keys):
                return
            if self.lines and self.lines['n'] == n and self.lines['kind'] == 'refined':
                return
            self.lines = frame
        elif kind == 'heard' and isinstance(frame.get('text'), str):
            self.heard = frame['text']
        elif kind != 'pending':
            return
        if n > self.n and kind != 'heard':
            self.heard = ''
        self.n = n

    def choices(self):
        if not self.lines or self.lines['n'] != self.n:
            return []
        order = sorted(self.keys, key=lambda k: k != self.lines['best'])
        return [(k, self.lines['lines'][k]) for k in order]


def whisper(display, route, pressed, last=None):
    choices = display.choices()
    if not choices or route not in ('wired_headset', 'usb_headset', 'bluetooth_headset'):
        return None
    index = 0
    if last and last[:2] == (display.n, display.lines['kind']) and 0 <= pressed-last[2] <= 5000:
        index = (last[3]+1) % len(choices)
    return (display.n, display.lines['kind'], pressed, index), choices[index]


def accept_pcm(state, source, payload):
    return state == 'session' and source == 'phone' and type(payload) is bytes and len(payload) == 3200
