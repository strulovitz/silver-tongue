"""Offline audit and coordination primitives. No settings, accounts or model calls."""
from collections import Counter
from dataclasses import dataclass, field
from hashlib import sha256
import json
from pathlib import Path
import re
from threading import Lock

from engine.validators import validate_cheatsheet

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / 'events/sample-meeting'


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(',', ':')).encode()


def digest(obj):
    return sha256(canonical(obj)).hexdigest()


def sample():
    doc = json.loads((SAMPLE / 'cheatsheet.json').read_text())
    validate_cheatsheet(doc)
    keys = [x['key'] for x in doc['tones']]
    if len(keys) != 4 or len(set(keys)) != 4:
        raise ValueError('Need four distinct tones')
    ids = [m['id'] for m in doc['moments']]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Empty or ambiguous moment index')
    return doc


def under_limit(cuts, turns):
    if not 0 <= cuts <= turns or not turns:
        raise ValueError('No usable denominator')
    return 5 * cuts < turns


def audit():
    report = (SAMPLE / 'TUNING-REPORT.txt').read_text()
    rows = []
    for block in re.split('(?m)^RUN ', report)[1:]:
        run = block.split(':', 1)[0]
        speakers = re.findall(r'(?m)^([^:\n]+): turns=(\d+), cuts=(\d+)$', block)
        if len(speakers) != 5 or len({p for p, _, _ in speakers}) != 5:
            raise ValueError(f'Incomplete counts in {run}')
        for who, turns, cuts in speakers:
            rows.append((run, who, int(turns), int(cuts)))
    if not rows:
        raise ValueError('No measured runs')
    return rows


def last_named(question, names):
    """Alternative oracle for one already segmented question. Not the production picker."""
    if not question.rstrip().endswith('?'):
        return None
    hits = [(m.start(), person) for person, name in names.items()
            for m in re.finditer(r'\b' + re.escape(name) + r'\b', question, re.I)]
    if not hits:
        return None
    pos = max(i for i, _ in hits)
    ids = {person for i, person in hits if i == pos}
    if len(ids) != 1:
        raise ValueError('Ambiguous name')
    return ids.pop()


@dataclass
class Allowance:
    """In-process reservation model. Money is integral millionths of a dollar."""
    calls_left: int
    units_left: int
    open: dict = field(default_factory=dict, init=False)
    sequence: int = field(default=0, init=False)
    lock: Lock = field(default_factory=Lock, init=False)
    stopped: bool = field(default=False, init=False)

    def reserve(self, ceiling):
        with self.lock:
            if type(ceiling) is not int or ceiling <= 0:
                raise ValueError('Need verified positive ceiling')
            if self.stopped or self.calls_left <= 0 or self.units_left < ceiling:
                return None
            self.sequence += 1
            self.calls_left -= 1
            self.units_left -= ceiling
            self.open[self.sequence] = ceiling
            return self.sequence

    def settle(self, ticket, actual):
        with self.lock:
            ceiling = self.open[ticket]
            if type(actual) is not int or not 0 <= actual <= ceiling:
                self.stopped = True
                raise ValueError('Uncertain charge. Stop and reconcile.')
            del self.open[ticket]
            self.units_left += ceiling - actual


def job_key(event, prompt, model_settings, inputs):
    """Pass only non-secret settings. Input hashes distinguish same titles."""
    return digest([event, prompt, model_settings, inputs])


def desk_state(input_hash, running_hash=None, complete_hash=None, work_hash=None):
    if running_hash is not None:
        if running_hash != input_hash:
            raise ValueError('Cannot edit a running generation')
        return 'Simulating'
    if complete_hash == input_hash:
        return 'Ready'
    return 'Stopped' if work_hash == input_hash else 'Draft'


def destinations(urls):
    from urllib.parse import urlsplit
    from ipaddress import ip_address
    remote = set()
    for url in urls:
        parsed = urlsplit(url)
        host = parsed.hostname
        if not host or parsed.scheme not in ('http', 'https') or parsed.username is not None:
            raise ValueError('Invalid service address')
        try:
            local = ip_address(host).is_loopback
        except ValueError:
            local = host == 'localhost'
        if not local:
            remote.add(host)
    return sorted(remote)


def scope(person, public, private, direction, turns):
    # Deliberately project fields, rather than deleting known private fields.
    return {'self': private[person], 'others': [
        {k: p[k] for k in ('id', 'name', 'role')} for p in public if p['id'] != person],
        'direction': direction, 'spoken': [(t['name'], t['says']) for t in turns]}


def report():
    sheet = sample()
    rows = audit()
    print('Sample only:', len(sheet['moments']), 'moments;', sheet['made_with']['calls'], 'recorded calls')
    print('Internal id:', sheet['event']['id'], 'Folder:', SAMPLE.name)
    print('Source coverage:', dict(Counter(m['source'].split('_t')[0] for m in sheet['moments'])))
    for run, person, turns, cuts in rows:
        if not under_limit(cuts, turns):
            print(run, person, f'{cuts}/{turns}', 'cut limit missed')
    print('All speakers combined:', sum(r[3] for r in rows), 'cuts in', sum(r[2] for r in rows), 'turns')


if __name__ == '__main__':
    report()
