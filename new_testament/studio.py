"""Assemble small, source-bound briefs and disassemble answers without publishing."""
from datetime import date
from pathlib import Path
import argparse
import json
import re

from story import handoff as old

ROOT = Path(__file__).resolve().parents[1]
CORE = ('NIR', 'Q4', 'SEEKER', 'THE ARCHITECT')
MARK = re.compile(r'^=== ([A-Z0-9 :_-]+) ===[ \t]*$', re.M)
SIDE = ('SONG', 'FILM', 'VOICES', 'DEVLOG', 'LESSON: MAKING THE ART',
        'LESSON: BUILDING THE APP', 'NEWSLETTER', 'OUTREACH')


def require(test, message):
    if not test:
        raise ValueError(message)


def text(name):
    s = (ROOT / name).read_text(encoding='utf8').strip()
    require(s, f'Empty source: {name}')
    return s


def cap(kind, s):
    s = s.strip() + '\n'
    require(not re.search(r'\{\{[^}]+\}\}|# SILVER TONGUE - THE BIBLE|Pending Nir.s answer', s),
            'Unfinished or forbidden source')
    require(len(s) <= old.LIMITS[kind], f'{len(s)} characters; over {kind} limit. Edit selection, never crop.')
    return s


def day_entries(day):
    date.fromisoformat(day)
    active = False
    entries = []
    for line in text('memory/LOG.md').splitlines():
        if line.startswith('## '):
            active = line.split()[1] == day
        elif active and line.startswith('- '):
            entries.append(line)
    return entries


def pick(lines, numbers):
    require(len(numbers) <= 10 and len(set(numbers)) == len(numbers), 'Select up to ten distinct lines')
    require(all(type(i) is int and 1 <= i <= len(lines) for i in numbers), 'Bad evidence number')
    return '\n'.join(lines[i-1] for i in numbers)


def facts():
    return [s for s in text('story/book/facts.md').splitlines() if s.startswith('- ')]


def previous(ep):
    if ep == 2:
        # The overview is a special prologue, not a six-panel daily script.
        return 'Overview, closing scene only:\n' + re.sub('<[^>]*>', '', old.last_script()).strip()
    return text(f'story/episodes/{ep-1:03d}/script.txt')


def interview(log):
    require('## Interview' in log, 'No interview section')
    entries = re.split(r'(?m)^([1-8])\. [^\n]+\n', log.split('## Interview', 1)[1])
    require(entries[1::2] == list('12345678'), 'Need eight ordered interview questions')
    for n, answer in enumerate(entries[2::2], 1):
        require(answer.strip() and 'pending' not in answer.lower(), f'Ask Nir question {n} first')


def comic(day, episode, station, builder, fact_ids, extra=(), pages=1):
    entries = day_entries(day)
    require(2 <= episode <= 999 and 1 <= station <= 14 and 1 <= pages <= 3, 'Bad episode, station or page count')
    log = text(f'story/log/{day}.md')
    require(day in log.splitlines()[0], 'Log date mismatch')
    interview(log)
    require(builder, 'Select dated builder evidence')
    cards = '\n'.join(old.card(c) for c in dict.fromkeys((*CORE, *extra)))
    recap = text('story/so-far.md')
    require(len(recap.split()) <= 250, 'Recap exceeds 250 words')
    count = int(text('story/apostles/count.txt'))
    require(count >= 0, 'Bad hall count')
    task = (f"Write today's episode: {pages} comic page(s) from today's events only. Answer in these marked sections: "
            '=== TITLE === ; === SCRIPT === (panel by panel, every balloon word for word, at most 12 words per balloon and 6 panels per page) ; '
            '=== IMAGE PROMPT 1 === (one code block per page, complete by itself for an image model with no memory: the style card and the card of every character on the page word for word, every panel with its exact balloon text, never \'as before\') ; '
            '=== SO FAR === (the story so far including today, at most 250 words) ; === POST === (today\'s public post, at most 60 words) ; '
            '=== NEW MATERIAL === (new running jokes, new facts, a full card for any new character) ; === NOTES FOR THE SIDE DISH === (three lines).')
    pieces = [text('story/book/brief.md'), old.TONE, text('story/book/style.md'), cards, old.WORLD,
              f'Station {station}. Episode {episode:03d}. Apostles {count} of 12.', recap, previous(episode),
              log, pick(entries, builder), pick(facts(), fact_ids), task]
    return cap('comic', '\n\n'.join(x for x in pieces if x))


