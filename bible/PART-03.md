# SILVER TONGUE - THE BIBLE
# PART 3 OF 12 - LIVE (THE LAPTOP IN THE BAG)

## 3.1 Purpose

Live is the workhorse. It runs on the laptop, with the lid closed, in the bag. It hears the room, turns speech into text, and a capable local model understands each new sentence and decides:
PREPARED: one of the moments the Engine prepared fits. Its four lines go to the phone, and the earphone says the best one. This is the normal case.
NEW: something needs an answer and nothing prepared fits. The same model writes four new lines. Slower and weaker, and much better than silence.
QUIET: nothing needs an answer.
The choice is made by meaning, by a model, never by counting similar words (decision 0.7 o).

Start it with:  python -m live      (or the "Go live" button on the Desk)

## 3.2 The chain, one sentence at a time

    microphone -> listener (cuts speech into sentences) -> speech-to-text -> chooser (the live model) -> phone screen and earphone

Each box is one small Python module in live/ with one job, so that any of them can be replaced without touching the others:
    audio.py      the sound sources
    listener.py   voice detection and cutting into sentences
    stt.py        speech-to-text behind one interface
    chooser.py    the live model: choose, write, story so far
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

## 3.6 The chooser (chooser.py)

One model does all of it: the one named in MODEL_LIVE, on this laptop, thinking off.
The first choice is Qwen3.8 27B through Ollama. Its variant is made from local/modelfiles/silver-live.Modelfile, which sets a context of 16384:
    ollama create silver-live -f local/modelfiles/silver-live.Modelfile

Measured by the architect on 1 January 2027 on the laptop, on mains power, with exactly the prompts below and the 51 moments of the sample meeting:
- Choosing took about 1.5 seconds at the start of a meeting and about 2.5 after thirty sentences. When new lines had to be written, about 5 seconds in all.
- On the 20 sentences of test L4, where the vectors found 6: 9 times the exact moment, 7 times another moment, and by reading, those answers fitted too; 1 time it wrote new lines; 3 times it was quiet, on statements that ask nothing.
- The live model and the speech model together take about 21 GB of the 24 GB of graphics memory.
- On battery it has not been measured. Test L8 is for that.

At the start of a session:
1. Load the Cheat Sheet of the active event.
2. Build the system message from prompts/live_system.txt, once. MOMENTS is one line per moment: its id, its cue, its situation, and its best line, separated by " | ".
3. Send one call with the sentence "Hello." and throw the answer away. This loads the model and lets the server read the long beginning once; the first load takes up to a minute. Only then is Live ready.

For every new sentence:
1. Send the system message and prompts/live_choose.txt. At most CHOOSE_MAX_TOKENS (80) tokens, temperature 0.2, JSON form, thinking off.
   RECENT is the last CONTEXT_SENTENCES (12) sentences before the newest. OFFERED is the last 4 answers sent to the phone, each as "id: best line", or "new: best line".
2. Python checks the answer: "choice" is a known id, "none" or "quiet"; "best" is a tone key. If "best" is wrong, use the best tone stored in the moment.
3. A known id: send that moment's four lines from the Cheat Sheet, kind "prepared", at once. The lines are copied from the file by Python; the model never retypes them.
4. "none": tell the phone "pending", then send the same system message and prompts/live_write.txt, at most WRITE_MAX_TOKENS (220) tokens. Send the result as kind "new".
5. "quiet": tell the phone "quiet".
6. A repeated moment. If the chosen moment is among the last 4 offered, Python takes as best the next tone of that moment that was not yet whispered, so he never hears the same words twice in a row.

Checking the written lines: four tone keys, none empty. The prompt asks for 12 words; Python accepts up to 18. A longer line is dropped, not the whole answer; if the best one was dropped, the first remaining one becomes the best. On 1 January a strict limit of 14 was the main reason that 16 of 38 answers were lost; that must not happen again.
If a call fails, times out (LIVE_TIMEOUT_SECONDS), or nothing usable remains: no retry; send the last_resort lines, kind "last_resort". This is the only place last_resort is used, and the earphone does not say them.

One call at a time, newest first. The laptop has one graphics card, so two calls together only slow each other.
- While a call runs, new sentences are only collected.
- If a new sentence arrives during a call, cancel the call and start again with the newest sentence as NEWEST. Use streaming and close the connection; that is what makes the server stop working on it.
- But never cancel twice in a row. After one cancelled call, the next one is allowed to finish and its answer is sent, even if a newer sentence has been heard meanwhile. Without this rule a fast conversation would never get an answer.

## 3.7 The prompts of the chooser

The system message is built once per session and is byte-for-byte identical in every call, so the server keeps it ready and reads only the short part that changes. This is what makes a long list of moments affordable.

