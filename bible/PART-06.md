# SILVER TONGUE - THE BIBLE
# PART 6 OF 12 - GOING LOCAL (LOCAL MODELS, CHOOSING THEM, INSTALLERS)

## 6.1 Purpose

The live model is local from the start (Part 3). This part does the rest: it makes the live model fit a laptop on battery and other people's computers, moves the simulations to local models for those who want it, and turns the project into something an ordinary person can install. The aim is that during the real conversation nothing needs the internet and nothing leaves the laptop and the phone.

## 6.2 The local server

Default: Ollama, reached at http://localhost:11434/v1. Any other OpenAI-compatible local server (LM Studio, Unsloth Studio, llama-server) works by changing the base URL.
Add one setting per role, <ROLE>_THINKING_STYLE, so a local role can use the style "ollama" while cloud roles keep "openrouter".

Four things the builder must do, because each one fails silently if forgotten:
a. Context length. Ollama's default context is small and it cuts long prompts without warning. For every local model we use, create a named variant from a Modelfile in local/modelfiles/ that sets the context: 16384 for the live model, because all the prepared moments are in front of it, 32768 for Engine roles. Use the variant's name in the settings.
b. Keep the model loaded. At the start of Live, load the live model through Ollama's native API with keep_alive set to stay loaded, so the first sentence of a session does not wait for loading.
c. Keep the cached beginning. A local server reuses its work when a new request begins exactly like the previous one. The live system message is identical for the whole session, in every kind of call (Part 3, 3.7).
d. Thinking off for Live, verified with llm_ping: no reasoning text may come back.

## 6.3 Choosing the live model: the bake-off

The laptop starts with Qwen3.8 27B, already installed and tested for this job on 1 January 2027. No new downloads are needed for Nir's laptop unless test L8 shows that it is too slow on battery. The bake-off is run then, and in any case before the release, to find the right model for smaller graphics cards.

Candidates: with Nir, list four to six current models from Ollama's library and Hugging Face, in different sizes: one of about 4 billion parameters, one of about 9, one of about 12 to 14, one of about 27 (for example the Qwen3.8 27B already used in Crystal Balls). Include the newest Qwen and Gemma generations, and include one abliterated variant, since some users will want one. All in 4-bit form.

The material: the same as test L4 (Part 3), for every candidate: python -m live.choose_check --model <name>. The reference is the output of Qwen3.8 27B.

The program writes one file per candidate, logs/choose/<model>.txt: for every sentence what the model understood, what it chose, the line, and the seconds.
Run it twice: on mains power, and on battery with the lid closed in the bag.

Judging is by reading, not by a score: does the chosen answer reply to what was said? The builder sorts the sentences where the candidates differ into one file, and Nir reads it. The architect sees it only if Nir says so.
The choice, in words: the model that understands best among those that choose within about three seconds on battery. A small model that is fast and misunderstands is worthless here: understanding is the whole point. Its file size plus about 3 GB for the speech model and the context must fit in the graphics memory.

The same bake-off idea applies to speech-to-text: run tests L2 and L5 with the second engine (Parakeet through sherpa-onnx), read both transcripts, and keep the better one.

## 6.4 If the laptop on battery is too slow or too hot

Apply in this order, and tell Nir plainly what was needed (Rule 10):
a. Set the operating system's power profile to performance while Live runs, and check the laptop's own power mode. Measure again.
b. Make the list shorter: LIVE_MAX_MOMENTS 60. Measure again. Then choose the next smaller live model that still passes test L4.
c. Sentences of one or two words ("okay", "right", "mm-hm") do not go to the live model alone; they are joined to the next sentence. The list is in live/acknowledgements.txt.
d. For users, never for Nir and never the default: the live role may point at a fast cloud model when the laptop has internet. Then the words of the room leave the laptop, and the Desk says so in red.
e. A power bank able to feed a laptop keeps it in mains mode inside the bag. This may turn out to be the simplest answer for Nir too; on day one the closed laptop used 65 percent of its battery in 20 minutes of steady work. Live works only part of the time, so it should last longer. How much longer is measured by L8, not guessed.

## 6.5 Simulations on local models

Every Engine role can point at the local server. Then:
- PARALLEL_RUNS=1.
- Director and Coach keep thinking on; the others off.
- The cast list may hold one model or, if they fit, two; different temperatures and seeds give the variety.
Expectation, to be measured and recorded, not promised: about an hour for a normal-depth event on a machine like the laptop, and a whole night on a machine with 12 GB of graphics memory.

Three presets, stored as files in config/presets/ and chosen on the Desk's settings screen:
1. "Cloud simulations, local live" (recommended). The pasted material goes to the chosen provider for the simulations; the real conversation stays on his devices.
2. "Everything local". Nothing leaves the computer, ever. Simulations are slow.
3. "Everything cloud". For a weak computer that will have internet during the conversation.
The cloud line of the Desk (Part 2, 2.5) always tells the truth about the active preset.

## 6.6 Hardware tiers for users

