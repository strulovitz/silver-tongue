# SILVER TONGUE - THE BIBLE
# PART 3 OF 12 - LIVE (THE LAPTOP IN THE BAG)

## 3.1 Purpose

Live is the workhorse. It runs on the laptop, with the lid closed, in the bag. It hears the room, turns speech into text, and after every sentence produces four lines for our guy and sends them to the phone. It does this in two speeds:
INSTANT: the lines of the closest simulated moment, within a fraction of a second.
REFINED: four lines written for this exact moment by the live model, about two seconds later, replacing the instant ones.

Start it with:  python -m live      (or the "Go live" button on the Desk)

## 3.2 The chain, one sentence at a time

    microphone -> listener (cuts speech into sentences) -> speech-to-text -> matcher (instant lines) -> live model (refined lines) -> phone

Each box is one small Python module in live/ with one job, so that any of them can be replaced without touching the others:
    audio.py      the sound sources
    listener.py   voice detection and cutting into sentences
    stt.py        speech-to-text behind one interface
    matcher.py    nearest simulated moments
    writer.py     the live model call
    session.py    the state of one session, in memory only
    health.py     battery, temperature
    server.py     the WebSocket server for the phone (messages in Part 4)

## 3.3 Sound sources (audio.py)

Three sources, one interface that yields 16 kHz mono float audio in chunks of 100 milliseconds:
USB: a microphone on the laptop, for example the Rode receiver. Chosen by a name fragment in MIC_DEVICE. "python -m live.devices" lists the devices. Resample to 16 kHz if the device gives another rate.
PHONE: sound sent by the phone app over the Wire, for users with no wireless microphone.
FILE: a WAV file, fed at real speed or as fast as possible. This is the source for all tests.
MIC_SOURCE=auto means: use PHONE if the phone is sending sound, otherwise USB.
The microphone is opened only while a session is running. Sound lives in memory only and is never written to disk.

## 3.4 Cutting into sentences (listener.py)

Use Silero voice detection through onnxruntime (the pysilero-vad package, or the voice detection of sherpa-onnx; whichever installs cleanly), wrapped in one class.
The rule:
- Speech starts when voice is detected.
- A sentence ends when there has been no voice for SILENCE_MS (600).
- If speech goes on without a pause for MAX_UTTERANCE_SECONDS (12), cut there anyway, so a long speaker still produces suggestions while he talks.
- Drop pieces shorter than 0.4 seconds.
Each piece goes to speech-to-text as one unit.

## 3.5 Speech-to-text (stt.py)

One interface: transcribe(audio) -> text. The engine is chosen by STT_ENGINE.
First engine: faster-whisper with the model large-v3-turbo on the GPU. It is the best documented and is robust to room noise.
Second engine, to compare in Part 6: Parakeet TDT 0.6B v3 through sherpa-onnx.
Speech-to-text is ordinary local software and runs locally from the first day. Rule 4 is about language models.
Known fault: speech models invent text from near-silence ("Thank you.", "Thanks for watching."). Keep a short list of such phrases in live/phantoms.txt and drop a piece when its whole text is on the list.

## 3.6 The matcher (matcher.py)

At the start of a session:
1. Load the Cheat Sheet of the active event.
2. Build the list of cue sentences: for every moment, its cue and each of its also_heard_as, each pointing back to its moment.
3. Load live/background.txt: about 300 ordinary sentences that belong to no event (greetings, logistics, "can you hear me", weather, coffee). The builder creates this file once with a model and keeps it in git.
4. Turn every cue sentence and every background sentence into a vector.

The vector model: all-MiniLM-L6-v2 in ONNX form, with its tokenizer.json, run with the onnxruntime and tokenizers packages. The same two files will be used inside the phone in Part 12, so keep them in local/models/minilm/. The exact recipe, which must not vary: tokenize with a limit of 128 tokens; run the model; average the token vectors using the attention mask; scale the result to length 1. The closeness of two sentences is the dot product of their vectors.

For every new sentence:
1. Make two queries: the new sentence alone, and the previous sentence joined to the new one.
2. For each query find the closest cue sentences. Keep the NEAREST_MOMENTS (3) closest distinct moments.
3. Instant lines: if the single closest sentence of all is a cue, send the four lines and the best tone of its moment at once. If the closest sentence is a background sentence, send no instant lines; the phone shows that new lines are coming.
There is no tuned threshold. The background sentences are the yardstick.
The nearest moments always go to the writer, whatever the instant decision was.

