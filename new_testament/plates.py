"""Find white gutters; cut a reviewed page; audit a film cue sheet. No generator calls."""
import argparse
from itertools import groupby
import json
from pathlib import Path

from PIL import Image, ImageOps


def runs(bits):
    start = 0
    for bit, group in groupby(bits):
        length = sum(1 for _ in group)
        if bit:
            yield start, start + length
        start += length


def spans(img, vertical=False):
    if vertical:
        img = img.transpose(Image.Transpose.TRANSPOSE)
    w, h = img.size
    rgb = img.convert('RGB')
    # A continuous nearly white strip, not an isolated blank balloon.
    def blank(y):
        row = rgb.crop((0, y, w, y+1))
        return sum(min(pixel) >= 240 for pixel in row.getdata()) >= .985*w
    last = 0
    for left, right in runs(blank(i) for i in range(h)):
        if right-left >= max(2, h//500):
            if left > last:
                yield last, left
            last = right
    if last < h:
        yield last, h


def detect(img, layout, body=None):
    if not layout or any(type(i) is not int or i < 1 for i in layout):
        raise ValueError('Supply the number of panels in each row')
    x, y, r, b = body or (0, 0, *img.size)
    if not (0 <= x < r <= img.width and 0 <= y < b <= img.height):
        raise ValueError('Body outside page')
    area = img.crop((x, y, r, b))
    rows = list(spans(area))
    if len(rows) != len(layout):
        raise ValueError(f'Expected {len(layout)} rows, saw {rows}. Check body or use manual boxes.')
    boxes = []
    for (top, bottom), count in zip(rows, layout):
        cols = list(spans(area.crop((0, top, area.width, bottom)), True))
        if len(cols) != count:
            raise ValueError(f'At y={top+y}: expected {count} panels, saw {cols}')
        boxes.extend((x+l, y+top, x+right, y+bottom) for l, right in cols)
    return boxes


def cut(source, spec, dest):
    with Image.open(source) as original:
        img = ImageOps.exif_transpose(original).convert('RGB')
    boxes = spec.get('boxes') or detect(img, spec['layout'], spec.get('body'))
    if len(boxes) != sum(spec['layout']):
        raise ValueError('Panel count differs from plan')
    for i, (x, y, r, b) in enumerate(boxes):
        if not (0 <= x < r <= img.width and 0 <= y < b <= img.height):
            raise ValueError('Bad crop')
        for a, c, d, e in boxes[:i]:
            if max(x, a) < min(r, d) and max(y, c) < min(b, e):
                raise ValueError('Overlapping panels')
    dest.mkdir(parents=True, exist_ok=False)
    for n, box in enumerate(boxes, 1):
        img.crop(box).save(dest / f'panel-{n:02d}.png')
    (dest / 'boxes.json').write_text(json.dumps(boxes, indent=2))


def timeline(shots, length=60000):
    at = 0
    result = []
    for n, shot in enumerate(shots, 1):
        ms = shot['ms']
        if type(ms) is not int or ms <= 0 or not shot['source'].strip():
            raise ValueError(f'Bad shot {n}')
        if shot['mode'] not in ('still', 'generated') or type(shot['lettered']) is not bool:
            raise ValueError(f'Unknown plate type {n}')
        if shot['mode'] == 'generated' and shot['lettered']:
            raise ValueError(f'Request clean plate for shot {n}')
        last = 0
        for start, stop, speaker, line in shot.get('voice', []):
            if not (last <= start < stop <= ms and speaker and line.strip()):
                raise ValueError(f'Voice collision or overflow at shot {n}')
            last = stop
        result.append((n, at, at + ms, shot['source']))
        at += ms
    if at != length:
        raise ValueError(f'Expected {length} ms, got {at}')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('spec', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    cut(args.source, json.loads(args.spec.read_text()), args.destination)
