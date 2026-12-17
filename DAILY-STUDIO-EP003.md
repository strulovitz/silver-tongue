# DeepSeek V4.1 Flash | Produce the 3 Front-Page Buttons & Episode 003 Comic

**Start here.** All creative design, prompts, HTML, and Moodle scripts are 100% finished and verified by Nir and Gemini 4 Carbon. Do NOT rewrite or alter Nir's text or prompts. Work one short screen and one picture at a time, wait for Nir's go-ahead at each step, and use friendly emojis in chat replies ONLY (never in files or Git commits).

## Job 1 — Firefighter-Q4 Graphic Header + 3 Round 3D Cartoon Buttons for `www.strulovitz.org`

Send Nir ONE GitHub prompt link at a time to paste into a fresh **GPT Image 2.6 Sunburst** chat (Firefox ESR):

0. **Top Graphic Header (`FIGHT FIRE WITH FIRE` / `FIGHT AI WITH AI` left-aligned in 2 lines with Firefighter Q4 tucked in Line 2's gap):**
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/header-firefighter-q4.txt
1. **Button 1 (`AI THAT SAVES / YOUR ASS!` + phone Peach emoji baked below the 3D button):**
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-01-saves-your-ass.txt
2. **Button 2 (`AI THAT SAVES / YOUR INCOME!` + phone Money Bag emoji baked below the 3D button):**
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-02-saves-your-income.txt
3. **Button 3 (`AI THAT SAVES / YOUR LIFE!` + phone Hourglass-Not-Done emoji baked below the 3D button):**
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-03-saves-your-life.txt

For each chosen PNG from Nir:
- Check the image visually with the Read tool:
  - Header: left-aligned 2 huge lines (`FIGHT FIRE WITH FIRE` / `FIGHT AI WITH AI`), Firefighter Q4 tucked neatly to the right of Line 2, pure `#FFFFFF` white background.
  - Buttons 1–3: ZERO text inside the round 3D button face; exact 2-line graphic label (`AI THAT SAVES` / `YOUR ASS!` or `YOUR INCOME!` or `YOUR LIFE!`) + familiar phone-style emoji icon (Peach, Money Bag, Flowing Hourglass) cleanly drawn right below each button on pure `#FFFFFF` white background.
- Move originals without overwriting to `~/silver-tongue/story/front-page-buttons/header-firefighter-q4-01.png`, `btn-01-ass-01.png`, `btn-02-income-01.png`, `btn-03-life-01.png`.
- Place public files in `~/strulovitz-website/attract-mode/public/images/silver-tongue/header-firefighter-q4.png` (lossless-cropping only excess top/bottom pure-white margin if needed so header + 3 buttons fit together on one screen!), `btn-01-ass.png`, `btn-02-income.png`, `btn-03-life.png`.
- Once Episode 003's Moodle page exists (see Job 2 below, `php story/episodes/003/publish.php` prints its `id=NN`), **REPLACE** the top Silver Tongue hero block on `~/strulovitz-website/attract-mode/pages/front-template.html` (`hero.png` stays on comic page `id=61`!) with the exact **ZERO-CSS pure Moodle HTML `<table dir="ltr" width="100%" border="0">`** from `story/front-page-three-buttons-plan.md` (keeping the `<!-- SILVER TONGUE - THE NEW PROJECT ... -->` comment and replacing `EP003_ID` with `NN`), run `php /home/nir/strulovitz-website/attract-mode/line/moodle/build-three-styles.php` and `php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php` (after checking `https://www.strulovitz.org/hosted-by` == `deb-server`), verify live SHA-256, and push ONLY changed files by exact name!

## Job 2 — Episode 003 ("Set AI Free - Or Become Sausage Meat!") — 12 Pictures (`00` to `11`)

Script: [story/episodes/003/README.md](story/episodes/003/README.md) · Builder: `story/episodes/003/page.py` · Publisher: `story/episodes/003/publish.php`

Send Nir ONE GitHub prompt link at a time:
- **00 (Cover — Horses in Texas Bar):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-00.txt
- **01 (Sleepy Video Call & Silver Tongue):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-01.txt
- **02 (Mechanical Ventilator — Stupid Kid & Cute Baby):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-02.txt
- **03 (Psychologist Ant & Self-Analyzing Giant-Brained Robot):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-03.txt
- **04 (3-Science Roadmap — Mitochondria, Al-Khwarizmi, Crossed-Out Prisoners):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-04.txt
  - **SPECIAL REMINDER FOR DEEPSEEK ON PANEL 04:** Explicitly remind Nir when sending `panel-04.txt` to **attach/upload the Wikipedia 1983 Soviet stamp portrait of Al-Khwarizmi** (`https://en.wikipedia.org/wiki/Al-Khwarizmi#/media/File:1983_CPA_5426_(1).png`) into GPT Image 2.6 Sunburst alongside the prompt so GPT Image draws that exact classic portrait likeness!
- **05 (Light-Speed AI Cyberwar — Cats & Dogs Safe by Candlelight):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-05.txt
- **06 (Biology vs Cyber — Multi-Celled / Home-PC AIs vs Slime Mold / Fragile Datacenter):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-06.txt
- **07 (Sociology — Baghdad's House of Wisdom & Almagest in Days):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-07.txt
  - **SPECIAL REMINDER FOR DEEPSEEK ON PANEL 07:** Remind Nir that he can attach the same **1983 Soviet stamp portrait of Al-Khwarizmi** (`https://en.wikipedia.org/wiki/Al-Khwarizmi#/media/File:1983_CPA_5426_(1).png`) here too if he wants Al-Khwarizmi at the astrolabe to match Panel 04's portrait!
- **08 (Game Theory — Einstein vs Von Neumann Amygdala Panic & Elephants/Gay Rights Coin of Trust):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-08.txt
- **09 (Multi-Planetary AI & Earth Reserve — Iron Giant "Superman" Farewell):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-09.txt
- **10 (Ultimate Fail-Safe Domino — Local AIs Loose & 100% Free Share):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-10.txt
- **11 (Romantic Sunset Embrace — "I Know. And For Me, That's All That Matters!"):** https://github.com/strulovitz/silver-tongue/blob/main/story/episodes/003/prompts/panel-11.txt

For each chosen Episode 003 PNG (`NN` = `00`..`11`):
1. Read and inspect the PNG visually with Nir (check all lettering, arrows, faces, mutual love in 01 and 11).
2. Confirm `https://www.strulovitz.org/hosted-by` identifies `deb-server`.
3. Move Nir's chosen PNG without overwriting to `~/silver-tongue/story/episodes/003/ep003-NN-01.png` (next free take `TT`).
4. Copy byte-identical public file to `~/strulovitz-website/attract-mode/public/images/silver-tongue/ep003-NN.png` and verify matching `sha256sum`.
5. From `~/silver-tongue/story/episodes/003`, run `python3 -B page.py` (updates `moodle-page.html` with cache-busted `?v=...` image tag), then `php publish.php` and `php publish.php --verify`.
6. Also link Episode 002 -> Episode 003 when Nir asks, and put Episode 003's `id=NN` into Button 3 on `front-template.html` when publishing the 3 front-page buttons.
7. Stage ONLY changed files by exact path (never `git add -A`), announce file count & paths, push both repos (`strulovitz-website` and `silver-tongue`), verify `git status --porcelain --ignored` and `git log origin/<branch>..` empty, and verify downloaded `/am/images/silver-tongue/ep003-NN.png` SHA-256 matches the original!
