# STEPS FOR THE BUILDER (DeepSeek), from the architect Claude Opus 5.6, 1 January 2027

Read bible/PART-00.md, PART-03.md, and the last amendment in bible/AMENDMENTS.md. For the phone later: PART-04.md and PART-05.md. Do one step, report to Nir in one short screen, go on when he says so. No step here costs money: the live model is local. The prompts are tested; do not change them.

Already done by the architect: the Bible; prompts/live_system.txt, live_choose.txt, live_write.txt, gaps.txt; local/modelfiles/silver-live.Modelfile and the Ollama model "silver-live" on the laptop; live/choose_check.py (test L4, it PASSED); config/settings.example.env. The live code does not run until steps 1 to 3 are done, because session.py and writer.py still expect the old prompts.

STEP 1. Settings and cleaning.
- In config/settings.env replace the Live lines with those of Part 3, 3.10; set GAP_COUNT=30; add LIVE_MAX_MOMENTS=100; remove LIVE_MAX_TOKENS and NEAREST_MOMENTS. Never print the API key.
- Delete live/matcher.py, live/background.txt, prompts/live_turn.txt and the folder local/models/minilm/. Uninstall sentence-transformers and tokenizers only if nothing else needs them (faster-whisper needs tokenizers: keep it).

STEP 2. live/chooser.py, replacing live/writer.py (reuse its HTTP code, then delete it). Exactly Part 3, 3.6. live/choose_check.py shows how the three prompts are filled. Points easily missed:
- stream the answer, so that a cancelled call really stops when the connection is closed;
- the LIVE_ settings, never the OpenRouter key, go to the local server;
- written lines: accept up to 18 words, drop only the bad line;
- a repeated moment: next tone.

STEP 3. live/session.py. One call at a time; never cancel twice in a row; pending, quiet, prepared, new, last_resort. Handler methods: heard, pending, quiet, lines. The story so far waits for a silent moment.
Write offline tests with a fake model (no GPU): known id, "none", "quiet", broken JSON, timeout, a 20-word line, a repeated moment, fast sentences.

STEP 4. Engine. pack.py: LIVE_MAX_MOMENTS as in Part 1, 1.9. Do not run a paid simulation. When Nir next prepares an event, the new gaps.txt works by itself. Repeating only the gaps step for the sample meeting is one paid call; ask Nir first.

STEP 5. Tests. L4: python -m live.choose_check. Then L5, L6, L7, as now written in Part 3, 3.13. Correct live/test_live.py to match. Expected: L4 about 16 of 20 prepared, median about 1.6 seconds on mains.

STEP 6. L8, the bag test on battery. The most important unknown. Nir only has to unplug the laptop, close it and put it in the bag. Tell him in plain words how many minutes one charge lasts and how many seconds a choice takes. Then tell him to plug it in again.

STEP 7. Old texts. In story/book/brief.md and story/handoff.py, change the architect's name and the sentence about the app as in point 11 of the last amendment; run the hand-off tests. In new_testament/, chapters 08, 09, 10, 11, 12 and 15 still describe vectors, "instant" lines and a phone that works alone: put one line at the top of each, "Older than 1 January 2027; where it disagrees with the Bible, the Bible wins." Do not rewrite them.

STEP 8. Only then the Wire and the phone: Parts 4 and 5, milestone A4.

Nothing here needs Google. Do not ask Nir for identity documents.
