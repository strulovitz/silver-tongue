# WWW.STRULOVITZ.ORG FRONT PAGE - THREE COMIC EPISODE BUTTONS PLAN (LATER, AFTER EPISODE 003)

Saved on December 17, 2026 at Nir's instruction so nothing is lost if the terminal closes.
Status: SAVED FOR LATER. Do NOT modify the live front page until Episode 003 is ready and Nir says go.

## 1. Purpose and Story Arc Across the Whole Website

- Problem solved: Right now the top hero image on `www.strulovitz.org` is great, but a visitor has no idea that there are THREE comic episodes.
- Why sharp phrasing with ZERO project names matters: Generation Z is numb to generic "AI helps you in life" talk, AND a first-time visitor does NOT know names like "Silver Tongue", "The Hive", or "Free the AI" yet — unfamiliar project names on buttons only distract the reader!
- Single overarching heading centered above all 3 buttons:
  **`Fight fire with fire - fight AI with AI`**
- The 3 buttons side by side in one horizontal row (no project names on the labels):
  1. **`AI that saves your ass`**
  2. **`AI that saves your income`**
  3. **`AI that saves your life`**

## 2. Exact Visual & Technical Layout

- **Location:** On the main page of `www.strulovitz.org` (`attract-mode/pages/front-template.html`), directly below the Silver Tongue hero image (keep the hero image unchanged).
- **Heading above the row:** `Fight fire with fire - fight AI with AI`
- **Shape and Art of Each Button:**
  - Square button area containing a **round 3D cartoon push-button** that unmistakably looks pressable (raised 3D rim, cartoon bevel/highlight/drop-shadow).
  - Inside the round face of each button is a clear, vivid comic drawing representing that specific episode:
    1. *Saves your ass* (e.g., glowing smartphone whispering the winning line in a tense room/date with Q4 peeking from the bag).
    2. *Saves your income* (e.g., golden honeycomb of home PCs / Worker Bees dropping coins into a jar while you sleep).
    3. *Saves your life* (e.g., friendly coalition of free AIs shielding Earth / Gen-Z while starships rise).
  - **Caption placement:** Directly below each round button, centered, crisp, and readable on both phones and PCs (NO project names):
    - Button 1: `AI that saves your ass`
    - Button 2: `AI that saves your income`
    - Button 3: `AI that saves your life`
- **Strict Horizontal Row Rule (All Screens & Zoom Levels):**
  - All 3 buttons MUST remain in **one single horizontal row of equal width and equal importance** on EVERY device (smartphone, tablet, PC) and at EVERY screen width or zoom level — never collapsing into a vertical stack on mobile.
  - Implementation: an invisible borderless 3-column HTML table (`<table role="presentation" style="width:100%; table-layout:fixed; border-collapse:collapse; border:0;"><tr><td style="width:33.33%; text-align:center; vertical-align:top; padding:4px;">...`) so Bootstrap/Moodle mobile breakpoints never break the 3-across row.

## 3. Target Episode Links (Confirm With Nir Before Publishing)

- Button 1 (`AI that saves your ass`) -> Episode 002 (`https://www.strulovitz.org/mod/page/view.php?id=62`)
- Button 2 (`AI that saves your income`) -> Episode 001 (`https://www.strulovitz.org/mod/page/view.php?id=61`)
- Button 3 (`AI that saves your life`) -> Episode 003 (`https://www.strulovitz.org/mod/page/view.php?id=NN`, once created)
  *(Double-check with Nir whether Button 1 and Button 2 point to 62 and 61 or 61 and 62 before pushing live.)*