## 3.7 The writer (writer.py)

One call to the model named in MODEL_LIVE, thinking off, at most LIVE_MAX_TOKENS (200) tokens, timeout LIVE_TIMEOUT_SECONDS (8). During development this is a fast cloud model (Rule 4).

The system message is built once per session and is identical for every call, so that a local server can keep it cached (Part 6). File prompts/live_system.txt:
    You help one person, {{OUR_GUY_NAME}}, during a real conversation that is happening right now. After each sentence heard in the room you give him four short things he could say next, one in each tone. You serve only his interest.
    WHAT YOU KNOW ABOUT HIM AND THE ROOM:
    {{LIVE_BRIEF}}
    LESSONS FROM THE SIMULATIONS:
    {{LESSONS}}
    THE PEOPLE AND WHAT TO EXPECT FROM EACH:
    {{PEOPLE}}
    THE TONES:
    {{TONES}}
    RULES: Each line is at most 14 words, sayable in one breath, specific to what was just said, and uses his facts when they help. Never generic. Do not stall when a real answer exists. You do not know who spoke. If the newest sentence sounds like his own words, give him what to say next to press his point. Return only this JSON object: {"lines": {"TONE_KEY": ""}, "best": "TONE_KEY"}

The user message changes every time. File prompts/live_turn.txt:
    WHAT HAS HAPPENED SO FAR:
    {{SO_FAR}}
    THE LAST SENTENCES HEARD:
    {{RECENT}}
    SIMILAR MOMENTS FROM THE SIMULATIONS, AND WHAT WORKED THERE:
    {{NEAREST}}
    THE NEWEST SENTENCE:
    {{NEWEST}}

RECENT is the last CONTEXT_SENTENCES (12) sentences. NEAREST lists, for each nearest moment, its cue, its situation and its best line.
The answer is checked: four tone keys, a known "best", each line within the word limit. If the check fails or the call times out, do not retry; the instant lines stay on the phone, and if there were none, send the last_resort lines of the Cheat Sheet. This is the only place last_resort is used.

Latest wins. If a new sentence arrives while the writer is still working on an older one, abandon the older call and start a new one. Never send refined lines for a sentence that is no longer the newest.

The story so far. Every SUMMARY_EVERY (20) sentences, a background task asks the same model to condense everything older than the recent window. File prompts/live_sofar.txt:
    EARLIER SUMMARY:
    {{SO_FAR}}
    SENTENCES SINCE THEN:
    {{SENTENCES}}
    In at most 120 words, say what has happened so far in this conversation, for an assistant helping {{OUR_GUY_NAME}}: what was decided, what is still open, who is pushing for what, and how it stands for him.
    Return: {"so_far": ""}
This task never delays a suggestion. If it fails, keep the earlier summary.

## 3.8 The session (session.py)

Two states: IDLE and SESSION.
On start, Live loads the Cheat Sheet, the vectors and the speech model, starts the server, and waits in IDLE. Our guy closes the lid and puts the laptop in the bag.
The phone starts and ends a session (Part 4). In SESSION the microphone is open and the chain runs.
At the end of a session, the transcript, the summary and all sound buffers are erased from memory. Nothing of them was ever on disk (Rule 12).
Logs hold times and events, never the words. One setting, DEBUG_TRANSCRIPTS=off, may be turned on for tests with test audio only; when it is on, Live says so in every status message.

## 3.9 Bag mode (health.py and the launcher)

Lid: on Linux, start Live under "systemd-inhibit --what=handle-lid-switch:sleep:idle", so the lid and the idle timer are ignored only while Live runs and nothing is changed permanently. Windows is handled in Part 6.
Health: every 30 seconds read the battery percent, whether the laptop is on mains, and the GPU and CPU temperatures (psutil, and nvidia-smi for the GPU). Send them to the phone in the status message.
Warnings, as words in the status message: battery below BATTERY_WARN (20) "low", below BATTERY_URGENT (10) "urgent"; GPU above GPU_TEMP_WARN (85) "hot".
The first-start instructions for the user, shown by the Desk: "Put the laptop in the bag with its air vents toward the opening, and leave the bag open at the top."

