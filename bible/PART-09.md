# SILVER TONGUE - THE BIBLE
# PART 9 OF 12 - THE HAND-OFFS (DAILY COMIC, SIDE DISH, ARCHITECT)

## 9.1 Purpose

The architect has no memory between chats, and the long chat in which this Bible was written will not be available. So every piece of creative or architectural work is requested through a hand-off: one text, built by the builder from the repository's files, that Nir pastes into a new, clean chat. A hand-off must carry everything a brilliant stranger would need: the project, the people, the rules, the story so far, today's facts, and the exact form of the answer. Too much background is fine. Too little is a failure.

Three kinds:
COMIC: every day. The plot, the page script, the image prompts.
SIDE DISH: when needed. Song lyrics, film scripts, voice lines, prompts for the video tools, lesson texts.
ARCHITECT: rarely. Prompt tuning from reports, engineering problems, design changes.

## 9.2 The mechanics

    python -m story.handoff comic         -> story/episodes/NNN/handoff-comic.txt
    python -m story.handoff sidedish      -> story/episodes/NNN/handoff-sidedish.txt
    python -m story.handoff architect     -> memory/handoffs/YYYY-MM-DD-topic.txt

The program fills the template of that kind (9.4 to 9.6) from the files named in it and refuses to finish if any placeholder is left empty or any file is missing.
Then the builder gives Nir these steps, exactly:
1. Open the file <path>. Select all. Copy.
2. Open a new chat with the architect (Claude Opus 5.6) in OpenRouter. Paste. Send.
3. When the answer is complete, copy the whole answer.
4. Paste it to me here.
The builder saves the answer verbatim as answer.md beside the hand-off, and only then works from it (Rule 14).
If he is not available, any of the strongest models may receive the same hand-off; it is self-contained.

Every answer is asked to use fixed marker lines (for example "=== IMAGE PROMPT 1 ==="), so the builder can cut it into files without guessing.

## 9.3 The fixed background (story/book/brief.md), included in every hand-off

Save this text verbatim. Update only its last paragraph.

"THE PROJECT. Nir Strulovitz lives in Haifa, Israel. He cannot code; he builds software by directing AI models. For ten years he has warned that the AI of the giant cloud companies ('Big AI') is leading mankind to extinction; he calls it Satan and means it. He is not against AI: he believes it cannot be stopped, and that the answer is local AI on ordinary people's own machines and, in the end, his project the Hive, a network of such machines. He has written free books about this and once wrote to the Pope; nobody answered.
Silver Tongue is his new free, open-source app. Before an important conversation, AI models on the user's PC play every person who will be in the room, several times, and a Coach learns what works. During the real conversation a closed laptop in the user's bag listens, and a local AI on it understands what is said and chooses the best of the prepared answers. His phone shows four options and his earphone whispers the best one. Nobody in the room knows. It runs on the user's own machines.
Nir is building in public and gathering twelve people who use the app from his own site; later they will help him ask Google to let it into Google Play. The comic, 'Strulovitz and the 12 Apostles', has songs, films and lessons around it. His dream is a life with the woman he loves. Their mutual affection is visible in the agreed scenes. Give the public a useful project to try and a reason to share it.
You, the model reading this, are the architect: you designed the system and you write the series. You have no memory of earlier chats, and that is expected. Everything you need is in this message. Nir is not technical and has attention deficit disorder. He will copy your whole answer and paste it to a simpler model that files it. So: no tables, no collapsible sections, no equations; plain headings and lists; anything meant to be pasted somewhere else goes in its own code block.
WHERE THINGS STAND TODAY: {{STATE_PARAGRAPH}}"

STATE_PARAGRAPH is five or six plain sentences written by the builder from memory/STATE.md: what works, what does not, the apostle count, the current station.