def followup(requests, notes, tools):
    require(requests and set(requests) <= set(SIDE), 'Unknown or missing side dish')
    require(len(set(requests)) == len(requests), 'Duplicate section')
    require(all(len(n.splitlines()) == 3 for n in notes), 'Three lines per previous episode')
    require(set(tools) <= set(requests), 'Unrequested tool')
    for name in requests:
        if name in ('SONG', 'FILM', 'VOICES', 'LESSON: MAKING THE ART'):
            require(tools.get(name, '').strip(), f'Need tested tool entry for {name}')
    for line in tools.values():
        require(line.strip() and line in text('story/book/tools.md'), 'Tool example not from survey')
    s = old.build_sidedish(', '.join(requests), '\n'.join(notes) or 'None')
    return cap('sidedish', s.replace('No external tool is needed for the requested Devlog.',
                                    '\n'.join(tools.values()) or 'No external tool needed.'))


def sections(answer, expected):
    answer = answer.replace('\r\n', '\n')
    hits = list(MARK.finditer(answer))
    require([m[1] for m in hits] == list(expected), 'Missing, duplicate, extra or unordered marker')
    require(not answer[:hits[0].start()].strip(), 'Unfiled preface')
    fields = {}
    for hit, end in zip(hits, [h.start() for h in hits[1:]] + [len(answer)]):
        fields[hit[1]] = answer[hit.end():end].strip()
        require(fields[hit[1]], f'Empty {hit[1]}')
    return fields


def inspect_comic(answer, casts):
    require(1 <= len(casts) <= 3, 'List the actual cast per page')
    names = [f'IMAGE PROMPT {i+1}' for i in range(len(casts))]
    data = sections(answer, ['TITLE', 'SCRIPT', *names, 'SO FAR', 'POST', 'NEW MATERIAL', 'NOTES FOR THE SIDE DISH'])
    for name, limit in [('POST', 60), ('SO FAR', 250)]:
        require(len(data[name].split()) <= limit, f'{name} too long')
    require(len(data['NOTES FOR THE SIDE DISH'].splitlines()) == 3, 'Need three notes')
    style = next(x for x in text('story/book/style.md').splitlines() if x.startswith('STYLE:'))
    for name, cast in zip(names, casts):
        block = re.fullmatch(r'```(?:text|txt)?\n(.*?)\n```', data[name], re.S)
        require(block and '```' not in block[1], 'One fenced prompt per page')
        prompt = block[1]
        require(style in prompt and not re.search(r'\b(as before|same as|previous)\b', prompt, re.I), 'Style or continuity error')
        for c in set(cast) | {k for k in CORE if re.search(rf'\b{k}\b', prompt, re.I)}:
            require(old.card(c).strip('"') in prompt, f'Missing frozen card: {c}')
        data[name] = prompt
    return data


def archive(raw, casts, destination):
    # Write the original bytes first. A failed review leaves evidence, never an approved episode.
    destination.mkdir(parents=True, exist_ok=False)
    (destination / 'answer.md').write_bytes(raw)
    fields = inspect_comic(raw.decode('utf8'), casts)
    for name, content in fields.items():
        stem = (f'prompt-{int(name.split()[-1]):02d}' if name.startswith('IMAGE PROMPT')
                else name.lower().replace(' ', '-'))
        (destination / (stem + '.txt')).write_text(content + '\n', encoding='utf8')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['sources', 'comic', 'side', 'archive'])
    p.add_argument('source', help='ISO day for sources; otherwise a reviewed JSON instruction file')
    a = p.parse_args()
    if a.action == 'sources':
        for title, lines in [('Builder', day_entries(a.source)), ('Facts', facts())]:
            for n, line in enumerate(lines, 1):
                print(title, n, line)
        return
    spec = json.loads(Path(a.source).read_text())
    take = spec.pop('take')
    require(re.fullmatch('[a-z0-9-]+', take), 'Bad take name')
    out = ROOT / 'logs' / 'studio' / take
    if a.action == 'archive':
        archive(Path(spec['answer']).read_bytes(), spec['casts'], out)
    else:
        s = (comic if a.action == 'comic' else followup)(**spec)
        out.mkdir(parents=True, exist_ok=False)
        (out / 'brief.txt').write_text(s, encoding='utf8')
        print(f'This hand-off is {len(s)} characters, about {(len(s)+3)//4} tokens.')
    print(out)


if __name__ == '__main__':
    main()
