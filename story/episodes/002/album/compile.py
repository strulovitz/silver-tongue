"""Compile the signed-off structure into a new, non-overwriting set of prompt sheets."""
import argparse
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2] / 'book'


def read(path):
    return path.read_text(encoding='utf-8').strip()


def sections(name):
    parts = re.split(r'^## (\d\d)\b', read(HERE / name), flags=re.M)
    assert parts[1::2] == [f'{i:02}' for i in range(13)]
    return dict(zip(parts[1::2], parts[2::2]))


def sheets():
    style = read(BOOK / 'style.md').splitlines()[2]
    cards = dict(re.findall(r'^"(([^:]+): .+)"$', read(BOOK / 'characters.md'), re.M))
    cast = {name: card for card, name in cards.items()}
    scenes = sections('direction.md')
    for number, block in sections('album.md').items():
        title, speech, prose = block.strip().split('\n\n', 2)
        title = title.removeprefix('. ')
        actors, painting, placement, action = scenes[number].strip().split('\n\n')
        actors = actors.split(', ')
        descriptions = '\n\n'.join(cast[a] for a in actors)
        art = [f'Draw ONE finished 3:2 landscape album illustration, 1536 x 1024. Silver Tongue, episode 002. {title}.',
               style, descriptions, painting]
        lines = [f'Round white badge: "{int(number)}"'] if number != '00' else []
        lines.append(f'Yellow title strip: "{title.upper()}"')
        for line in speech.splitlines():
            who, text = line.split(': ', 1)
            if who != 'Caption':
                assert who.upper() in actors and len(text.split()) <= 12, line
            label = 'Caption box' if who == 'Caption' else f'Balloon, tail to {who} only'
            lines.append(f'{label}: "{text}"')
        if number == '00':
            lines.extend(['Masthead: "STRULOVITZ AND THE 12 APOSTLES"', 'Series: "SILVER TONGUE"'])
        if 'NIR' in actors:
            lines.append('Visible shirt lettering only: "IDF"')
        lettering = '\n'.join(f'{i}. {line}' for i, line in enumerate(lines, 1))
        art += [placement, 'LETTERING. Clear large capitals. Exactly these words, once each. No other text, logo, watermark or signature.\n' + lettering]
        yield f'art-{number}.txt', '\n\n'.join(art)
        motion = [f'Create a single six-second 16:9 animated comic shot, 24 fps. Use the supplied clean illustration as frame one if available. Keep the important action in the central area for a separate vertical edit.',
                  style, descriptions, painting, 'For film, adapt the page as one continuous composition. Remove all title strips, page numbers, captions, balloons, gutters and text except the IDF shirt print. No added people, face changes, mouth movements, lip sync or new props. Preserve graphic outlines and painterly lighting.', action]
        yield f'video-{number}.txt', '\n\n'.join(motion)
        if number == '12':
            assert prose.endswith(read(HERE.parent / 'take-one-album-01.md').splitlines()[-1])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--new', help='Create a fresh take directory under album')
    args = parser.parse_args()
    folder = HERE / (args.new or 'prompts-01')
    texts = dict(sheets())
    if args.new:
        assert re.fullmatch('prompts-[0-9]+', args.new)
        folder.mkdir(exist_ok=False)
    for name, prompt in texts.items():
        if args.new:
            (folder / name).write_text(prompt + '\n', encoding='utf-8')
        assert read(folder / name) == prompt, name
    print(f'{len(texts)} prompts checked against album lettering, cast, style and direction.')