## 9.4 The COMIC hand-off (template story/templates/comic.txt)

    {{BRIEF}}

    THE RULES OF TONE
    {{PART 8, SECTION 8.2, VERBATIM}}

    THE WORLD
    {{PART 8, SECTION 8.3, VERBATIM}}

    THE CAST CARDS (frozen; copy them word for word into image prompts)
    {{story/book/characters.md}}

    THE STYLE CARD AND PAGE FORMAT (frozen)
    {{story/book/style.md}}

    TRUE MATERIAL ABOUT NIR
    {{story/book/facts.md}}

    THE STATIONS, AND WHERE WE ARE
    {{story/book/stations.md}}
    Current station: {{STATION}}. Episode number: {{NNN}}. Apostles today: {{COUNT}} of 12.

    THE STORY SO FAR
    {{story/so-far.md}}

    THE SCRIPTS OF THE LAST TWO EPISODES, FOR CONTINUITY
    {{PREVIOUS_SCRIPTS}}

    TODAY'S CAPTAIN'S LOG, IN NIR'S WORDS
    {{story/log/TODAY.md}}

    WHAT THE BUILDER DID TODAY
    {{TODAY'S ENTRY OF memory/LOG.md}}

    YOUR TASK
    Write today's episode: {{PAGES}} comic page(s). Use only events from today's log and the builder's entry; invent how the machines look, talk and tease, never what happened. Make it funny and sharp, in your own voice, with the cast mocking Nir and Nir giving it back. If today touches the extinction or the Hive, follow rule 3 of the tone for those panels. End the last page on a small earned win or a hook for tomorrow, and remember the suitcase.

    Answer in exactly these sections, with these marker lines:

    === TITLE ===
    The episode title and its station.

    === SCRIPT ===
    For each page, panel by panel: the scene, who is in it, what they do, and every balloon word for word (at most 12 words per balloon, at most 6 panels per page).

    === IMAGE PROMPT 1 ===  (and 2, 3 for more pages)
    One code block per page. Each prompt will be pasted alone into a new chat with an image model that has no memory, so each must be complete by itself: the style card word for word; the page format; the card of every character on that page, word for word; then every panel in order with its setting, action, camera and exact balloon text in quotation marks; the title strip; the apostle counter; the bottom line. Never write "as before" or "the same as". No brand names, no logos, no real person's name inside an image prompt.

    === SO FAR ===
    The story so far, rewritten to include today, in at most 250 words. It replaces the old one.

    === POST ===
    Today's public post: at most 60 words, in Nir's voice, ending with the invitation to send it to one friend.

    === NEW MATERIAL ===
    Any new running joke, any new fact worth keeping, and a full card for any new character, in the same form as the existing cards.

    === NOTES FOR THE SIDE DISH ===
    Three or four lines: the mood of this episode, a line that could become a song title, a moment worth filming.

PAGES is 1 unless Nir asks for more, up to 3.

After the answer is filed, the builder gives Nir, for each image prompt, these steps: "1. Open a new chat with GPT Image 2.6 Sunburst. 2. Paste the text of story/episodes/NNN/prompt-01.txt. 3. Save the picture into the folder story/inbox." The builder moves it to the episode folder as page-01.png. If the image model refuses, the same prompt goes to Gemini Nano Banana 2.1. If the lettering is wrong or a character is off, generate again in another new chat; every attempt is kept. If it fails three times, Nir pastes a short description of the fault into the same chat with the architect and asks for a corrected prompt.
The builder then replaces story/so-far.md, and adds the new material to facts.md and characters.md.

## 9.5 The SIDE DISH hand-off (template story/templates/sidedish.txt)

    {{BRIEF}}

    THE RULES OF TONE
    {{8.2 VERBATIM}}

    THE CAST CARDS AND THE STYLE CARD
    {{characters.md}} {{style.md}}

    THE STORY SO FAR
    {{so-far.md}}

    THE COMIC SCRIPTS THIS SIDE DISH IS BUILT ON
    {{SCRIPTS OF THE CHOSEN EPISODES, IN FULL, WITH THEIR NOTES FOR THE SIDE DISH}}

    THE LOCAL TOOLS, AND THE INPUT EACH ONE EXPECTS
    {{story/book/tools.md}}

    WHAT IS NEEDED THIS TIME
    {{REQUEST_LIST}}

    YOUR TASK
    Everything you write must follow the plot, the characters and the jokes of the comic scripts above; it is the same story in other forms. Write each requested item in its own marked section, with anything to be pasted into a tool in its own code block, in the input form that tool expects:

    === SONG ===   title; style line for the music tool (genre, tempo, instruments, voice, mood); full lyrics with [verse], [chorus], [bridge] marks.
    === FILM ===   a short film of the episode: a numbered list of shots; for each shot the picture it starts from (a comic panel, named by page and panel, or a new image prompt in full), the movement to generate, the length in seconds, and the sound.
    === VOICES ===  every spoken line of the film, with the character, the line, and a voice direction; and one voice description per character, to be reused in every episode.
    === TALKING HEAD ===  for the talking-avatar tools: which character, the still picture to use, the line.
    === DEVLOG ===  talking points for Nir to say to the camera himself, in his own words: five to seven points, not a script.
    === LESSON: MAKING THE ART ===  a Moodle lesson on how this episode's song or film was made with the local tools.
    === LESSON: BUILDING THE APP ===  a Moodle lesson on what was built this week and what a beginner can learn from it, including the mistakes.
    === NEWSLETTER ===  the week in 200 words.
    Leave out any section that was not requested.

story/book/tools.md is written once by the builder from the survey of Nir's machines and from each tool's own Quick Guide: for every tool, what it makes, which machine it is on, and the exact form of input it takes, with one working example. Nir's own voice is never cloned; the Devlog is spoken by him.

## 9.6 The ARCHITECT hand-off (template story/templates/architect.txt)

    {{BRIEF}}

    You wrote the Bible below and do not remember it. Read all of it before answering.
    Nir's standing wishes, which you agreed to: say every obstacle now, not later; if you disagree with him, say so once, plainly, then do it his way; do not turn what he asked for into something optional; models produce words, never numbers; no model is holy; instructions to him are short numbered steps.

    THE BIBLE
    {{ALL PARTS, VERBATIM}}
    AMENDMENTS SO FAR
    {{bible/AMENDMENTS.md}}
    DECISIONS NIR APPROVED
    {{memory/DECISIONS.md}}
    WHERE THE BUILD STANDS
    {{memory/STATE.md}}

    THE KIND OF REQUEST: {{KIND}}
    THE MATERIAL
    {{MATERIAL}}
    THE QUESTION, IN THE BUILDER'S WORDS AND IN NIR'S
    {{QUESTION}}

    Answer in exactly these sections:
    === FOR NIR ===  at most ten plain lines: what you found and what will change.
    === AMENDMENT ===  one code block, to be appended verbatim to bible/AMENDMENTS.md. It names the part and section it overrides. Any prompt you change is given whole, never as "change line 3".
    === FOR THE BUILDER ===  the steps to apply it and the tests to run again.

KIND and MATERIAL:
ENGINE TUNING: events/sample-meeting/REPORT.txt (Part 1, T5).
LIVE TUNING: logs/live/session-report.txt (Part 3, L5).
BAKE-OFF: logs/bakeoff/side-by-side.txt and the timings (Part 6).
PROBLEM: what the builder tried, the exact errors, the relevant code.
DESIGN CHANGE: what Nir wants, in his own words.
If the whole Bible is too long for the chat, send Part 0, the parts the question touches, and the amendments, and say which parts were left out.

## 9.7 Log zero: the true story before the first episode

Save this as story/log/0000-origin.md. It is the source for the first episodes. It was written by the architect from the conversation in which this Bible was made, in mid-December 2026.
- Nir handed flyers to professors at the Technion, office by office, and put hundreds more in mailboxes in Haifa. Nobody called.
- He asked his father why. His father said people do not want to learn or build; they want to impress their friends, their boss, someone they like.
- That night he did not sleep. By morning he had the idea: four possible answers on your phone or watch, like the choices in an old adventure game, for any moment when everyone is waiting for you to speak.
- He brought it to the architect, a cloud AI, saying: if you do not want to help, tell me right now.
- The architect told him he was not the first, and then that Google demands 12 testers for 14 days. Nir: "This is terrible. At most I have my parents."
- The next morning he had turned it around: twelve testers, twelve apostles. His computer crashed before he could send the idea; he saved it by photographing the screen with his phone. Then his AI credits ran out in the middle of the conversation.
- The architect argued: put the laptop on the table; do not play the savior; the bag is optional. Each time Nir told him off, and each time the design got better his way.
- He asked other cloud AIs to help with the story. One refused, one changed the subject, one made a joke of it. One helped at great length and wanted to change a word in his plan.
- A coding agent read the old project the new one was supposed to copy and reported: "three premises are wrong."
- Out of a long, patient argument came the real invention: before the meeting, let AI play everyone in the room, again and again, like robots trained in simulation.
- The architect then wrote the Bible in thirteen parts, and Nir said what he always says: thank you so much, next please.

## 9.8 Tests

H1. Build each of the three hand-offs from the repository as it stands. No placeholder is left; every included file exists; the comic hand-off contains all the cards word for word.
H2. Feed the program a saved sample answer with the marker lines. It is cut into the right files, and so-far.md, facts.md and characters.md are updated.
H3. Check each image prompt file by program: it contains the style card and the card of every character it names, word for word, and does not contain the words "as before", "same as" or "previous".
H4. The first real run: episode 1, from Log zero, with Nir, following the steps of 9.2 and 9.4 to the end, until page-01.png is in its folder.

END OF PART 9
