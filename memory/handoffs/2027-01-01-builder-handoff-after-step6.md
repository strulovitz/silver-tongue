# HAND-OFF TO THE BUILDER (DeepSeek) - 1 January 2027 evening - after STEP 6

Read this first next session, together with memory/STATE.md. Then read the whole Bible and AMENDMENTS.md (Bible rule 0.2 c), and the last amendment in bible/AMENDMENTS.md (1 January 2027, Claude Opus 5.6). The architect is Claude Opus 5.6. The builder is DeepSeek in OpenCode.

## WHERE WE ARE

The architect Claude Opus 5.6 corrected the Bible on 1 January 2027 (commit 290fc96). The rules now:
- No vectors, no sentence embeddings, no MiniLM.
- A capable local model on the closed laptop in the bag chooses the prepared answer by meaning, and writes four new lines only when nothing prepared fits. Quiet when no answer is needed.
- The phone stays, as a screen only (no AI, no matching, no choosing). The laptop is never on the table.
- The earphone is required and says the best option by itself; one press stops it or says the next option.
- Our own APK first; Google Play is optional and later; the public helps ask Google. The twelve apostles stay.

Steps 1 to 6 of memory/handoffs/2027-01-01-builder-steps.md are DONE by the builder (commits 700ed01, 385a85c, 58f8d87, c34b9df, 2ce86ff, 48f4cba). The old architect hand-off 2027-01-01-opus-new-vision.md is finished and superseded (it said no phone at all; Nir kept the phone as a screen).

## WHAT NIR DECIDED AFTER L8 (battery)

Nir decided: the battery topic is CLOSED. Do not run more bag/battery tests. Do not raise the battery topic again. If users want faster answers they can choose a smaller model; if they want more time they can bring their own power bank inside the bag. This is recorded in memory/DECISIONS.md on 1 January 2027.

## WHAT WAS DONE (commits and files)

STEP 1 (700ed01): config/settings.env (local, git-ignored) Live lines replaced by Part 3, 3.10:
MODEL_LIVE=silver-live, LIVE_BASE_URL=http://localhost:11434/v1, LIVE_API_KEY=ollama, LIVE_THINKING_STYLE=ollama, THINKING_LIVE=off, CHOOSE_MAX_TOKENS=80, WRITE_MAX_TOKENS=220, LIVE_TIMEOUT_SECONDS=12. GAP_COUNT=30, LIVE_MAX_MOMENTS=100. Removed LIVE_MAX_TOKENS and NEAREST_MOMENTS. The OpenRouter key there was not printed or changed.
Deleted live/matcher.py, live/background.txt, prompts/live_turn.txt, local/models/minilm/. Uninstalled sentence-transformers; kept tokenizers and faster-whisper.
Ollama model silver-live (from qwen3.8:27b), num_ctx 16384, temperature 0.2, made from local/modelfiles/silver-live.Modelfile. If missing:
    ollama create silver-live -f local/modelfiles/silver-live.Modelfile

STEP 2 (385a85c): new live/chooser.py replacing live/writer.py (deleted).
- Chooser(cheatsheet, settings): builds the system message once (all moments: id | cue | situation | best line).
- warm_up() sends "Hello." (up to 120 s cold); choose(newest, recent, so_far, offered, cancel_event) -> kind prepared / quiet / write / failed; write(...) -> kind new / last_resort / failed; summarize(...) same system message + live_sofar.txt; last_resort() public.
- Streams with requests (stream=True, stream_options include_usage), so closing the response stops the model. Checks cancel_event. Uses only LIVE_ settings (never the OpenRouter key). Temperature 0.2. JSON form.
- clean_written(): accept up to 18 words; drop only the bad line; if best is gone, best = first remaining tone.
- avoid_repeat(): repeated moment in the last 4 offered -> next tone not yet whispered.

