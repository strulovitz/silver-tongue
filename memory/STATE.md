# STATE

2026-12-14 evening: Milestone A1 is complete. The twelve-panel comic is complete and live. Track A has started on the laptop.

Google Play: the existing personal developer account is active. Nir's national ID photos were submitted successfully and Google says identity verification may take a few days. Non-trader status was declared and saved. Android-device access was verified with the Google Play Console phone app. Contact-phone verification remains blocked until Google approves the identity documents. Do not create another account or pay again.

A1 results:
- Battery test passed and recorded. On mains, qwen3:8b hardware-only generation was about 85 tokens/second after warm-up. During 20 minutes on battery with the lid closed in an open-top bag, generation averaged about 49 tokens/second, battery fell from 96% to 31%, and the highest GPU temperature was 55 C. The test did not stop for heat. Raw results: logs/a1-battery-test.jsonl.
- Lid test passed: the heartbeat had no gap while the lid was closed.
- Rode USB microphone test passed: 35 seconds of synthetic English speech played about two metres from the transmitter was recorded clearly enough for Nir to understand. Raw recording: logs/a1-rode-test.wav.
- Phone-hotspot link test passed with mobile data off. Laptop to phone: ping 3/3 to the phone gateway. Phone to laptop: the phone loaded the test page from the laptop. The working method is phone hotspot, laptop joins. Raw results: logs/a1-link-retry.jsonl.
- Full OpenJDK 21, adb, and the official Android command-line tools are installed. adb devices -l detects Nir's Samsung SM-S908E as an authorized USB device.

Next action: begin milestone A2, the Engine, following bible/PART-01.md. Copy only the permitted functions from crystal-balls/common.py, keep the MIT notice, create the sample event and prompts, and implement the Engine with resumable tests. Development language models must be cloud models through OpenRouter until A6. Choose real model slugs with Nir from the live OpenRouter list and ask for the key only when settings.env is needed.
