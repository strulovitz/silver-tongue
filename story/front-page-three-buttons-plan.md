# WWW.STRULOVITZ.ORG FRONT PAGE - THREE COMIC EPISODE BUTTONS PLAN

Saved on December 17, 2026 at Nir's instruction.

## 1. Prompts Ready to Paste Into GPT Image 2.6 Sunburst (4 Graphics Total: 1 Header + 3 Buttons)

0. **Top Graphic Header (`FIGHT FIRE WITH FIRE / FIGHT AI WITH AI` in 2 huge lines with Firefighter Q4):**
   `story/front-page-buttons/header-firefighter-q4.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/header-firefighter-q4.txt
1. **`AI that saves your ass`** (Cool-Blue 3D Button — Q4 whispering into earpiece):
   `story/front-page-buttons/button-01-saves-your-ass.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-01-saves-your-ass.txt
2. **`AI that saves your income`** (Honey-Gold 3D Button — Worker-Bee PC robot + gold coins while you sleep):
   `story/front-page-buttons/button-02-saves-your-income.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-02-saves-your-income.txt
3. **`AI that saves your life`** (Emerald-and-Gold 3D Button — Golden AI hands shielding Earth):
   `story/front-page-buttons/button-03-saves-your-life.txt`
   https://github.com/strulovitz/silver-tongue/blob/main/story/front-page-buttons/button-03-saves-your-life.txt

## 2. File Storage Locations Once Nir Chooses Each PNG

- Save Nir's chosen originals in `~/silver-tongue/story/front-page-buttons/`:
  - `header-firefighter-q4-01.png`
  - `btn-01-ass-01.png`
  - `btn-02-income-01.png`
  - `btn-03-life-01.png`
- *(Note on `header-firefighter-q4.png` vertical whitespace: if the raw 1536x1024 output has large empty white `#FFFFFF` bands at top and bottom, keep the raw original untouched as `header-firefighter-q4-01.png` and lossless-crop only excess pure-white top/bottom margin + 16px breathing room for the served `header-firefighter-q4.png` so the header + 3 buttons fit together above the fold on both phone and PC!)*
- Place public files in `~/strulovitz-website/attract-mode/public/images/silver-tongue/`:
  - `header-firefighter-q4.png` -> `https://www.strulovitz.org/am/images/silver-tongue/header-firefighter-q4.png`
  - `btn-01-ass.png` -> `https://www.strulovitz.org/am/images/silver-tongue/btn-01-ass.png`
  - `btn-02-income.png` -> `https://www.strulovitz.org/am/images/silver-tongue/btn-02-income.png`
  - `btn-03-life.png` -> `https://www.strulovitz.org/am/images/silver-tongue/btn-03-life.png`

## 3. Exact Unbreakable 3-Across HTML Block for `attract-mode/pages/front-template.html`

**Nir's decision (Dec 17, 2026):** On the home page (`front-template.html`), **REPLACE** the old Silver Tongue hero banner + its three lines (`SILVER_TONGUE_HERO` and the `Impress your boss...` lines) with ONLY this Firefighter-Q4 graphic header + 3-button block right at the very top above `<!-- SCENE 01 - THE HERO - P01 -->`! (`hero.png` stays untouched at the top of Episode 001's comic page `id=61`, and keeping the `<!-- SILVER TONGUE - THE NEW PROJECT -->` comment + `SILVER_TONGUE_URL` inside Button 2 makes `verify-after-handover.php` pass 100% automatically!)

```html
<!-- SILVER TONGUE - THE NEW PROJECT - FIREFIGHTER Q4 HEADER + THREE COMIC EPISODE BUTTONS ON TOP; EXISTING HOME PAGE STAYS BELOW -->
<div dir="ltr" lang="en" class="my-4" style="text-align:center">
<div class="mx-auto mb-2" style="max-width:44rem">
<img src="https://www.strulovitz.org/am/images/silver-tongue/header-firefighter-q4.png" alt="Fight fire with fire - fight AI with AI" class="img-fluid" style="width:100%;height:auto;display:block;margin:0 auto">
</div>
<table role="presentation" style="width:100%;max-width:48rem;margin:0 auto;table-layout:fixed;border-collapse:collapse;border:0">
<tr>
<td style="width:33.333%;padding:4px 6px;vertical-align:top;text-align:center;border:0">
<a href="https://www.strulovitz.org/mod/page/view.php?id=62" style="text-decoration:none;color:inherit;display:block">
<img src="https://www.strulovitz.org/am/images/silver-tongue/btn-01-ass.png" alt="AI that saves your ass" style="width:100%;max-width:220px;height:auto;display:block;margin:0 auto">
<div class="fw-bold mt-2" style="font-size:clamp(0.82rem,2.6vw,1.15rem);line-height:1.25">AI that saves your ass</div>
</a>
</td>
<td style="width:33.333%;padding:4px 6px;vertical-align:top;text-align:center;border:0">
<a href="SILVER_TONGUE_URL" style="text-decoration:none;color:inherit;display:block">
<img src="https://www.strulovitz.org/am/images/silver-tongue/btn-02-income.png" alt="AI that saves your income" style="width:100%;max-width:220px;height:auto;display:block;margin:0 auto">
<div class="fw-bold mt-2" style="font-size:clamp(0.82rem,2.6vw,1.15rem);line-height:1.25">AI that saves your income</div>
</a>
</td>
<td style="width:33.333%;padding:4px 6px;vertical-align:top;text-align:center;border:0">
<a href="https://www.strulovitz.org/mod/page/view.php?id=EP003_ID" style="text-decoration:none;color:inherit;display:block">
<img src="https://www.strulovitz.org/am/images/silver-tongue/btn-03-life.png" alt="AI that saves your life" style="width:100%;max-width:220px;height:auto;display:block;margin:0 auto">
<div class="fw-bold mt-2" style="font-size:clamp(0.82rem,2.6vw,1.15rem);line-height:1.25">AI that saves your life</div>
</a>
</td>
</tr>
</table>
</div>
```

*(Replace `EP003_ID` with the actual Moodle `cm->id` printed by `php ~/silver-tongue/story/episodes/003/publish.php` once Episode 003's Moodle page is created! Confirm with Nir whether Button 1 = id 62 and Button 2 = SILVER_TONGUE_URL id 61 before publishing.)*

## 4. Rebuild & Verify Commands on Serving Laptop (`deb-server`)

1. Check `curl -s https://www.strulovitz.org/hosted-by` prints `deb-server`.
2. Run `php /home/nir/strulovitz-website/attract-mode/line/moodle/build-three-styles.php`.
3. Run `php /home/nir/strulovitz-website/attract-mode/line/moodle/verify-after-handover.php` (must print `All hand-over checks passed on this PC.`).
4. Verify guest HTTP 200 and byte-identical SHA-256 on all 3 button PNG URLs, then commit & push ONLY the changed files by exact path to `strulovitz-website` and `silver-tongue`.
