# SILVER TONGUE - THE BIBLE
# PART 0 OF 12 - FOUNDATIONS
Written by the architect (Claude Fable) for Nir Strulovitz, 13 December 2026.

## 0.1 What we are building

Standing story rule: Nir and his girlfriend love each other. Show that love in both directions. Read the 16 December 2026 mutual love amendment in [AMENDMENTS.md](AMENDMENTS.md) before creative work.

Two things, on equal footing. Each feeds the other.

THE APP. Silver Tongue prepares one person ("our guy") for one real conversation and then helps him during it.
Before: AI models play every person in the room, several times, with variations. A Coach studies each run and learns what serves our guy. This is the Crystal Balls method applied to one meeting: shoot, read the wind, aim again.
During: a laptop in his bag hears the room. After every sentence it sends his phone four things he could say right now. The phone is the face of the system; the laptop is the workhorse.

THE SERIES. "Strulovitz and the 12 Apostles": a daily comic, with songs, films, lessons and a public log, telling the true story of building the app, gathering the twelve testers Google demands, and the larger mission behind it (local AI in the hands of ordinary people against Big AI; the Hive as the grail).

Author and owner: Nir Strulovitz, Haifa. Everything is free and open source. Code MIT, texts and art CC BY 4.0. English only.

## 0.2 How this Bible is used

a. The builder is the coding agent in OpenCode (DeepSeek or another). The architect is Claude Fable. The owner is Nir.
b. Each part is saved verbatim, word for word, as bible/PART-00.md to bible/PART-12.md. The builder never edits these files.
c. Every morning the builder reads all parts of the Bible, then memory/STATE.md, and continues from there.
d. The builder keeps three memory files and updates them at the end of every session, then commits and pushes:
   memory/STATE.md      where we are: milestone, step, what passed, what failed, the exact next action. Rewritten each time, short.
   memory/LOG.md        one dated entry per session, appended, never rewritten.
   memory/DECISIONS.md  every deviation from the Bible that Nir approved, with the reason.
e. Corrections from the architect arrive through Nir and are appended verbatim to bible/AMENDMENTS.md. An amendment overrides the part it names. Read AMENDMENTS.md every morning too.
f. The architect is not present day to day. He is reached only through hand-off prompts (Part 9): the builder writes one self-contained prompt with full background, Nir pastes it into a new chat, and pastes the answer back. Use this for the daily comic, for songs and films, and for engineering problems the builder cannot solve.
g. Nir is not a programmer and has attention deficit disorder. Every instruction to him is short, numbered, one action per step, with the exact text to copy and paste. Never ask him to edit code. Never give him two choices when one is clearly right. Tell him plainly when something failed.

## 0.3 The parts

0. Foundations (this part)
1. The Engine: the simulations
2. The Desk: the PC interface for preparing an event
3. Live: the laptop in the bag
4. The Wire: how the laptop and the phone talk
5. The Phone: the Android app
6. Going Local: local models, choosing them, installers for users
7. Release: GitHub, the APK, Google verification, Google Play, the site page
8. The Series Book: story, cast, style, tone, stations
9. The Hand-offs: daily comic, side dish, architect
10. The Side Dish and Publishing: songs, voices, films, Moodle, site
11. The Twelve: recruiting and keeping the apostles
12. After Christmas: the watch, the phone alone, other screens, the bridge to the Hive

## 0.4 The programs

ENGINE (Part 1). Python on the PC. Plays the simulations. Output: one text file, the Cheat Sheet.
DESK (Part 2). A local web page on the PC. Our guy describes the event, pastes his material, starts the Engine, reads the Forecast.
LIVE (Part 3). Python on the laptop in the bag. Hears through a USB microphone or through the phone's microphone, turns speech into text, produces four lines after every sentence.
WIRE (Part 4). The messages between laptop and phone over a local network with no internet.
PHONE (Part 5). The Android app. Shows the four lines all the time. The Whisper button speaks the best line in the earphone only when pressed. Contains no AI in this version.
STORY (Parts 8 to 11). Files, hand-off prompts and scripts that make and publish the series.

## 0.5 Vocabulary (use these exact words in code, files and prompts)