The Desk gains three routes: POST /api/live/start (launches Live for the active event), POST /api/live/stop, GET /api/live/status (idle, in session, phone connected or not, health). The Desk home shows this status and the pairing code (Part 4).

## 3.10 Settings (the Live lines of config/settings.example.env)

    MODEL_LIVE=
    THINKING_LIVE=off
    LIVE_MAX_TOKENS=200
    LIVE_TIMEOUT_SECONDS=8
    LIVE_PORT=8771
    STT_ENGINE=faster-whisper
    STT_MODEL=large-v3-turbo
    STT_DEVICE=cuda
    MIC_SOURCE=auto
    MIC_DEVICE=
    SILENCE_MS=600
    MAX_UTTERANCE_SECONDS=12
    CONTEXT_SENTENCES=12
    SUMMARY_EVERY=20
    NEAREST_MOMENTS=3
    BATTERY_WARN=20
    BATTERY_URGENT=10
    GPU_TEMP_WARN=85
    DEBUG_TRANSCRIPTS=off

Packages for Live: fastapi, uvicorn, numpy, sounddevice, soxr, onnxruntime, tokenizers, faster-whisper, psutil, requests.

## 3.11 Test material (testdata/)

a. Real room speech: one meeting from the AMI Meeting Corpus (free, CC BY 4.0), both the close-microphone mix and one far-microphone channel, with its reference transcript. Cut a 10-minute piece.
b. A matching conversation: add "python -m engine.extra_run <id>", which plays one new run of an event with a fresh variation and saves it under testdata/ without adding it to the Cheat Sheet. Turn that run into sound with any local text-to-speech that has several distinct native-English voices (Piper is the simplest), one voice per person, with natural pauses between turns. Save it as testdata/sample-run.wav. These are synthetic voices; nobody's real voice is cloned.

## 3.12 Pitfalls

a. The sound callback must only put chunks into a queue. All work happens in other threads.
b. One slow step must never block the chain. A sentence that arrives while the speech model is busy waits in a queue; if three are waiting, join them into one.
c. The speech model and, later, the local language model share one GPU. Load the speech model once and keep it loaded.
d. The system message must be byte-for-byte identical within a session, or the cache of a local server is lost.
e. Never print or log the words of a real session.
f. If the phone disconnects during a session, keep listening and keep the newest lines; send them when it returns.
g. Do not try to guess who is speaking. Decision 0.7 d.

## 3.13 Tests (the builder runs these alone)

L1. "python -m live.devices" lists the microphones. Record 5 seconds from the USB microphone into memory and print its loudness.
L2. Speech-to-text on the AMI piece, close mix and far channel. Write both transcripts beside the reference in logs/live/stt-compare.txt and read them. Python may count differing words; no model judges this.
L3. The listener on the same piece: print each sentence with its start and end time. Sentences must not be cut in the middle of a word and must not run past 12 seconds.
L4. The matcher: for 20 moments of the sample Cheat Sheet, use an also_heard_as sentence as the query with that sentence removed from the index. The right moment must be among the nearest three in nearly all cases; list the misses.
L5. The whole chain on testdata/sample-run.wav at real speed, with no phone. Write logs/live/session-report.txt: for every sentence heard, the sentence, the instant lines or "none", the refined lines, the best tone, and the seconds from end of speech to instant and to refined. Plain text, no tables.
L6. Latest wins: feed the same file at triple speed and confirm from the log that abandoned calls never produced lines.
L7. Privacy: run L5 with DEBUG_TRANSCRIPTS=off, end the session, then search the whole repository folder and logs for a sentence known to be in the file. It must not be found.
L8. Bag run: loop the file for 30 minutes on battery with the lid closed and the laptop in the bag. Record battery percent lost, highest temperatures, and whether the timings of L5 held.

The first session-report.txt goes to the architect once, through an architect hand-off (Part 9), together with the Engine's REPORT.txt if that has not been sent yet.

Milestone A3 is reached when L1 to L7 pass. L8 is run as soon as A3 is reached and its plain results are told to Nir.

END OF PART 3
