# WWW.STRULOVITZ.ORG FRONT PAGE - GRAPHIC HEADER + THREE 3D CARTOON BUTTONS PLAN

Saved on December 17, 2026 at Nir's instruction.

## 1. Prompts Ready to Paste Into GPT Image 2.6 Sunburst (4 Graphics Total: All Text & Phone-Style Emojis Baked Into the PNGs!)

0. **Top Graphic Header (`FIGHT FIRE WITH FIRE` / `FIGHT AI WITH AI` left-aligned in 2 huge lines, with Firefighter Q4 tucked in the gap on Line 2):**
   `story/front-page-buttons/header-firefighter-q4.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/header-firefighter-q4.txt
1. **Button 1 (`AI THAT SAVES / YOUR ASS!` + phone-style Peach emoji icon baked below the Cool-Blue 3D button):**
   `story/front-page-buttons/button-01-saves-your-ass.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-01-saves-your-ass.txt
2. **Button 2 (`AI THAT SAVES / YOUR INCOME!` + phone-style Money Bag emoji icon baked below the Honey-Gold 3D button):**
   `story/front-page-buttons/button-02-saves-your-income.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-02-saves-your-income.txt
3. **Button 3 (`AI THAT SAVES / YOUR LIFE!` + phone-style Hourglass-Not-Done emoji icon baked below the Emerald-and-Gold 3D button):**
   `story/front-page-buttons/button-03-saves-your-life.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-03-saves-your-life.txt

## 2. File Storage Locations Once Nir Chooses Each PNG

- Save Nir's chosen originals in `~/silver-tongue/story/front-page-buttons/`:
  - `header-firefighter-q4-01.png`
  - `btn-01-ass-01.png`
  - `btn-02-income-01.png`
  - `btn-03-life-01.png`
- *(Note on `header-firefighter-q4.png` vertical whitespace: keep the raw original untouched as `header-firefighter-q4-01.png`; if the 1536x1024 canvas has tall blank pure-white `#FFFFFF` bands above and below the 2-line banner, lossless-crop only the excess pure-white top/bottom margin leaving ~16px breathing room for the served `header-firefighter-q4.png` so the header + 3 buttons fit together on ONE screen on both phone and PC!)*
- Place public files in `~/strulovitz-website/attract-mode/public/images/silver-tongue/`:
  - `header-firefighter-q4.png` -> `https://www.strulovitz.org/am/images/silver-tongue/header-firefighter-q4.png`
  - `btn-01-ass.png` -> `https://www.strulovitz.org/am/images/silver-tongue/btn-01-ass.png`
  - `btn-02-income.png` -> `https://www.strulovitz.org/am/images/silver-tongue/btn-02-income.png`
  - `btn-03-life.png` -> `https://www.strulovitz.org/am/images/silver-tongue/btn-03-life.png`

## 3. Exact ZERO-CSS Pure Moodle HTML Block for `attract-mode/pages/front-template.html`

**Nir's rules (Dec 17, 2026):**
- **NO custom CSS (`style="..."`) at all** — we are inside Moodle! Use ONLY plain classic HTML attributes (`dir="ltr"`, `align="center"`, `width="100%"`, `border="0"`, `cellspacing="0"`, `cellpadding="4"`, `width="33%"`, `valign="top"`) + Moodle's native `class="img-fluid"` and `class="my-4"`.
- **REPLACE** the old Silver Tongue hero banner + its text lines at the top of `front-template.html` (`hero.png` stays untouched on Episode 001's comic page `id=61`!), keeping the `<!-- SILVER TONGUE - THE NEW PROJECT ... -->` comment and `SILVER_TONGUE_URL` in Button 2 so `verify-after-handover.php` passes 100% automatically!

```html
<!-- SILVER TONGUE - THE NEW PROJECT - FIREFIGHTER Q4 HEADER + THREE COMIC EPISODE BUTTONS ON TOP; EXISTING HOME PAGE STAYS BELOW -->
<div dir="ltr" lang="en" align="center" class="my-4">
<p><img src="https://www.strulovitz.org/am/images/silver-tongue/header-firefighter-q4.png" alt="Fight fire with fire - fight AI with AI" class="img-fluid"></p>
<table dir="ltr" role="presentation" width="100%" border="0" cellspacing="0" cellpadding="4">
<tr>
<td width="33%" align="center" valign="top"><a href="https://www.strulovitz.org/mod/page/view.php?id=62"><img src="https://www.strulovitz.org/am/images/silver-tongue/btn-01-ass.png" alt="AI that saves your ass" class="img-fluid"></a></td>
<td width="34%" align="center" valign="top"><a href="SILVER_TONGUE_URL"><img src="https://www.strulovitz.org/am/images/silver-tongue/btn-02-income.png" alt="AI that saves your income" class="img-fluid"></a></td>
<td width="33%" align="center" valign="top"><a href="https://www.strulovitz.org/mod/page/view.php?id=EP003_ID"><img src="https://www.strulovitz.org/am/images/silver-tongue/btn-03-life.png" alt="AI that saves your life" class="img-fluid"></a></td>
</tr>
</table>
</div>
```

*(Replace `EP003_ID` with the actual Moodle `cm->id` printed by `php ~/silver-tongue/story/episodes/003/publish.php` once Episode 003's Moodle page is created!)*

## 4. Rebuild & Verify Commands on Serving Laptop (`deb-server`)

1. Check `curl -s https://www.strulovitz.org/hosted-by` prints `deb-server`.
2. Run `php /home/nir/strulovitz-website/attract-mode/line/moodle/build-three-styles.php`.
3. Run `php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php` (must print `All hand-over checks passed on this PC.`).
4. Verify guest HTTP 200 and SHA-256 on all 4 PNG URLs (`header-firefighter-q4.png`, `btn-01-ass.png`, `btn-02-income.png`, `btn-03-life.png`), then commit & push ONLY the changed files by exact path to `strulovitz-website` and `silver-tongue`.