Event: one real conversation being prepared. One folder.
Our guy: the user. In code and JSON: OUR_GUY.
Person: anyone else in the room. Ids p1, p2, ...
Sheet: the written description of a person or of our guy.
Director: the model that writes the sheets and the variations.
Stage manager: the model that decides who speaks next in a simulation.
Cast: the models that play the persons. Different persons may be played by different models.
Avatar: the model that plays our guy inside a simulation.
Coach: the model that studies a finished run, with thinking on.
Variation: the twist that makes one run different from another.
Run: one simulated playing of the event. Round: one set of runs.
Lesson: one piece of plain advice from the Coach.
Moment: something a person said, with the four lines our guy could answer.
Cue: the sentence that triggers a moment.
Tone: one of four ways to answer. Tones are data, not code.
Cheat Sheet: the packed result of the Engine, one JSON file.
Forecast: the part of the Cheat Sheet he reads the night before.
Live brief: the short text the live model reads before every suggestion.
Whisper: the button, and the act of speaking the best line into the earphone.
Session: one real conversation, from Start to End on the phone.
Hand-off: a self-contained prompt for a new chat with the architect.
Series Book: the files that define the series (Part 8).
Captain's Log: Nir's daily account of what really happened.
Station: one chapter of the series. Apostle: one tester. Side dish: everything in the series other than the comic.

## 0.6 Rules for the builder

Rule 1. No database. Data lives in JSON and text files.
Rule 2. Models produce words, never numbers. No scores, no probabilities, no ratings. Where a choice is needed the model names it in a word. Counting is done by Python only.
Rule 3. Every model is reached through an OpenAI-compatible HTTP endpoint named in config/settings.env. Each role has its own model line. Any role can point anywhere: OpenRouter, a local server, a rented machine. No model name appears in code. No model is holy; the defaults are a starting point.
Rule 4. Development uses fast cloud models through OpenRouter for every role, including the live role. A local model is not used until the whole chain works end to end (milestone A6). It then enters by editing settings lines only (Part 6).
Rule 5. Every job is resumable. Save after every step, keep a status per step, skip what is done.
Rule 6. Every stage has a test the builder runs alone, with files in place of a live human voice. Test audio is recordings of native English speakers. Nir's voice and his girlfriend's voice are never used for tests and never cloned.
Rule 7. Ask models for JSON, validate, retry up to 3 times with the rejection reason, log the failure, continue.
Rule 8. Documents for Nir never contain tables or collapsible sections. Formulas, if any, are LaTeX code.
Rule 9. Dependencies stay minimal and are listed in each part. Do not add a framework to save ten lines.
Rule 10. When something in this Bible is impossible or clearly worse in practice, say so to Nir plainly and propose the alternative. Record his answer in memory/DECISIONS.md. Never deviate silently.
Rule 11. Spending guard. Every program that calls a paid model counts its calls and tokens, stops cleanly at a limit in the settings, and prints the totals. Nothing is ever left running that bills by the hour.
Rule 12. Privacy by construction. Real events are git-ignored. Live keeps the audio in memory only and never writes it to disk. The transcript of a session is deleted when the session ends. API keys live only in config/settings.env, which is git-ignored.
Rule 13. Two computers, one git repository as the only synchronization. Every work session begins with git pull and ends with git commit and git push.
Rule 14. What the hand-offs return (plot, scripts, lyrics, prompts) is the architect's text. The builder files it verbatim and builds on it. Simple models may add flavor to the side dish, but they follow the comic's plot.

## 0.7 Decisions already made (do not reopen them)

