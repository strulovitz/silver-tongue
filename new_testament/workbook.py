"""Compile the manuscript, code and 51 paired rehearsal labs into a local reading copy."""
from html import escape
import json
from pathlib import Path
import re
import argparse

from .bench import ROOT, digest, sample
from .replay import distractions, Session, Display

HERE = Path(__file__).resolve().parent
SOURCE = '9b98c54f4f63840b48dfa63f2d439facc33ab0443097b00f6276d91e179bb315'


def drills(sheet):
    if digest(sheet) != SOURCE:
        raise ValueError('Source changed; recheck anchors against the original edition')
    lines = (HERE/'drills.txt').read_text().splitlines()[1:]
    parsed = {}
    for line in lines:
        key, cue, distinction, reply, reverse, answer = line.split('|')
        if key in parsed or cue == reverse or reply == answer:
            raise ValueError(f'Duplicate case: {key}')
        if not all(s.strip() for s in line.split('|')) or max(len(reply.split()), len(answer.split())) > 14:
            raise ValueError(f'Empty field or long response: {key}')
        parsed[key] = (cue, distinction, reply, reverse, answer)
    if parsed.keys() != {m['id'] for m in sheet['moments']}:
        raise ValueError('Drill IDs and sample have diverged. Review before compiling.')
    return parsed


def lab(sheet, moment, case, by_id):
    cue, distinction, response, reverse, answer = case
    session = Session(sheet)
    phone = Display(session.keys)
    session.start()
    ticket, frames = session.hear(cue, moment)
    for frame in frames:
        phone.accept(frame)
    choices = phone.choices()
    _, next_frames = session.hear(reverse)
    for frame in next_frames:
        phone.accept(frame)
    if session.finish(ticket, moment) or phone.choices():
        raise ValueError('An obsolete choice survived the changed premise')
    phone.accept(session.end())
    decoys = []
    for q in (cue, reverse):
        _, key, common = distractions(sheet, q, moment['id'])[0]
        other = by_id[key]
        decoys.append((key, common, other['cue'], other['lines'][other['best']]))
    return {'id': moment['id'], 'source': moment['source'], 'original': moment['cue'],
            'aliases': moment['also_heard_as'], 'situation': moment['situation'],
            'choices': choices, 'cue': cue, 'distinction': distinction, 'reply': response,
            'change': reverse, 'second': answer, 'decoys': decoys}


def cases():
    sheet = sample()
    plan = drills(sheet)
    by_id = {m['id']: m for m in sheet['moments']}
    return [lab(sheet, m, plan[m['id']], by_id) for m in sheet['moments']]


def paragraph(s):
    return '<p>' + re.sub(r'`([^`]+)`', r'<code>\1</code>', escape(s)) + '</p>'


def manuscript(s):
    html = []
    for part in s.strip().split('\n\n'):
        if part.startswith('    '):
            html.append('<pre>'+escape('\n'.join(line[4:] for line in part.splitlines()))+'</pre>')
        elif part.startswith('#'):
            for line in part.splitlines():
                level = min(4, 1+len(line)-len(line.lstrip('#')))
                html.append(f'<h{level}>'+escape(line.lstrip('# '))+f'</h{level}>')
        else:
            html.extend(paragraph(line) for line in part.splitlines())
    return ''.join(html)


def exercise(row):
    key = row['id']
    parts = [f'<h2>{key} / {escape(row["source"])}</h2>', '<h3>First voice</h3>', paragraph(row['cue']),
             '<h3>Change of premise</h3>', paragraph(row['change']), '<h3>Editorial key</h3>',
             paragraph(row['distinction']), paragraph('First: '+row['reply']), paragraph('Now: '+row['second']),
             '<h3>Rehearsal source</h3>', paragraph(row['original']), paragraph(row['situation'])]
    parts += [paragraph('Alternate: '+x) for x in row['aliases']]
    parts.append('<h3>Forced match, original four in phone order</h3><div class="phone">')
    parts.extend('<p><b>'+escape(k)+'</b> '+escape(v)+'</p>' for k,v in row['choices'])
    parts.append('</div><h3>Challenges to the match</h3>')
    for label, (other, words, cue, line) in zip(['First', 'Changed'], row['decoys']):
        parts.extend([paragraph(f'{label} / {other} / shared: '+', '.join(words)), paragraph(cue), paragraph(line)])
    return ''.join(parts)


STYLE = '''body{margin:auto;padding:1em;max-width:46em;background:#fffdf7;color:#122036;font:19px/1.55 system-ui}
h1,h2,h3{line-height:1.2}h2{border-top:6px solid #edb730;padding-top:.7em}a{color:#174a79}
pre,code{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.86em}pre{background:#eef2f6;padding:1em}
nav a{display:inline-block;padding:.4em}section{break-before:page}.phone{background:#101621;color:white;padding:.5em 1em;border-radius:1em}
.phone b{color:#ffdf76}.phone p:first-child{font-size:1.24em}p{overflow-wrap:anywhere}@media print{nav{display:none}}'''


def compile_book():
    chapters = sorted(HERE.glob('[0-9][0-9]-*.md'))
    records = [(path.stem, manuscript(path.read_text())) for path in chapters]
    labs = cases()
    records.extend((r['id'], exercise(r)) for r in labs)
    for path in sorted(HERE.glob('*.py')):
        if path.name != '__init__.py':
            records.append((path.name, '<h2>'+escape(path.name)+'</h2><pre>'+escape(path.read_text())+'</pre>'))
    nav = ''.join(f'<a href="#{name}">{name}</a> ' for name,_ in records)
    content = ''.join(f'<section id="{name}">{body}<nav><a href="#index">Contents</a></nav></section>' for name,body in records)
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Silver Tongue | The New Testament</title><style>'+STYLE+'</style><body id="index">'
            '<h1>Silver Tongue<br>The New Testament</h1><p>Working edition. No network or model calls.</p>'
            +manuscript((HERE/'README.md').read_text())+'<nav>'+nav+'</nav>'+content+'</body></html>'), labs


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('edition', help='new edition label, e.g. day-1')
    p.add_argument('--archive', action='store_true', help='Build a shareable edition in new_testament/editions')
    args = p.parse_args()
    edition = args.edition
    if not re.fullmatch('[a-z0-9-]+', edition):
        p.error('Use lowercase letters, digits and dashes')
    out = HERE/'editions'/edition if args.archive else ROOT/'logs'/('new-testament-'+edition)
    html, labs = compile_book()
    out.mkdir(parents=True, exist_ok=False)
    (out/'book.html').write_text(html, encoding='utf8')
    (out/'cases.json').write_text(json.dumps(labs, ensure_ascii=False, indent=2), encoding='utf8')
    print(out/'book.html')
    print(len(labs), 'paired cases. Sample fingerprint:', digest(sample()))
    print('Reading copy including markup:', len(html), 'characters')


if __name__ == '__main__':
    main()
