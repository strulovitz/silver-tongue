# Silver Tongue | Current state

## RESTART POINT (1 January 2027, after the architect's work): READ THIS FIRST

Claude Opus 5.6 corrected the Bible to Nir's decisions: no vectors; a capable local model on the closed laptop in the bag chooses the prepared answer by meaning and writes new ones only when nothing fits; the phone is a screen; the earphone is required and says the best answer by itself; our own APK first, Google Play optional and later.

STEP 1 to STEP 6 of memory/handoffs/2027-01-01-builder-steps.md are DONE. STEP 5 results (mains): L4 PASSED (16 of 20 prepared, median 1.61 s), L5 PASSED (38 sentences, 0 missing, 0 last_resort, about 1.8-3.2 s after speech), L6 PASSED (13 cancelled, none produced a result, never two in a row, max 1 call at a time), L7 PASSED (0 new files). Offline tests: 25 pass.
STEP 6, L8 bag run on battery (30.4 minutes, lid closed, in the bag): battery 100% -> 23%, 77 points lost, 2.53 points per minute: about 40 minutes on one full charge, about 32 minutes to the 20% warning. GPU highest 50 C, CPU highest 90 C. From end of speech to result: median 5.05 s, longest 13.04 s (model call median 3.79 s, longest 5.92 s). 185 sentences: prepared 122, new 9, quiet 25, cancelled 23; 170 calls. Both Bible warnings triggered (under 60 minutes; over 4 seconds). Part 6.4 remedies: (a) performance power profile; (b) shorter moment list (the sample has 51, already under 60, so no effect here); (c) join one-word acknowledgements; (d) cloud live for users only, never Nir; (e) a power bank to keep the laptop in mains mode inside the bag.

Nir decided after L8 (1 Jan 2027, evening): the battery topic is CLOSED. Do not run more bag/battery tests and do not raise it again. Users may choose a smaller model or bring their own power bank.

DETAILED HAND-OFF FOR THE NEXT SESSION: memory/handoffs/2027-01-01-builder-handoff-after-step6.md
NEXT ACTION: STEP 7 in that hand-off (old texts: story/book/brief.md, story/handoff.py, notes in new_testament chapters; hand-off tests; light, no model). Then STEP 8: the Wire and the Phone (Parts 4 and 5).

## App engineering status

