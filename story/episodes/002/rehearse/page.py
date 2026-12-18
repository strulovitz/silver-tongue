"""Build the public Episode 002 page from the illustrated script. Deterministic: no timestamps.

The prose, captions and dialogue are copied from README.md exactly; this file adds
only HTML wrappers and picture tags for the pictures that already exist on the website.
"""
from html import escape
import hashlib
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
IMAGES = Path.home() / 'strulovitz-website/attract-mode/public/images/silver-tongue'
IMAGE_URL = 'https://www.strulovitz.org/am/images/silver-tongue'
TITLE = 'WHAT IF YOU COULD REHEARSE TOMORROW?'
LEAD = 'Tomorrow somebody will ask you a question. Tonight you can afford to give a terrible answer.'


def inline(text: str) -> str:
    out = escape(text, quote=True)
    return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', out)


def plain(text: str) -> str:
    out = escape(text, quote=True)
    return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'\1', out)


def picture(num: str, alt: str, hero: bool = False) -> str:
    path = IMAGES / f'ep002-{num}.png'
    if not path.is_file():
        return ''
    version = hashlib.sha256(path.read_bytes()).hexdigest()[:12]
    size = 'img-fluid w-100 rounded-3 shadow' if hero else 'img-fluid'
    return f'<p><img src="{IMAGE_URL}/ep002-{num}.png?v={version}" class="{size}" alt="{inline(alt)}"></p>\n'


def render() -> str:
    scenes = re.split(r'^## (\d\d)\. (.+)$', (ROOT / 'README.md').read_text(), flags=re.M)
    assert scenes[1::3] == [f'{n:02}' for n in range(13)], 'README sections are not 00-12'
    scenes = list(zip(scenes[1::3], scenes[2::3], scenes[3::3]))
    _, _, cover = scenes[0]
    cover_blocks = cover.strip().split('\n\n')
    assert cover_blocks[1].startswith('**Picture:** ')
    cover_alt = cover_blocks[1].removeprefix('**Picture:** ')

    out = ['<!-- SILVER TONGUE - EPISODE 002 - built by rehearse/page.py from README.md. Do not edit by hand. -->',
           '<div dir="ltr" lang="en" style="text-align:left">']
    out.append('<div class="text-center mb-4">')
    hero = picture('00', cover_alt, hero=True)
    if hero:
        out.append(hero.rstrip('\n'))
    out.append('<p class="lead fw-bold">STRULOVITZ AND THE 12 APOSTLES</p>')
    out.append(f'<h1 class="display-4 fw-bold mt-4" style="color:#2e6b4a">{TITLE}</h1>')
    out.append('<p class="lead fw-bold">SILVER TONGUE &middot; EPISODE 002 &middot; 14 DECEMBER 2026</p>')
    out.append('<p class="fs-5 fst-italic">A TRUE STORY. STILL HAPPENING.</p>')
    out.append('<p><strong>APOSTLES: 0 / 12</strong></p>')
    out.append('</div>')
    out.append('')
    out.append('<div class="mx-auto" style="max-width:48rem">')
    out.append(f'<p class="fs-5">{inline(LEAD)}</p>')

    for num, title, body in scenes[1:]:
        blocks = body.strip().split('\n\n')
        assert blocks[1].startswith('**Picture:** '), f'section {num} has no picture line'
        out.append('')
        out.append(f'<h3>{int(num)}. {inline(title)}</h3>')
        shot = picture(num, blocks[1].removeprefix('**Picture:** '))
        if shot:
            out.append(shot.rstrip('\n'))
        for block in blocks[2:]:
            entry = re.fullmatch(r'\*\*(.+?):\*\* (.+)', block)
            if entry:
                label, words = entry.groups()
                out.append(f'<p><strong>{inline(label)}:</strong> {inline(words)}</p>')
                continue
            bold = re.fullmatch(r'\*\*(.+)\*\*', block)
            if bold:
                out.append(f'<p><strong>{inline(bold.group(1))}</strong></p>')
                continue
            assert not block.startswith('['), f'section {num} has an unexpected link line'
            out.append(f'<p><em>{plain(block)}</em></p>')

    out += [
        '',
        '<h3>Where to go next</h3>',
        '<p><a href="EPISODE_003_URL">Continue the series: Episode 003 - Set AI Free - Or Become Sausage Meat!</a></p>',
        '<p><a href="OVERVIEW_URL">Read the overview comic: Silver Tongue</a></p>',
        '<p><a href="https://www.strulovitz.org/course/index.php?categoryid=6">Free course: how the app is built, day by day</a></p>',
        '<p><a href="https://www.strulovitz.org/course/index.php?categoryid=5">Free course: how the comic, the songs and the films are made with AI at home</a></p>',
        '<p><a href="https://github.com/strulovitz">All the code, free and open: github.com/strulovitz</a></p>',
        '<p>Send this page to one person. One is enough.</p>',
        '<p class="mt-4"><a class="btn btn-primary" href="/">Back to the home page</a></p>',
        '<p class="text-muted">A true story. Still happening.</p>',
        '</div>',
        '</div>',
        '',
    ]
    return '\n'.join(out)


if __name__ == '__main__':
    html = render()
    target = ROOT / 'moodle-page.html'
    target.write_text(html)
    print(f'{len(html)} bytes -> {target}')
    print('pictures referenced:', len(re.findall(r'<img ', html)))