The installer reads the graphics memory with nvidia-smi and proposes a tier. The user may change it.
- 24 GB or more: Qwen3.8 27B, as on Nir's laptop; speech model large-v3-turbo on the GPU.
- 12 to 16 GB: the medium model, if one passes test L4.
- 8 GB: the small model, only if one passes test L4. If none does, say honestly that this computer is not strong enough for the live part.
- Less, or no NVIDIA card: this computer can prepare a conversation (simulations in the cloud, the Forecast, the Lines to read the night before), but it cannot advise during one. The only other way is preset 3. There is no weak mode without a model: without understanding, the answers would be wrong, and a wrong answer in the ear is worse than none.
Record for each tier, from real measurement where we have the hardware and marked "not measured" where we do not: seconds to choose, and battery life.
AMD and Intel graphics and Apple computers are not tested in this version. The README says so in one line.

## 6.7 Installing on a user's computer

One principle for both systems: the installer carries our source code, a locked list of Python packages, and the small tool uv. On the user's computer it creates a private Python environment, downloads the packages and the models, and makes the icons. Do not try to freeze everything into one executable; the GPU libraries break it.

Linux (Debian, Ubuntu, Mint): release/linux/install.sh. It installs into ~/silver-tongue, installs Ollama with its official script if missing, and creates two desktop icons: "Silver Tongue" (the Desk) and "Silver Tongue - Go live".

Windows 11: release/windows/, built on the Windows side of Nir's computers with Inno Setup (free). It produces SilverTongueSetup.exe and also a portable zip with the same content and a start.cmd.
- The installer is not signed, so Windows shows a blue warning. The download page and the README say exactly: "Windows will show a blue box saying it protected your PC. Click 'More info', then 'Run anyway'. The program is open source; you can give its GitHub address to any AI and ask whether it is safe."
- Speech-to-text on the GPU needs NVIDIA's cuBLAS and cuDNN libraries. Install them from NVIDIA's pip packages and add their folder to the DLL search path when Live starts. If that fails, fall back to the processor and say so in plain words.
- Lid: while Live runs, set the lid-close action to "do nothing" with powercfg and keep the system awake; restore the user's own setting when Live stops, and again at the next start if Live crashed.
- Windows cannot be trusted to create a hotspot without internet, so the Windows instructions use the phone's hotspot (Part 4, way a).

The first-run wizard, a sequence of Desk screens:
1. The notice.
2. The hardware check: graphics memory, free disk space, in plain words, with the proposed tier.
3. The preset.
4. The downloads, with the total size shown before starting and progress in plain words.
5. The OpenRouter key, if the preset uses the cloud, with a link to where a key is obtained and a sentence saying that OpenRouter charges per use and nothing runs by the hour.
6. The test: every role answers.
7. Pair the phone, with the link to the APK shown as an address and as a QR code.
Uninstalling removes the program, the models it downloaded, and all events. Updating keeps settings and events.

## 6.8 The order of work for the builder

1. Install the candidates and create their Modelfiles.
2. Run the bake-off on mains and on battery. Nir reads the differences. Set the chosen model for each tier.
3. If the live model was changed, run again: L4, L5, L8, P10 and the real-room test of 5.12.
4. Run the Engine once on the sample meeting, quick depth, everything local. Record the time.
5. Build the two installers. Test each on a clean user account by following only the README.
If a prompt behaves worse on the local model, do not rewrite it alone. Describe the fault and make an architect hand-off.

## 6.9 Pitfalls

a. A cut context looks like a stupid model. Prove the context first (test G2) before judging any model.
b. Two models loaded at once can push each other out of graphics memory and make everything slow. During Live only the live model and the speech model are loaded.
c. A model that thinks when it should not is five times slower. Check G1 after every model change.
d. Do not tune prompts to one local model so tightly that others fail. The user may choose another (Rule 3).
e. Downloads fail. Every download can be resumed and is checked for size before use.
f. Never ship Nir's settings.env, events, paired.json or keys inside an installer.

## 6.10 Tests

G1. llm_ping for every local role: the model answers, and no reasoning text comes back where thinking is off.
G2. Context proof: send the live variant a prompt of about 14,000 tokens that begins with a marker word and asks for the marker. It must be returned.
G3. The choose_check files exist for every candidate, on mains and on battery.
G4. Test L5 with the local live model. The session report is written.
G5. Test L8 with the local live model, on battery in the bag.
G6. The Engine on the sample meeting, quick depth, everything local, finishes and passes the validators.
G7. The Windows installer on a clean Windows account, following only the README, ends with a working Desk and a paired phone.
G8. The Linux installer, the same.
G9. The airplane-mode test. Mobile data off on the phone, no other network on the laptop, preset "Everything local". A whole session with testdata/sample-run.wav played in the room works from start to end. Film it; the series uses it (Part 8, station 10).

Milestone A7 is reached when G1 to G6 and G9 pass. G7 and G8 belong to milestone A8.

END OF PART 6