prompts/live_system.txt
    You are the secret advisor of {{OUR_GUY_NAME}} during a real conversation that is happening right now. You hear what the room says. He sees four answers on his phone and hears the best one in his earphone. You serve only his interest.
    WHAT YOU KNOW ABOUT HIM AND THE ROOM:
    {{LIVE_BRIEF}}
    LESSONS FROM THE SIMULATIONS:
    {{LESSONS}}
    THE PEOPLE AND WHAT TO EXPECT FROM EACH:
    {{PEOPLE}}
    THE FOUR TONES:
    {{TONES}}
    THE PREPARED MOMENTS (number | what was heard | what was really going on | the prepared answer):
    {{MOMENTS}}
    YOUR JOB, EACH TIME A NEW SENTENCE IS HEARD:
    First understand it: what does the speaker want from {{OUR_GUY_NAME}} now? Use the sentences before it. Nobody tells you who spoke, and a sentence may be cut in the middle.
    Then choose the prepared moment whose prepared answer would serve him best if he said it right now. Judge by meaning: whether that answer truly replies to what was just said. Shared words prove nothing, and different words may mean the same. The speaker and the exact wording may differ from the rehearsal. If several fit, take the one that replies most exactly to the newest sentence. Prefer one that was not offered a moment ago, unless the same thing is being asked again.
    Two other choices exist, for the cases where no prepared answer should be used:
    none: someone is asking, pushing, accusing, offering or deciding something that matters to him, and no prepared answer would make sense as a reply. A wrong answer is worse than none.
    quiet: nothing needs an answer from him now. Greetings, small talk, practical remarks, a question put by name to somebody else, or his own words. {{OUR_GUY_NAME}} is in the room too, and you hear him like everybody else: a sentence that defends his own side, explains his own work as "I" or "we", or puts a question to another person by name is most probably himself speaking. A demand, an accusation, an offer or a decision that touches him is never quiet.
    You do not write any lines unless you are asked to in a later message.
    Return only this JSON object: {"means": "what the speaker wants from him now, at most 12 words", "choice": "m0000 or none or quiet", "best": "TONE_KEY"}
    "best" is the tone that serves him best at this moment.

prompts/live_choose.txt
    WHAT HAS HAPPENED SO FAR:
    {{SO_FAR}}
    THE LAST SENTENCES HEARD:
    {{RECENT}}
    ANSWERS ALREADY OFFERED TO HIM, NEWEST LAST:
    {{OFFERED}}
    THE NEWEST SENTENCE:
    {{NEWEST}}

prompts/live_write.txt
    WHAT HAS HAPPENED SO FAR:
    {{SO_FAR}}
    THE LAST SENTENCES HEARD:
    {{RECENT}}
    THE NEWEST SENTENCE:
    {{NEWEST}}
    Nothing we prepared answers this. Now write four answers yourself for {{OUR_GUY_NAME}} to say right now, one in each tone. Each one: at most 12 words, sayable in one breath, a direct reply to the newest sentence, pushing toward what he must get. Take a position. Do not merely agree, and do not only promise to check later if the facts above already give an answer. Use only the facts above and words spoken in the room. Never invent a number, a date, a promise or an approval.
    Return only this JSON object: {"lines": {"TONE_KEY": ""}, "best": "TONE_KEY"}

The story so far. Every SUMMARY_EVERY (20) sentences the same model condenses everything older than the recent window. It gets the same system message, then prompts/live_sofar.txt:
    EARLIER SUMMARY:
    {{SO_FAR}}
    SENTENCES SINCE THEN:
    {{SENTENCES}}
    In at most 120 words, say what has happened so far in this conversation, for an assistant helping {{OUR_GUY_NAME}}: what was decided, what is still open, who is pushing for what, and how it stands for him.
    Return: {"so_far": ""}
It runs only when no sentence is waiting, and it is cancelled when one arrives; it is tried again at the next quiet moment. It never delays an answer. If it fails, keep the earlier summary.

Two things these prompts do not do perfectly, seen in the test and accepted for now:
a. Our guy's own words. The model recognizes them only part of the time, so an answer may come after he himself spoke. He presses once to stop it.
b. When a surprising thing is said (a sudden call for a vote), it sometimes chooses a prepared answer that fits only halfway. The cure is better preparation: gaps.txt in Part 1 now asks for such moves.

## 3.8 The session (session.py)

Two states: IDLE and SESSION.
On start, Live loads the Cheat Sheet, the live model and the speech model, starts the server, and waits in IDLE. Our guy closes the lid and puts the laptop in the bag.
The phone starts and ends a session (Part 4). In SESSION the microphone is open and the chain runs.
At the end of a session, the transcript, the summary and all sound buffers are erased from memory. Nothing of them was ever on disk (Rule 12).
Logs hold times and events, never the words. One setting, DEBUG_TRANSCRIPTS=off, may be turned on for tests with test audio only; when it is on, Live says so in every status message.

## 3.9 Bag mode (health.py and the launcher)

Lid: on Linux, start Live under "systemd-inhibit --what=handle-lid-switch:sleep:idle", so the lid and the idle timer are ignored only while Live runs and nothing is changed permanently. Windows is handled in Part 6.
Health: every 30 seconds read the battery percent, whether the laptop is on mains, and the GPU and CPU temperatures (psutil, and nvidia-smi for the GPU). Send them to the phone in the status message.
Warnings, as words in the status message: battery below BATTERY_WARN (20) "low", below BATTERY_URGENT (10) "urgent"; GPU above GPU_TEMP_WARN (85) "hot".
The first-start instructions for the user, shown by the Desk: "Close the laptop and put it in the bag with its air vents toward the opening, and leave the bag open at the top. Charge it fully before you go."

