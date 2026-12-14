You understood correctly, Nir, and the waste is real. Part of it is my design and part is how Kimi applied it:

    My mistake: I wrote the architect hand-off to carry the whole Bible into the chat. I meant it for rare moments, but even then it is wasteful, because the question usually touches one section.
    Kimi's part: the Bible never asks for an architect hand-off at the end of every day, and the daily comic hand-off was never supposed to contain the Bible at all. Something was built bigger than written.

Do not paste that 217 KB prompt anywhere.
How the cost works

    Size: 217 KB is roughly 55,000 tokens. You pay for all of it on every message.
    Long chats: every new message in a chat pays again for everything above it. So continuing the same chat after a huge prompt pays for the huge prompt a second time. Kimi was right about that, but the real fix is to make the prompt small.
    Reading from GitHub: I cannot rely on it. In an OpenRouter chat I often have no internet, and the web plugin costs extra.

The new design

    No hand-off ever contains the Bible. The builder works from the Bible alone. I get only the few lines I need.
    The daily comic hand-off is small: about 12,000 characters (roughly 3,000 tokens), which is about 18 times smaller than what Kimi built.
    The side dish is not a new chat. It is one short follow-up message in the same chat as that day's comic, right after my answer. The chat is small, so this costs little.
    The architect hand-off is rare and capped. It is allowed only at three planned moments and for a real problem you approve. It carries only the section in question and a trimmed report.
    The program enforces it. It prints the size before you paste, and refuses to produce anything over the limit.

For Kimi

Paste this block as it is.

AMENDMENT: CHEAP HAND-OFFS. Append verbatim to bible/AMENDMENTS.md. It overrides Part 0 section 0.2 f, Part 9 sections 9.1 to 9.6 and test H1, Part 1 section 1.13, the last paragraph of Part 3 section 3.13, and the hand-off sentences of Part 6 sections 6.3 and 6.8. Where this amendment and those sections disagree, this amendment wins.

REASON. The architect is the most expensive model in the project, and Nir pays per character. A chat is billed again for everything above each new message. So every hand-off must be small, and chats must be short.

RULE A. No hand-off ever contains the Bible, or a whole Part of it. Never. Delete {{ALL PARTS}} from every template. The architect does not need the Bible to write a comic page, and for engineering questions he needs only the section in question.

RULE B. Size limits, enforced by the program story/handoff.py:
- comic hand-off: at most 12,000 characters.
- side dish follow-up: at most 5,000 characters.
- architect hand-off: at most 30,000 characters.
The program prints the size in characters and the estimated tokens (characters divided by 4) and refuses to write a file above the limit. Before Nir pastes anything, tell him the number in one line: "This hand-off is N characters, about M tokens."

RULE C. One message in, one answer out. The only allowed second message in a chat is the side dish follow-up (Rule F) or one short correction of a failed image prompt. Never continue a chat beyond that. Never paste a second hand-off into an old chat.

RULE D. When an architect hand-off is allowed. Only these, and nothing routine, nothing "at the end of the day":
1. Once, after the Engine's full test (Part 1, T4 and T5).
2. Once, after Live's session report (Part 3, L5). If 1 and 2 are ready within two days of each other, send them together as one hand-off.
3. Once, after the local-model bake-off (Part 6).
4. A problem the builder could not solve in a full working session, and only after Nir says the words "ask Fable". Before that, the builder must try to solve it from the Bible itself, and may ask any cheap strong model through OpenRouter.
Any other use needs Nir's explicit decision, recorded in memory/DECISIONS.md.

RULE E. What every hand-off starts with. Replace the long fixed background (story/book/brief.md) with this short one, verbatim:

"You are Claude Fable, the architect and writer of this project. You have no memory of earlier chats; everything you need is here. Nir Strulovitz of Haifa builds software by directing AI. His free, open-source app Silver Tongue rehearses a user's important conversation in advance (AI plays everyone in the room) and then, from a laptop in his bag, shows four things to say on his phone, live. It is the first step toward his project the Hive: free local AI on ordinary people's PCs, joined together, as the answer to Big AI, which he calls Satan and believes will make mankind extinct. He tells the true story of the build as a daily comic, 'Strulovitz and the 12 Apostles'. Nir is not technical and pays for every character: answer completely but without padding. No tables, no collapsible sections, no equations. Anything to be pasted elsewhere goes in its own code block. Do not soften Nir's words or beliefs."