These were settled between Nir and the architect. They are listed so that nobody re-argues them later.
a. The laptop in the bag is the main mode, not an option.
b. The phone app is built first among the user-facing pieces and is the face of the system. In this version it has no AI inside.
c. A suggestion appears after every sentence heard, on the screen, continuously. The earphone speaks only when Whisper is pressed.
d. The system does not try to recognize who is speaking. It cares only about what was said. Our guy ignores suggestions that follow his own words.
e. Filler lines are a last resort. The system always tries to give the real thing.
f. The live model never uses thinking. Thinking belongs to the simulations.
g. Simulations may run on cloud models chosen by the user through OpenRouter, or on local models. The Desk shows one plain line saying which, because cloud simulations send his pasted material to that provider.
h. The user may paste any material he chooses about himself and about others. The app does not scrape anything by itself. He is an adult and responsible for his use; one plain notice screen says so.
i. English only. No Hebrew, now or later in this Bible.
j. The watch, and a phone that works with no laptop, come after Christmas (Part 12).
k. The APK on GitHub comes before Google Play. Google Play follows when twelve testers have completed fourteen days.
l. The app is free. Nothing is sold.
m. Which models are already installed on Nir's computers does not matter. Download candidates and pick the best (Part 6).
n. Series tone: the cast teases Nir without mercy, and he can take it. Two things are never a joke: the extinction of mankind and the Hive as its salvation. The enemy, Big AI, is named Satan in Nir's own voice. Nir is never named a savior; the story implies it. Nir's girlfriend never appears and no detail about her is ever given. The truth is the guide: episodes follow what really happened.

## 0.8 Repository layout (github.com/strulovitz/silver-tongue)

    bible/                 PART-00.md ... PART-12.md, AMENDMENTS.md
    memory/                STATE.md, LOG.md, DECISIONS.md
    config/                settings.example.env, tones.json
    prompts/               one text file per prompt
    engine/                Part 1
    desk/                  Part 2
    live/                  Part 3
    android/               Part 5
    local/                 Part 6
    release/               Part 7
    story/                 Parts 8 to 11
    events/sample-meeting/ the only event kept in git
    testdata/              recorded audio and transcripts for tests
    logs/                  git-ignored

Large media (video, audio masters) do not go into git. They go to the shared big-files folder that Syncthing already copies between the two computers; story/ keeps only their file names.

## 0.9 Build order

Two tracks run side by side. Track A is built on the laptop (Debian 13, RTX 5090). Track B is run on the desktop and by Nir.

Track A, the app:
A1. Day one (0.10).
A2. Engine passes its full test on the sample meeting (Part 1).
A3. Live answers a recorded meeting with four lines after every sentence (Part 3).
A4. The phone shows those lines and Whisper speaks (Parts 4 and 5).
A5. The Desk creates and runs an event from the browser (Part 2).
A6. Real-room test: Rode microphone, laptop in the bag, phone on the table.
A7. Local models enter (Part 6).
A8. Release on GitHub (Part 7). Target: Christmas 2026.
A9. Google Play closed test, started the day twelve apostles exist (Parts 7 and 11). It does not wait for A7.

Track B, the series:
B1. The Series Book is saved (Part 8) and the first hand-off is made (Part 9).
B2. Episode 1 and the call for the twelve go public (Parts 10 and 11). As early as possible: Google's fourteen days cannot be shortened.
B3. The daily rhythm: Captain's Log, hand-off, comic page, filing, publishing.
B4. The side dish: songs, voices, films, lessons.

When time is short, the order of sacrifice is: side dish first, then the Desk's comfort features. The Engine, Live, the Phone and the daily comic are never sacrificed.

## 0.10 Day one, before any feature

For Nir:
1. Open a Google Play Console personal account (25 dollars, government ID). The steps are in Part 7. Do it today.
2. Put an OpenRouter key into config/settings.env when the builder asks.

For the builder, on the laptop:
a. Battery test. Laptop unplugged, lid closed, inside a bag with the top open. Run a steady GPU load for 20 minutes. Record generation speed plugged and unplugged, the temperature, and the battery percent lost. This measures the hardware; it is not development with a local model. It is the largest unknown of the project. Report the plain facts to Nir.
b. Lid test. Confirm the laptop keeps running with the lid closed; if not, change the system setting and record how.
c. Microphone test. Record 30 seconds from the Rode receiver on USB; confirm speech is clear from across a room.
d. Link test. Phone hotspot on, mobile data off; the laptop joins; ping both ways. If the phone refuses to start the hotspot, create the hotspot on the laptop with nmcli and let the phone join. Record which way works.
e. Android tools. Install the full JDK, the Android command-line tools and adb; confirm "adb devices" lists the Samsung S22 Ultra.
f. Create the repository with the layout of 0.8, save this part, create the memory files.

END OF PART 0
