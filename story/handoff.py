"""Build small, size-capped hand-offs for Claude Fable."""

import argparse
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {"comic": 12000, "sidedish": 5000, "architect": 30000}
PUBLIC_LOG = "story/log/2026-12-14-public.md"
HUMAN = (
    "HUMAN FIRST: Follow the person, relationships, stakes and choices. The Last Alaskans, Alone, "
    "14 Peaks: people watching may change what happens. If tomorrow's AI fixes the bug, why would "
    "a stranger still care? Put how it works in Moodle (How Do They Do It?). "
    "Nir is certain Big AI will kill all mankind unless stopped. Show how people can collapse "
    "the Silicon Valley giants' business by moving paying work to home AI and cooperating Hives."
)
CRAFT = (
    "CRAFT: Give every medium the care you give code. Use one unmistakable human detail, "
    "earn the turn and revise before delivery. Keep character true."
)
LOVE = "Nir and his girlfriend love each other. Show affection from both in every portrayal, including standalone prompts."
SONGS = (
    "SONGS: Pair audible end rhymes with natural sung stresses. Make each rhyme add meaning. "
    "Plant the ending and change the last chorus to reveal it. Reject filler or a rhyme that falsifies the person."
)
TONE = (
    "TONE: the cast teases Nir without mercy and he gives it back. Two things are never a joke: "
    "the extinction of mankind and the Hive. Big AI is named Satan in Nir's voice. "
    "Keep the mission central. No savior framing. Show the couple in their approved scenes. "
    "Events come only from the log; how the machines look and talk is invented. Short balloons, "
    "fast, deadpan, for readers in their twenties."
)
WORLD = (
    "WORLD: Follow each scene's actual setting. The five dominoes are the phone, home AI, "
    "one Hive, cooperating Hives and the collapse of Big AI's business. Start with the reader's choice."
)
ARCHITECT_RULES = (
    "You designed this system and wrote its specification (the Bible), which the builder has in full. "
    "You are being shown only the part in question. Rules you set: models produce words, never numbers; "
    "every model is a setting; the builder never rewrites prompts on its own. Say every obstacle now. "
    "If you disagree with Nir, say it once, then do it his way."
)
ANSWER_FORMAT = (
    "Answer in three sections: === FOR NIR === (at most ten plain lines) ; === AMENDMENT === "
    "(one code block to append to bible/AMENDMENTS.md; name the section it overrides; any changed "
    "prompt is given whole) ; === FOR THE BUILDER === (steps and tests to run again)."
)


def read(relative):
    path = ROOT / relative
    if not path.exists():
        raise FileNotFoundError(f"Required hand-off file is missing: {relative}")
    return path.read_text(encoding="utf-8").strip()


def save(kind, content, output):
    limit = LIMITS[kind]
    size = len(content)
    if "# SILVER TONGUE - THE BIBLE" in content or "{{ALL PARTS}}" in content:
        raise ValueError("A hand-off must never contain the Bible or a whole Part of it")
    for placeholder in ["{{STATE_PARAGRAPH}}", "{{PAGES}}", "{{REQUESTED}}", "{{ALL PARTS}}"]:
        if placeholder in content:
            raise ValueError(f"Unfilled placeholder: {placeholder}")
    if size > limit:
        sections = content.split("\n\n")
        biggest = max(sections, key=len)
        raise ValueError(
            f"{kind} hand-off is {size} characters, over the {limit} limit. "
            f"Biggest section is {len(biggest)} characters: {biggest[:120]}"
        )
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    tokens = (size + 3) // 4
    print(f"This hand-off is {size} characters, about {tokens} tokens.")
    print(path)
    return size


def card(name):
    for line in read("story/book/characters.md").splitlines():
        if line.startswith(f'"{name}:') and line.endswith('"'):
            return line
    raise ValueError(f"Character card not found: {name}")


def last_script():
    text = read("story/episodes/001/answer-15.md")
    start = text.index("<h3>12. To Be Continued</h3>")
    end = text.index("<h3>Where to go next</h3>")
    script = text[start:end].strip()
    return re.sub(r"<p><img.*?</p>\n?", "", script, flags=re.DOTALL).strip()


def build_comic(pages=1, episode=2, station=2, log_path=None):
    if not log_path and episode != 2:
        raise ValueError("Choose the public Captain's Log for this episode with --log")
    pages = int(pages)
    facts = "\n".join(line for line in read("story/book/facts.md").splitlines() if line.startswith("- "))[:700]
    cards = "\n\n".join(card(name) for name in ["NIR", "Q4", "SEEKER", "THE ARCHITECT"])
    task = (
        f"Write today's episode: {pages} comic page(s) from today's events only. Answer in these marked sections: "
        "=== TITLE === ; === SCRIPT === (panel by panel, every balloon word for word, at most 12 words "
        "per balloon and 6 panels per page) ; === IMAGE PROMPT 1 === (one code block per page, complete "
        "by itself for an image model with no memory: the style card and the card of every character on "
        "the page word for word, every panel with its exact balloon text, never 'as before') ; === SO FAR === "
        "(the story so far including today, at most 250 words) ; === POST === (today's public post, at most "
        "60 words) ; === NEW MATERIAL === (new running jokes, new facts, a full card for any new character) ; "
        "=== NOTES FOR THE SIDE DISH === (three lines)."
    )
    count = read("story/apostles/count.txt")
    parts = [
        read("story/book/brief.md"), " ".join((TONE, HUMAN, CRAFT, LOVE)), read("story/book/style.md"), cards, WORLD,
        f"Station: {station}. Episode: {episode}. Apostles: {count} of 12.",
        "THE STORY SO FAR\n" + read("story/so-far.md"),
        "THE SCRIPT OF THE LAST EPISODE\n" + last_script(),
        "TODAY'S CAPTAIN'S LOG\n" + read(log_path or PUBLIC_LOG),
        "TRUE MATERIAL, AT MOST 10 LINES\n" + facts,
        task,
    ]
    return "\n\n".join(parts)


