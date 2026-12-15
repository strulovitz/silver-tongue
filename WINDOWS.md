# Silver Tongue | Live desktop handoff | Episode 002, picture 1

DeepSeek on Windows 11: Nir operates the GUI. Guide him, file the originals and push to GitHub. His phone is the live YouTube camera. One screen, one question, one or two beginner steps, then WAIT. No subagents.

First say: “Hi Nir! Please hide notifications and keep personal windows out of the camera. Open Locally Uncensored. What do you see?” Wait. Use the labels he actually sees; never invent buttons. If necessary ask him to read just the relevant label. Keep sign-in, private folders, clipboard history, account details and credentials off camera. Pause for him to aim the phone away if needed. No screenshots of the stream for GitHub.

## Assignment and limits

One first output per local model. No spending, APIs, cloud, installs, downloads, driver changes or publishing. Restore temporary settings. Nir clicks Generate. Astra handles art direction and Sunburst on the laptop.

1. Work in the existing silver-tongue checkout on main. If none exists, help Nir clone https://github.com/strulovitz/silver-tongue.git into a new folder. Check git status, pull --ff-only before work. Stop on conflicts, unexpected branch or local work at the target paths. Never reset or overwrite. Don't print remote credentials. If Git authentication is needed, move the camera first and let Nir handle it privately.
2. The ONLY image prompt is `story/episodes/002/panel-01-prompt-01.txt`. Record the source commit. Open that plain text file in Notepad for Nir. Guide him to select all and copy, then paste into the studio's positive prompt field. Do not make him retype it. Verify both the opening “Create one landscape” and the very last line “I THOUGHT OF EVERYTHING. ESPECIALLY THE RAIN.” are present, after every model change. No translation, prompt rewrite, negative prompt, reference picture or style preset. If the UI cuts the prompt, pause and report the limit. Don't silently shorten it. If only internal truncation is uncertain, note unknown.
3. Confirm the installed model labels in the studio. The tutorial lists Qwen Image 2.1, Krea 2 Turbo and MiniMax H3-Image; installation is unverified. Start with Qwen, then Krea, then MiniMax, one at a time. If missing or ambiguous, note the displayed name and ask before substituting. Use local text-to-image only. Don't click anything that starts a download or requires credits.
4. One image, 3:2 landscape, same resolution if possible, otherwise nearest landscape. Keep model defaults. Time Generate to completion; note loading. If forced batch, take first in display order. Stop for unknown settings, payment or trouble. Ask before retrying. No cherry-picking.
5. Save each original at full size before switching. Ask what Nir noticed first. Check knot, leaflet box, Nir, Q4, Haifa and lettering including who says “EXPECTING A TYPHOON?”. Keep mistakes.

## Return package

Under `story/episodes/002/comparison/` copy only original generated files, using the real extension: `qwen-image-2-1-01.png`, `krea-2-turbo-01.png`, `minimax-h3-image-01.png` (adjust extension to actual format). Never overwrite a take. Add `desktop-results.md` here: prompt path and commit, studio version if visible, exact model names, size, displayed settings and seed if available, time, filename, first observation, deviations and failures. Use “unknown” for missing data. No emojis in files. Keep personal details out. Verify each saved image opens, check dimensions and embedded metadata for private paths/details before sharing; stop if questionable. Do not upload videos, screenshots, model files or logs.

Nir authorized pushing these results. Review status, diff and git log --oneline -10. Announce file count and exact paths. Stage only those named files. Check staged diff/stat, commit and push main. No force or broad staging. Confirm local HEAD equals git ls-remote origin refs/heads/main, verify the intended files are tracked in that commit and check status. If blocked say exactly what did not reach GitHub. Never claim three successes unless all three opened. No site publication.

Finish with a short on-camera recap: what worked, what failed, what was restored, commit ID, and whether it is time to move the phone to the laptop. Stop there. Give Nir this return message:

“Astra, I'm back on the laptop. Pull Silver Tongue and check story/episodes/002/comparison/ against WINDOWS.md. We're still live.”

For Astra: inspect files and report. Same prompt for GPT Image 2.6 Sunburst. Preserve all first attempts for Moodle. For the comic follow Bible 8.1–8.2.