STEP 3 (58f8d87): new live/session.py; live/chooser.py gained last_resort().
- Handler methods: heard(n, text), pending(n), quiet(n), lines(n, kind, lines, best).
- One worker thread, one call at a time, newest sentence first. A new sentence cancels a running call, but never twice in a row: after one cancelled call the next one is protected and finishes and its answer is sent. Overtaken sentences get no message.
- "none": pending(n) then write. quiet -> quiet(n). prepared copies the moment's lines from the Cheat Sheet. Failed call / no usable lines -> last_resort.
- offered = last 4 prepared/new answers, as "m0000: line" or "new: line".
- Story so far every SUMMARY_EVERY sentences, older than the context window; runs only when no sentence is pending; cancelled when a sentence arrives and retried at the next quiet moment.
- stop() erases transcript, summary, offered list, listener buffer. Words go into records and logs only with DEBUG_TRANSCRIPTS=on (test audio only).
- Session.start() loads STT and warms the live model; stop() joins the worker. run(source) for files.
- Observability for L6: session.processed (n, cancelled, kind, at), session.active_calls, session.max_active_calls.
- New live/test_session.py: 10 offline tests with a fake model and a local fake HTTP server (no GPU). All pass.

STEP 4 (c34b9df): engine/pack.py select_moments(): at most LIVE_MAX_MOMENTS (100): all gaps, then last round, then earlier rounds newest to oldest; prints left out count; ids renumbered. 2 new tests in engine/test_engine.py.

STEP 5 (2ce86ff): live/test_live.py L4-L7 rewritten for the new flow (L4 runs live.choose_check; L5 new session-report format; L6 cancellation log; L7 probe not printed). Reports in logs/live/ (git-ignored). Results on mains, local model:
- L4 PASSED: prepared 16 of 20 (same moment 9), small talk quiet 4/4, surprises 3/3, invalid 0, median 1.61 s, longest 2.62 s.
- L5 PASSED: sample-run.wav real speed: 38 sentences, cancelled 1, last_resort 0, missing 0, 43 calls (256,323 prompt tokens, 1,624 completion); about 1.8 to 3.2 s from end of speech to result.
- L6 PASSED triple speed: 13 cancelled, 0 produced a result, 0 two in a row, max 1 call at a time, 0 stale; 33 calls.
- L7 PASSED: DEBUG_TRANSCRIPTS=off, 0 new files contain the 40-word probe from testdata/extra-run.json.
- Offline suites: python3 -m unittest engine.test_engine engine.test_conversation live.test_session -> 25 tests, all pass.

STEP 6 (48f4cba): live/test_live.py gained test_l8 (CLI l8, --minutes; default 30) and _LoopSource. Real run on battery, lid closed, in bag, 30.4 minutes:
- battery 100% -> 23% (77 points, 2.53 per minute): about 40 minutes per full charge, about 32 minutes to the 20% warning.
- highest GPU 50 C, highest CPU 90 C.
- from end of speech to result: median 5.05 s, longest 13.04 s (model call median 3.79, longest 5.92).
- 185 sentences: prepared 122, new 9, quiet 25, cancelled 23; 170 calls. Report: logs/live/bag-report.txt (git-ignored).
- Warning limits triggered, and then closed by Nir (see above). Do NOT run L8 again unless Nir asks.

## FILES TO KNOW

live/: audio.py, chooser.py, choose_check.py, devices.py, health.py, listener.py, make_sample_run.py, phantoms.txt, session.py, stt.py, test_live.py, test_session.py. NO server.py yet.
prompts/: live_system.txt, live_choose.txt, live_write.txt, live_sofar.txt (all copied word for word in Bible Part 3.7). gaps.txt now asks for 30 gaps and common meeting moves.
prompts/: live_turn.txt is deleted (old).
config/settings.example.env is in git and matches Part 3.10; config/settings.env is local and has the real OpenRouter key (never print it).
testdata/sample-run.wav, ami-10min-*.wav, extra-run.json are local (WAVs not in git). events/sample-meeting/cheatsheet.json has 51 moments and our_guy_name.