def build_sidedish(requested="DEVLOG", notes="No earlier episode in this station"):
    text = (
        f"FOLLOW-UP, SIDE DISH. Build on the episode you just wrote. {HUMAN} {CRAFT} {LOVE} {SONGS} Notes from earlier episodes of this "
        f"station: {notes}. Write only these sections: {requested}. The tools and the input each one expects: "
        "No external tool is needed for the requested Devlog. Sections available: === SONG === (title, style "
        "line, lyrics with [verse] [chorus] [bridge]) ; === FILM === (numbered shots: source panel or full "
        "image prompt, movement, seconds, sound) ; === VOICES === (character, line, direction) ; === DEVLOG === "
        "(five to seven talking points for Nir) ; === LESSON: MAKING THE ART === ; === LESSON: BUILDING THE APP "
        "=== ; === NEWSLETTER === (200 words) ; === OUTREACH === (one post for one named community). "
        "Each item to be pasted into a tool goes in its own code block."
    )
    return text


def bible_section(part, section):
    text = read(f"bible/PART-{part:02d}.md")
    match = re.search(rf"(?ms)^## {re.escape(section)}\b.*?(?=^## |\Z)", text)
    if not match:
        raise ValueError(f"Bible section not found: Part {part}, section {section}")
    return match.group(0).strip()


def trimmed_engine_report():
    text = read("events/t4-meeting/REPORT.txt")
    forecast = text[:text.index("FULL RUN")].strip()
    last_run_start = text.rindex("FULL RUN")
    moments_start = text.index("20 MOMENTS WITH FOUR LINES")
    last_run = text[last_run_start:moments_start].strip()
    moments = text[moments_start:]
    eleventh = moments.find("m0011 —")
    if eleventh >= 0:
        moments = moments[:eleventh].strip()
    return f"{forecast}\n\n{last_run}\n\n{moments}"


def build_architect(question=None):
    if question is None:
        question = (
            "Review this first full Engine report. Find recurring faults in the prompts: agreeable ghosts, "
            "one voice for all, speeches, and lessons not applied in round 2. Recommend only material changes. "
            "Nir says: do not spend effort on trivial wording changes; if the prompts are good enough, say so."
        )
    specification = bible_section(1, "1.13")
    parts = [
        read("story/book/brief.md") + "\n\n" + LOVE + "\n\n" + ARCHITECT_RULES,
        "THE KIND OF REQUEST: ENGINE TUNING\n\nTHE QUESTION\n" + question,
        "THE RELEVANT SPECIFICATION\n" + specification,
        "THE TRIMMED MATERIAL\n" + trimmed_engine_report(),
        ANSWER_FORMAT,
    ]
    return "\n\n".join(parts)


def test_all():
    sizes = {
        "comic": save("comic", build_comic(), ROOT / "logs/handoffs/comic.txt"),
        "sidedish": save("sidedish", build_sidedish(), ROOT / "logs/handoffs/sidedish.txt"),
        "architect": save("architect", build_architect(), ROOT / "memory/handoffs/2026-12-14-engine-tuning-small.txt"),
    }
    print("SIZES " + " ".join(f"{kind}={size}" for kind, size in sizes.items()))


def main():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    comic = subparsers.add_parser("comic")
    comic.add_argument("--pages", type=int, default=1)
    comic.add_argument("--episode", type=int, default=2)
    comic.add_argument("--station", type=int, default=2)
    comic.add_argument("--log")
    comic.add_argument("--output")
    sidedish = subparsers.add_parser("sidedish")
    sidedish.add_argument("--requested", default="DEVLOG")
    sidedish.add_argument("--notes", default="No earlier episode in this station")
    sidedish.add_argument("--output")
    architect = subparsers.add_parser("architect")
    architect.add_argument("--question")
    architect.add_argument("--output", default=str(ROOT / "memory/handoffs/2026-12-14-engine-tuning-small.txt"))
    subparsers.add_parser("test")
    args = parser.parse_args()
    if args.command == "test":
        test_all()
    elif args.command == "comic":
        output = args.output or ROOT / f"story/episodes/{args.episode:03d}/handoff-comic.txt"
        save("comic", build_comic(args.pages, args.episode, args.station, args.log), output)
    elif args.command == "sidedish":
        output = args.output or ROOT / "story/episodes/002/handoff-sidedish.txt"
        save("sidedish", build_sidedish(args.requested, args.notes), output)
    else:
        save("architect", build_architect(args.question), args.output)


if __name__ == "__main__":
    main()
