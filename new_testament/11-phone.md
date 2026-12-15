# 11. A person has one glance

## Build an instrument, not a chat history

Think of a hand going toward a phone without the owner turning away from a conversation. They can glance once. Put the action word near the beginning of the first line. A sentence that ends “...unless Tom disagrees” can look like a commitment until the last word. Prefer “Not yet. Tom needs to check the dependency.” An editor's duty includes what the reader could understand after reading only the first half. Never truncate a line to fit and accidentally drop a negation.

Make one screen-state value per rendered frame. It contains connection state, active event identity, microphone source and health, battery status, the newest sentence index, heard text, a possibly older set of choices, whether the set is actionable and the selected tone. The service owns this state. Recomposition, rotation and the back gesture do not own the connection. Speak only from a fresh service snapshot. Avoid freezing an old string in the callback of a large button.

## Screen choreography

An empty active session should say it is listening without displaying invented answers. On a new heard event dim the old choices and start the pending mark. A current instant set is immediately actionable. A refined set replaces the complete group in one frame including tone colors and labels. If the best tone changes, move that line to the first slot, preserving the configured order for the rest. A gesture that began on an earlier set must not silently select a different line when it ends. Capture the group identity at touch-down and confirm it at activation. If it changed, cancel the tap and show the new state. This is a proposed interaction rule; test it with the owner before adoption.

`replay.Display` preserves the old data until replacements arrive but `choices()` returns nothing for a stale group. A late heard message for the same sentence should fill the caption without clearing an already refined group. An unvalidated packet with a large number must not advance the display. A repeated pending for a refined number cannot demote it. Construct a new display on the next confirmed session or socket generation. The reference accepts only the display subset of messages. It is not a decoder for the entire Wire.

## Typography exercise with the actual sheet

Use m0001, m0035 and m0047 first. Test the longest displayed line by measured glyph width in the actual font, not just English word count. A fourteen-word line containing short verbs is much shorter than one containing “responsibilities” and “commitment.” Render at default font scale and again with accessibility scaling. In portrait, reserve the bottom controls and top health strip before measuring the remaining region. In landscape, use a separate layout measurement. Keep the best line first in both reading orders. If four readable lines cannot fit, surface the constraint rather than hiding a line or silently shrinking below the agreed size.

Run a no-color check. The word SMART or WARM must remain visible. Use the same meaning for instant and refined even in grayscale. Do not encode heat solely as red or a warning solely as motion. A screen reader must not read every arrival aloud by default; spoken output must respect the user's explicit action and route. Check a warning arriving at the same moment as a long answer. Reserve space so the action buttons do not jump under a finger.

## Whisper is a route, not a list of connected devices

The dangerous assumption is that a connected headset proves speech is routed to it. A paired accessory may not be selected. A Bluetooth speaker may look like a media destination. A route can disappear after the check but before the text-to-speech engine emits its first sample. The Python oracle only decides whether a request is eligible in an abstract state. It cannot prove that Android will keep the loudspeaker silent.

Recommended engineering spike before promising this feature: generate a short harmless synthetic test line, route playback through an explicitly controlled private output where supported, check the actual routed device, listen for route changes throughout playback and stop immediately on uncertainty. Evaluate whether direct system TTS offers enough control. If it cannot guarantee the requirement, investigate an in-memory synthesis-to-player path under the same privacy rule. Do not silently write temporary speech files. If device behavior still cannot establish a private route, keep the feature silent and report the limitation to Nir. A successful playback callback is not evidence of the physical output used.

Test with no device, ordinary loudspeaker, a wired headset, USB headset, Bluetooth earbuds, an external Bluetooth speaker, a disconnected accessory, a route switch mid-word, pause while starting, End while playing and an interrupted call. The system should never fall back to speaker for a requested suggestion. Capture the outcome as a category, not spoken content. Use the allowed demo meeting sound separately; it is not a waiver for Whisper. A failed route should give one brief visual and haptic indication rather than retrying speech automatically.

## The five-second wheel

The first press chooses the best line, the next cycles among the remaining tones, with wraparound. Use elapsed time, not clock-of-day. Pin the wheel to the current group. `replay.whisper` illustrates the boundary at exactly five seconds and at five seconds plus one millisecond. A fresh index or changed kind resets to best. Destroy the previous wheel on session changes, route loss and End. For an explicit tap on a line, speak that tone only; test separately whether the next general press ought to restart from best. Never enqueue several long old answers in a TTS backlog. Prefer one current utterance and an explicit user action to repeat.

## A test harness a second builder can implement

Expose stable accessibility text for status, best tone, each labeled suggestion, warning, pause and end, without persistent debug strings. The synthetic driver first obtains the current screen bounds through the UI tree, then taps the center of the intended node. Do not hardcode pixels from a different handset. Wait for the specified state with a deadline rather than sleeping five seconds between actions. On failure record the expected state and the category of the observed state. Save screenshots only for the synthetic fixture. Real meeting words do not belong in a screenshot archive.

Rotation during a pending result should leave one service and one series of sequence numbers. Screen off should leave a working headset control after ten minutes. Denied microphone permission should leave the laptop microphone path usable. Revoked permission mid-session must stop phone capture. A notification action should use the same pause/end code as the visible control. Test battery restrictions on the real Samsung, with the actual target SDK selected after checking current platform requirements. An emulator cannot prove the headset or power policy.

## Demo truth test

A phone in airplane mode can replay prepared audio and timed suggestions. It is a rehearsal of the interface, not evidence of recognition. Make the banner survive rotation and the whole reading-to-lines transition. A tap on End returns to the demo exit, not a real server. A real session cannot inherit demo audio or pairing state. Launch the demo with no PC and no permissions granted. A first-time reviewer should reach its first sentence without being asked to purchase, sign in or discover a laptop.