## NEXT ACTION: STEP 7 (light, text only, about 5 minutes)

From memory/handoffs/2027-01-01-builder-steps.md STEP 7, and point 11 of the last amendment in bible/AMENDMENTS.md:
1. story/book/brief.md: it starts "You are Claude Fable, the architect and writer of this project." Change the architect's name to Claude Opus 5.6. Change the app sentence to: "His free, open-source app Silver Tongue rehearses a user's important conversation in advance (AI plays everyone in the room) and then, from a closed laptop in his bag, a local AI chooses the best prepared answer; his phone shows four options and his earphone whispers the best one, live." (Keep the rest.)
2. story/handoff.py: docstring/mentions of Claude Fable -> Claude Opus 5.6; "ask Fable" -> "ask Opus" wherever it appears. Check story/book/brief.md, templates and prompts for old Fable wording.
3. new_testament/ chapters 08, 09, 10, 11, 12 and 15 still describe vectors, "instant" lines and a phone that works alone. Put one line at the top of each (after the # title): "Older than 1 January 2027; where it disagrees with the Bible, the Bible wins." Do NOT rewrite them.
4. Run the hand-off tests: python3 -m unittest story.test_handoff (check the file for the exact command).
5. Update memory/STATE.md and memory/LOG.md; commit and push by exact paths. Report to Nir in one short screen; ask one question.
Nothing in STEP 7 needs a model, GPU, battery or money.

## AFTER THAT: STEP 8 - THE WIRE AND THE PHONE (Parts 4 and 5, milestone A4)

Not started: there is no wire/ folder, android/ has only .gitkeep, and live/ has no server.py. Read Bible Part 4 and Part 5 (corrected versions) before starting.
Suggested order (one step at a time, report to Nir):
A. Part 4, the Wire: live/server.py WebSocket on port 8771, UDP announcement to 8772, pairing (six-digit code on the Desk, token in config/paired.json, git-ignored), wire version 1. Messages exactly as Part 4.6 and 4.7: hello, pair, get_event, start_session, pause, resume, end_session, ping, sound frames (16 kHz mono s16le 3,200 bytes); welcome, event, heard, pending, quiet, lines (kind prepared/new/last_resort), status, session_ended, error, pong. Connect Session handler methods heard/pending/quiet/lines to the WebSocket; status from live/health.read_health. Frames of 4.8 order/loss rules. Never log tokens, codes or words.
B. wire/fake_phone.py and wire/fake_laptop.py; testdata/wire-script.jsonl (made from L5 messages, local testdata); tests W1 to W7.
C. Part 5, the Android app: Kotlin, Compose, one activity, package org.strulovitz.silvertongue, minSdk 29; OkHttp, coroutines, androidx.media, org.json only; APK debug via ./gradlew assembleDebug; adb to the Samsung S22 Ultra. Screens from 5.5; auto voice in earphone by itself (prepared/new only, never loudspeaker, required earphone), one press stops or says the next option, headset media session, phone mic option, settings, reading screen, demo mode (Part 7.2 says demo is needed before release). Tests P1 to P10 in android/test_phone.py against wire/fake_laptop.py; Nir's short list in 5.11 when a real phone is needed. Phone contains no AI.

## LATER (not now)

- Desk (Part 2, milestone A5), release/installers (Parts 6-7), the series/hand-off texts (Parts 8-11) as Nir asks.
- No paid simulations without Nir's explicit yes. No bag/battery tests.
- Git rule: pull at start, commit and push by exact paths at the end, look before saying pushed.
- Communication: one short screen per reply, one question at a time, plain words, emojis only in chat, never in files. Never print the API key. Never use pkill -f or pgrep -f with a pattern in your own command.

## STATE OF GIT

Origin main includes commits up to STEP 6 (48f4cba) plus this hand-off commit. Working tree clean after it. No background process is running.