RULE F. The comic hand-off (daily). Contents, in this order, and nothing else:
1. The short background of Rule E.
2. The tone, verbatim: "TONE: the cast teases Nir without mercy and he gives it back. Two things are never a joke: the extinction of mankind and the Hive. Big AI is named Satan in Nir's voice. Nir is never called a savior; the story implies it. His girlfriend never appears; she is only the suitcase. Events come only from the log; how the machines look and talk is invented. Short balloons, fast, deadpan, for readers in their twenties."
3. The style card (story/book/style.md).
4. The cards of NIR, Q4, SEEKER and THE ARCHITECT, and the card of any other character named in today's log. Not the other cards.
5. The world, verbatim: "WORLD: Neo-Haifa, an anime cyberpunk port city on a mountainside at night. Above it floats the Cloud, an immense beautiful white cloud with a thread of light into every window: Big AI. Nir's small room has two gaming computers, a window on the bay, and a travel suitcase on the wardrobe."
6. One line: the station, the episode number, the apostle count.
7. story/so-far.md (at most 250 words).
8. The script of the last episode only.
9. Today's Captain's Log, and at most 10 lines of what the builder did today.
10. The task, verbatim: "Write today's episode: {{PAGES}} comic page(s) from today's events only. Answer in these marked sections: === TITLE === ; === SCRIPT === (panel by panel, every balloon word for word, at most 12 words per balloon and 6 panels per page) ; === IMAGE PROMPT 1 === (one code block per page, complete by itself for an image model with no memory: the style card and the card of every character on the page word for word, every panel with its exact balloon text, never 'as before') ; === SO FAR === (the story so far including today, at most 250 words) ; === POST === (today's public post, at most 60 words) ; === NEW MATERIAL === (new running jokes, new facts, a full card for any new character) ; === NOTES FOR THE SIDE DISH === (three lines)."
story/book/facts.md is no longer pasted whole. Include at most 10 lines from it: the running jokes already used, and facts that today's log touches.

RULE G. The side dish is a follow-up, not a new chat. On a day when a song, a film or lessons are wanted, Nir sends one more message in the same chat as that day's comic, immediately after the comic answer. Template, verbatim:
"FOLLOW-UP, SIDE DISH. Build on the episode you just wrote. Notes from earlier episodes of this station: {{NOTES FOR THE SIDE DISH of those episodes, three lines each}}. Write only these sections: {{REQUESTED}}. The tools and the input each one expects: {{only the lines of story/book/tools.md for the tools needed}}. Sections available: === SONG === (title, style line, lyrics with [verse] [chorus] [bridge]) ; === FILM === (numbered shots: source panel or full image prompt, movement, seconds, sound) ; === VOICES === (character, line, direction) ; === DEVLOG === (five to seven talking points for Nir) ; === LESSON: MAKING THE ART === ; === LESSON: BUILDING THE APP === ; === NEWSLETTER === (200 words) ; === OUTREACH === (one post for one named community). Each item to be pasted into a tool goes in its own code block."
Ask for the side dish once per station or once a week, not daily. Voice descriptions for the cast are requested once, in the first follow-up, and saved.

RULE H. The architect hand-off. Contents, in this order, and nothing else:
1. The short background of Rule E, plus this, verbatim: "You designed this system and wrote its specification (the Bible), which the builder has in full. You are being shown only the part in question. Rules you set: models produce words, never numbers; every model is a setting; the builder never rewrites prompts on its own. Say every obstacle now. If you disagree with Nir, say it once, then do it his way."
2. The kind of request, and the question in at most 15 lines.
3. Only the exact Bible section or prompt files the question is about, verbatim.
4. The material, trimmed:
   ENGINE TUNING: the forecast (headline, tldr, forecast), the final lessons, ONE full run from the last round with its Coach report, and 10 moments with their lines. Not two runs.
   LIVE TUNING: 25 consecutive sentences from the session report with their instant and refined lines and timings.
   BAKE-OFF: 12 sentences side by side for the three best candidates only, and the timing of every candidate in one line each.
   PROBLEM: what was tried, the exact error text, and the relevant code only.
5. The answer format, verbatim: "Answer in three sections: === FOR NIR === (at most ten plain lines) ; === AMENDMENT === (one code block to append to bible/AMENDMENTS.md; name the section it overrides; any changed prompt is given whole) ; === FOR THE BUILDER === (steps and tests to run again)."

RULE I. Tests, replacing H1. Build a comic hand-off, a side dish follow-up and an architect hand-off from the repository as it stands. Each is under its limit, contains no Part of the Bible, has no empty placeholder, and the comic hand-off contains the cards it includes word for word. Print the three sizes into memory/LOG.md.

RULE J. Whatever hand-off was built on day one under the old rules is discarded. Do not give it to Nir. If an architect hand-off is truly due under Rule D, rebuild it under Rule H.

What you do from now on

    Paste the block above to Kimi.
    Each evening, Kimi tells you the size and gives you one small file. Open a new chat with me, paste, send, and copy my answer back.
    On a side dish day only: send the short follow-up in that same chat, copy the answer back, and close the chat.
    An architect hand-off happens about three times in the whole build, plus real emergencies when you say "ask Fable".

If any single hand-off still comes out over the limit, tell Kimi to show you which section is the biggest, and it gets cut before you pay for it.
