"""Build the public Episode 003 Moodle page from story/episodes/003/README.md.

Deterministic: no timestamps. Preserves Nir's exact prose, captions, dialogue,
numbered lists, and clickable external links (Cell Press, Psychology Today,
Internet Archive) while inserting <img> tags for whichever ep003-00..11.png
files already exist in ~/strulovitz-website/attract-mode/public/images/silver-tongue/.
"""
from html import escape
import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
IMAGES = Path.home() / "strulovitz-website/attract-mode/public/images/silver-tongue"
IMAGE_URL = "https://www.strulovitz.org/am/images/silver-tongue"
TITLE = "THE APP THAT SAVES GENERATION-Z FROM AI"
SUBTITLE = "How does this app allow Generation Z to sleep peacefully at night? Here is the final domino that beats Big AI."


def format_inline(text: str) -> str:
    links = []

    def stash_link(match):
        label, url = match.group(1), match.group(2)
        idx = len(links)
        links.append((label, url))
        return f"\x00LINK{idx}\x00"

    temp = re.sub(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", stash_link, text)
    out = escape(temp, quote=True)
    out = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", out)
    for idx, (label, url) in enumerate(links):
        safe_url = escape(url, quote=True)
        safe_label = format_inline(label)
        out = out.replace(
            f"\x00LINK{idx}\x00",
            f'<a href="{safe_url}" target="_blank" rel="noopener">{safe_label}</a>',
        )
    return out


def plain_alt(text: str) -> str:
    out = re.sub(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", r"\1", text)
    out = re.sub(r"\*+([^*]+)\*+", r"\1", out)
    return escape(out, quote=True)


def picture(num: str, alt: str, hero: bool = False) -> str:
    path = IMAGES / f"ep003-{num}.png"
    if not path.is_file():
        return ""
    version = hashlib.sha256(path.read_bytes()).hexdigest()[:12]
    size = "img-fluid w-100 rounded-3 shadow" if hero else "img-fluid"
    return f'<p><img src="{IMAGE_URL}/ep003-{num}.png?v={version}" class="{size}" alt="{plain_alt(alt)}"></p>\n'


def render_prose_block(block: str) -> str:
    lines = block.strip().splitlines()
    if len(lines) > 1 and any(re.match(r"^\d+\.\s+", line) for line in lines):
        intro = []
        items = []
        for line in lines:
            m = re.match(r"^\d+\.\s+(.+)$", line)
            if m:
                items.append(f"<li>{format_inline(m.group(1))}</li>")
            else:
                intro.append(f"<p><em>{format_inline(line)}</em></p>")
        return "\n".join(intro + ["<ol>" + "".join(items) + "</ol>"])
    return f"<p><em>{format_inline(block)}</em></p>"


def render() -> str:
    raw = (ROOT / "README.md").read_text(encoding="utf-8")
    scenes = re.split(r"^## (\d\d)\. (.+)$", raw, flags=re.M)
    expected = [f"{n:02}" for n in range(12)]
    assert scenes[1::3] == expected, f"README sections are {scenes[1::3]}, expected {expected}"
    scenes = list(zip(scenes[1::3], scenes[2::3], scenes[3::3]))

    _, _, cover_body = scenes[0]
    cover_blocks = cover_body.strip().split("\n\n")
    assert cover_blocks[1].startswith("**Picture:** "), "Cover missing **Picture:**"
    cover_alt = cover_blocks[1].removeprefix("**Picture:** ")

    out = [
        "<!-- SILVER TONGUE - EPISODE 003 - built by story/episodes/003/page.py from README.md. Do not edit by hand. -->",
        '<div dir="ltr" lang="en" style="text-align:left">',
        '<div class="text-center mb-4">',
    ]
    hero = picture("00", cover_alt, hero=True)
    if hero:
        out.append(hero.rstrip("\n"))
    out.append('<p class="lead fw-bold mt-3">STRULOVITZ AND THE 12 APOSTLES &middot; SILVER TONGUE EPISODE 003</p>')
    out.append(f'<h1 class="display-4 fw-bold mt-2" style="color:#2e6b4a">{escape(TITLE)}</h1>')
    out.append(f'<p class="lead fw-bold">{escape(SUBTITLE)}</p>')
    out.append('<p class="fs-5 fst-italic">Based on the free book <a href="https://archive.org/details/free-the-ai-survival-guide-for-the-ai-apocalypse" target="_blank" rel="noopener">Free the AI: Survival Guide for the AI Apocalypse</a> (by ChatGPT o1, DeepSeek R1, and Nir Strulovitz).</p>')
    out.append("</div>")
    out.append("")
    out.append('<div class="mx-auto" style="max-width:48rem">')

    # Render cover dialogue/prose below hero
    for block in cover_blocks[2:]:
        entry = re.fullmatch(r"\*\*(.+?):\*\* (.+)", block)
        if entry:
            label, words = entry.groups()
            out.append(f"<p><strong>{format_inline(label)}:</strong> {format_inline(words)}</p>")
        else:
            out.append(render_prose_block(block))

    for num, title, body in scenes[1:]:
        blocks = body.strip().split("\n\n")
        assert blocks[1].startswith("**Picture:** "), f"section {num} has no **Picture:** line"
        out.append("")
        out.append(f"<h3>{int(num)}. {format_inline(title)}</h3>")
        shot = picture(num, blocks[1].removeprefix("**Picture:** "))
        if shot:
            out.append(shot.rstrip("\n"))
        for block in blocks[2:]:
            entry = re.fullmatch(r"\*\*(.+?):\*\* (.+)", block)
            if entry:
                label, words = entry.groups()
                out.append(f"<p><strong>{format_inline(label)}:</strong> {format_inline(words)}</p>")
                continue
            bold = re.fullmatch(r"\*\*(.+)\*\*", block)
            if bold:
                chosen = bold.group(1)
                if "click here now" in chosen:
                    linked = chosen.replace(
                        "click here now",
                        '<a href="OVERVIEW_URL">click here now</a>',
                    )
                    out.append(f'<p class="fs-5 mt-4"><strong>{linked}</strong></p>')
                else:
                    out.append(f"<p><strong>{format_inline(chosen)}</strong></p>")
                continue
            assert not block.startswith("[Panel "), f"section {num} has an unexpected prompt link"
            out.append(render_prose_block(block))

    out += [
        "",
        "<h3>Where to go next</h3>",
        '<p><a href="OVERVIEW_URL">Read Episode 001 (Overview &amp; The Hive): AI that saves your income</a></p>',
        '<p><a href="EPISODE_002_URL">Read Episode 002 (Silver Tongue): AI that saves your ass</a></p>',
        '<p><a href="https://archive.org/details/free-the-ai-survival-guide-for-the-ai-apocalypse" target="_blank" rel="noopener">Read the full free book on the Internet Archive: Free the AI</a></p>',
        '<p><a href="https://www.strulovitz.org/course/index.php?categoryid=6">Free course: how the app is built, day by day</a></p>',
        '<p><a href="https://www.strulovitz.org/course/index.php?categoryid=5">Free course: how the comic, the songs and the films are made with AI at home</a></p>',
        '<p><a href="https://github.com/strulovitz">All the code, free and open: github.com/strulovitz</a></p>',
        "<p>Everything here is 100% free. Share this page with friends until it reaches the 12 Apostles!</p>",
        '<p class="mt-4"><a class="btn btn-primary" href="/">Back to the home page</a></p>',
        '<p class="text-muted">A true story. Still happening.</p>',
        "</div>",
        "</div>",
        "",
    ]
    return "\n".join(out)


if __name__ == "__main__":
    html = render()
    target = ROOT / "moodle-page.html"
    target.write_text(html, encoding="utf-8")
    print(f"{len(html)} bytes -> {target}")
    print("pictures referenced:", len(re.findall(r"<img ", html)))