- A2 (Engine) complete: events/sample-meeting/cheatsheet.json has 51 moments.
- A3 (Live) in work: microphone, listener and speech-to-text passed (L1 to L3). The new choice test L4 passed with silver-live (Qwen3.8 27B): 16 of 20 prepared, small talk quiet, median 1.6 seconds on mains. chooser.py and session.py are still to be written; L5 to L8 are to be run.
- Not measured: battery time and speed in the bag with the live model (L8).
- A4 (Wire and phone), A5 (Desk) not started.
- Test recordings are local only (testdata/*.wav): not in git.
- Google did not accept Nir's license and identity card (told by Nir, 1 January 2027).

## 22 December 2026 — Suno 6.1 Moodle page (Open Bench) COMPLETE: all 12 songs embedded

Page: "As Long as She Likes — Suno 6.1" in the free Open Bench course, built from
`story/music/suno/moodle-page.html` by `story/music/suno/publish.php`
(live: https://www.strulovitz.org/mod/page/view.php?id=64, `--verify` passes).
Lyrics appear once at the top; each song has one embedded YouTube video and its
verbatim style script with a Copy button.

All 12 songs embedded and pushed: 01 Hip-Hop/Melodic Trap, 02 Alt-pop, 03 Alt-RnB, 04 Country/Classic Rock, 05 Hyperpop (YouTube Short), 06 Bedroom Pop/Lo-fi, 07 Shoegaze/Zoomergaze, 08 Y2K Alt-Rock/Indie Sleaze, 09 Afrobeats/Amapiano/Afro-house, 10 K-Pop (YouTube Short), 11 J-Pop, 12 Latin. No placeholders remain. Covers and videos for all 12 are in story/music/suno/covers/ and story/music/suno/youtube/.

Repeatable steps for each new song:
1. Give Nir the cover prompt link (normal GitHub view): `story/music/suno/covers/<NN>-<name>.txt`.
   He generates the image with GPT Image on OpenRouter and saves it in `~/Pictures`.
2. Move (not copy) his PNG from `~/Pictures` to `story/music/suno/covers/<NN>-<name>.png`
   so Pictures does not fill up.
3. Make the video from the cover + `story/music/suno/<NN>-<name>/as-long-as-she-likes.mp3`:
   `ffmpeg -loop 1 -framerate 2 -i cover.png -i song.mp3 -vf "scale=1080:1080:force_original_aspect_ratio=decrease,pad=1080:1080:(ow-iw)/2:(oh-ih)/2:color=black" -c:v libx264 -profile:v high -pix_fmt yuv420p -r 2 -c:a copy -shortest -movflags +faststart youtube/<NN>-<name>.mp4`
4. Commit and push (by exact path) the cover and the video. Give Nir the GitHub link for the mp4.
5. After Nir uploads to YouTube and sends the link, add a new block to `moodle-page.html`
   (h2 `<NN> &middot; <Style>`, iframe embed, Copy button, pre id `style-<NN>` with the exact text
   of `styles/<NN>-<name>.txt`), then run `php publish.php`, `php publish.php --verify`,
   commit and push `moodle-page.html`.

**TODAY'S PRODUCTION (17 Dec 2026): [Episode 003 & 3 Front-Page Buttons DeepSeek Handoff](../DAILY-STUDIO-EP003.md)** (and [Episode 002 studio handoff](../DAILY-STUDIO.md)).
- All 3 front-page 3D button prompts (`story/front-page-buttons/`), exact 3-across HTML table (`story/front-page-three-buttons-plan.md`), all 12 Episode 003 prompts (`story/episodes/003/prompts/panel-00.txt`..`panel-11.txt`), script (`story/episodes/003/README.md`), HTML builder (`story/episodes/003/page.py`), and Moodle publisher (`story/episodes/003/publish.php`) are complete and verified on GitHub. Follow `DAILY-STUDIO-EP003.md` one picture at a time with Nir.

## 17 December 2026, 02:00 — Suno music experiments complete; continue tomorrow

Nir tested the same lyrics, "As Long as She Likes", in Suno with 12 gender-neutral Gen Z styles in the research order. All 12 downloads were moved out of `~/Downloads` into `story/music/suno/` with per-take notes and grades. Summary and ranking: [story/music/suno/README.md](../story/music/suno/README.md). Grades: country/classic rock 9.5, Y2K alt-rock/indie sleaze 9.5, alt-pop 9, K-pop 9, alt-R&B 8.5, shoegaze/zoomergaze 8.5, J-pop 8.5, Latin 8.5, hip-hop/trap 8, hyperpop 8, Afrobeats/Amapiano 8, bedroom pop/lo-fi 7.

Local ACE-Step Take A (the written acoustic style) was saved as `~/ace-step/outputs/002-lilies-A-01.mp3` (3:30, MP3) and Nir disliked it. The first local neutral style prompt was prepared at `story/episodes/002/rehearse/songs/as-long-as-she-likes/styles/01-hip-hop-melodic-trap.txt` but not generated. Next session: try only the liked styles in local tools, starting with the top style country/classic rock revival in ACE-Step; later Ruach, and MiniMax Music on the Windows 11 laptop with opencode DeepSeek. Keep the same lyrics and 210-second settings unless Nir changes them. Ask Nir which style to run first.

Episode 002: use the [current comic](../story/episodes/002/rehearse/README.md) and [three-song plan](../story/episodes/002/rehearse/production.md#sound). Keep all three songs. “As Long as She Likes” is in `rehearse/production.md`; “The First Domino” and “I Thought of You” are in `rehearse/music.md`. Nir is certain Big AI will kill all mankind unless stopped. The old payroll story is background, never a current demand. Address the public: use the projects, share them with people who need them, help each other run AI locally, and join the Hive.

16 December 2026, Nir's standing rule: Nir and his girlfriend love each other. Make their mutual affection unmistakable in every portrayal. Read the mutual love amendment in bible/AMENDMENTS.md. The first distant gallery take is not an approved couple reference.

Standing quality rule: preserve the personal dreams, inventions, stakes and the turn to the reader in picture 12. Use the exact source words, including the stay/day ending. See new_testament/03-sound.md.

## App engineering only, separate from today's production

2026-12-15: Astra completed the 16-part New Testament companion (d84b933), 19 offline checks, and the book readings. See memory/ASTRA-READING-2026-12-15.md. Nir switches manually: Astra for design and writing, DeepSeek for routine building, Kimi for bounded integration. Back up project work to GitHub at each checkpoint. See DECISIONS.md.

Google Play: account already paid for. Submission under review on December 14; another verification request arrived December 15. Outcome unknown. Nir declines further ID submissions. Proceed via GitHub/APK first.

A1 is complete: battery, lid, Rode microphone, phone-hotspot networking, full JDK, Android command-line tools and authorized Samsung adb detection all passed. The 20-minute bag test averaged about 49 tokens/second on battery versus 85 on mains, used 65 battery percentage points, and reached 55 C maximum.

A2 is complete: T1 to T5 passed. The Engine and sample Cheat Sheet are in engine/ and events/sample-meeting/. The latest full offline test suite has 17 tests, all passing.

Fable's Engine tuning answer was saved verbatim in memory/handoffs/2026-12-14-engine-tuning-answer.md and applied. avatar.txt and the character ghost block match it exactly. Sentence cuts, named-question and silence overrides, and report additions are implemented. The tuned full run completed all eight runs in 24 minutes 53 seconds with 533 calls, 1,100,869 prompt tokens and 121,323 completion tokens. Every person speaks, every turn has at most two sentences, and no banned Avatar opener appears. The Cheat Sheet is valid with 51 moments.

REMAINING FAILURE: the cut-rate test fails in 4 of 8 runs: r1_v2 Priya 1/2, r1_v3 Alex 3/13, r1_v4 Alex 3/12, and r2_v3 Alex 3/12. The models sometimes ignored the two-sentence instruction, so code cut the extra sentences. This is one quality-check failure, not half of the project failing. No further prompt change was made. events/sample-meeting/TUNING-REPORT.txt has every count and test result. events/sample-meeting/REPORT.txt has all round-two transcripts and lessons.

Before app engineering, read the Bible, amendments and engineering records. Never start A3 or paid simulations as part of media production.