The Desk gains three routes: POST /api/live/start (launches Live for the active event), POST /api/live/stop, GET /api/live/status (idle, in session, phone connected or not, health). The Desk home shows this status and the pairing code (Part 4).

## 3.10 Settings (the Live lines of config/settings.example.env)

    MODEL_LIVE=silver-live
    LIVE_BASE_URL=http://localhost:11434/v1
    LIVE_API_KEY=ollama
    LIVE_THINKING_STYLE=ollama
    THINKING_LIVE=off
    CHOOSE_MAX_TOKENS=80
    WRITE_MAX_TOKENS=220
    LIVE_TIMEOUT_SECONDS=12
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
    BATTERY_WARN=20
    BATTERY_URGENT=10
    GPU_TEMP_WARN=85
    DEBUG_TRANSCRIPTS=off

Packages for Live: fastapi, uvicorn, numpy, sounddevice, soxr, onnxruntime (for the voice detection only), faster-whisper, psutil, requests.

## 3.11 Test material (testdata/)

a. Real room speech: one meeting from the AMI Meeting Corpus (free, CC BY 4.0), both the close-microphone mix and one far-microphone channel, with its reference transcript. Cut a 10-minute piece.
b. A matching conversation: add "python -m engine.extra_run <id>", which plays one new run of an event with a fresh variation and saves it under testdata/ without adding it to the Cheat Sheet. Turn that run into sound with any local text-to-speech that has several distinct native-English voices (Piper is the simplest), one voice per person, with natural pauses between turns. Save it as testdata/sample-run.wav. These are synthetic voices; nobody's real voice is cloned.

## 3.12 Pitfalls

a. The sound callback must only put chunks into a queue. All work happens in other threads.
b. One slow step must never block the chain. A sentence that arrives while the speech model is busy waits in a queue; if three are waiting, join them into one.
c. The speech model and the live model share one graphics card, about 21 of 24 GB. Load each once and keep both loaded. Nothing else uses the card during a session.
d. The system message must be byte-for-byte identical within a session, or every answer takes many seconds longer. No time, no counter, no changing order in it.
e. Never print or log the words of a real session.
f. If the phone disconnects during a session, keep listening and keep the newest lines; send them when it returns.
g. Do not add voice recognition of persons. Decision 0.7 d.
h. A cut context looks like a stupid model. Ollama cuts long prompts without warning. Print the prompt tokens of the first call and compare with the context of the variant.

## 3.13 Tests (the builder runs these alone)

L1. "python -m live.devices" lists the microphones. Record 5 seconds from the USB microphone into memory and print its loudness.
L2. Speech-to-text on the AMI piece, close mix and far channel. Write both transcripts beside the reference in logs/live/stt-compare.txt and read them. Python may count differing words; no model judges this.
L3. The listener on the same piece: print each sentence with its start and end time. Sentences must not be cut in the middle of a word and must not run past 12 seconds.
L4. The choice. Run "python -m live.choose_check" (the architect's own test program, already in the repository). It takes the first 20 moments of the sample Cheat Sheet and uses one also_heard_as sentence of each as the newest sentence; then the meeting in testdata/extra-run.json, which the Cheat Sheet has never seen; then ordinary small talk. Passed when: every answer is valid; at least 14 of the 20 get a prepared moment; all the small talk is quiet; the median time of a choice on mains is at most 3 seconds. Whether the chosen answer fits is judged by reading, never by the moment number, because the moments contain near twins. Write into memory/LOG.md every answer that does not reply to its sentence.
L5. The whole chain on testdata/sample-run.wav at real speed, with no phone. Write logs/live/session-report.txt: for every sentence heard, the sentence, what the model understood ("means"), the kind (prepared, new, quiet, last_resort), the four lines, the best one, and the seconds from the end of speech. Plain text, no tables. Passed when no sentence that got a finished call is left without a result, and last_resort appears in at most 2.
L6. Newest first: feed the same file at triple speed. The log shows that cancelled calls produced nothing, that no two calls in a row were cancelled, and that only one call ran at a time.
L7. Privacy: run L5 with DEBUG_TRANSCRIPTS=off, end the session, then search the whole repository folder and logs for a sentence known to be in the file. It must not be found.
L8. Bag run: loop the file for 30 minutes on battery with the lid closed and the laptop in the bag. Record battery percent lost, highest temperatures, and the seconds per choice, and from these the plain answer to one question: how long a meeting does one charge last? If it is under 60 minutes, or a choice takes more than about 4 seconds, tell Nir at once; the remedies are in Part 6, 6.4.

The architect does not need to see the session report. If Nir finds the answers wrong when he reads it, that is a reason for a hand-off.

Milestone A3 is reached when L1 to L7 pass. L8 is run immediately after, before any work on the phone: it is now the largest unknown of the project.

END OF PART 3
