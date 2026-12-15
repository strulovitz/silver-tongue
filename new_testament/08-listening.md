# 08. A stopwatch that starts where the speaker stopped

This is a reference bench for A3, not a claim that A3 has been implemented. The segmentation exercise starts with voice decisions, not a microphone. It is designed so a future builder can replace one boundary at a time without needing a human to repeat a sentence exactly.

## One block through the chain

The phone produces 1,600 signed samples each 100 ms. Two bytes per sample give 3,200 bytes. Interpret little-endian, one channel. The integer -32,768 maps to -1; 32,767 is just under +1. Reject an unexpected frame size before handing it to the queue. `replay.accept_pcm` is a pure contract check, not proof that a device really supplied the right format. For a USB device negotiate its native format and resample continuously. A different resampler per block can lose phase and create false boundaries. A callback records the local capture time, pushes a bounded block reference and returns. It must not wait for transcription, networking or disk.

Keep three clocks. The sample cursor counts delivered audio; a monotonic clock measures delay on this machine; calendar time identifies the test. Never subtract a phone wall clock from a laptop monotonic clock. The future phone can report a local receipt-to-draw interval in a debug test. Measure absolute end-to-screen delay with a common reference, such as a filmed synthetic test with an audible marker. Label a server-only result as end-to-send. It is not a screen measurement.

## Segmentation exercise

Represent speech by 1, quiet by 0. `split_frames` yields half-open intervals measured in 100 ms blocks. Quiet inside an utterance stays inside. Closing silence is excluded from the returned audio but it still cost time. Three voiced blocks followed by six zeros are too short. Four voiced blocks followed by six zeros produce `[0,4)` at the end of the tenth block. Four ones, five zeros and five ones are a single unit. At the sixth consecutive zero commit it. Exactly 120 voiced blocks force a cut; five more at end of file form a second piece. A clean file end flushes a valid tail. An explicit End during a real session discards it, rather than initiating one last inference.

Silero and a particular audio API may not use 1,600-sample windows. Reblock the continuous stream into the detector's required window size, carry the remainder and state across calls, and translate each detection back to its source sample interval. Do not round every detector window independently to 100 ms. To test a proposed adapter, feed one waveform once as a whole and again at irregular chunk boundaries. Boundary differences larger than one actual detector window need explanation. Reset state at source switches. Never splice the last half word from the USB source onto the start of a phone utterance.

The original test asks for no mid-word cuts and a hard twelve-second ceiling. Continuous speech can make these incompatible. Keep a short ring of recent low-energy boundaries, prefer the last suitable boundary before the deadline if approved, and carry unconsumed samples forward. If no boundary exists, label the cut forced and test the transcript around that position. Do not claim a perfect sentence detector from pause timing. An overlap experiment needs its own de-duplication test before use.

## A time budget with no missing seconds

Worked numbers, not a hardware result. Last voiced sample at 0 ms, silence decision at 600, transcript at 810, nearest lines at 820, refined result sent at 1,900. The match took ten milliseconds after text, but the first answer took 820 ms after speech. A target of under half a second measured from the sound ending is impossible with a 600 ms wait alone. Report that conflict plainly. For a two-second total, only about 1,400 ms remain after the silence wait for queueing, recognition, retrieval, generation, validation and display. A timeout of eight seconds limits failure; it is not a latency target.

`gates.timing` separates listener, recognition, first answer and refined delay. It counts jobs with no successful time as outcomes, never as zero milliseconds. Report the number of samples behind a percentile. With a tiny set, a 95th percentile may simply be the maximum. A run with three fast successes and twenty abandoned calls is not a fast assistant. Track the fraction of sentences still current when the first useful line actually arrives. For a controlled recording, mark the onset of the next speaker, then ask whether a useful answer was available before that point.

## Congestion and silence

There are two queues, not one. Audio is chronological evidence. Writer requests are replaceable proposals. If recognition falls behind, apply the specified joining rule to waiting pieces with preserved original start/end positions. Track the joined count so a slowdown is visible. If the physical capture buffer overruns, report a discontinuity and reset the detector instead of silently joining two unrelated parts of speech. Bound both retained audio and outstanding provider work. A dropped writer ticket cannot retroactively cancel a charge.

A speech recognizer can hallucinate a closing line over silence. Test silence alone, air-conditioner hum, a chair scrape, a real short “Thank you”, and the same phrase inside a longer sentence. Normalize case and surrounding punctuation for whole-phrase comparison. Do not remove a substring from the middle of speech. The Bible's whole-phrase filter can suppress a genuine standalone thank-you; record that tradeoff. The zero-input control must not start a stream of model requests. Keep tests separate from real speech and use only authorized native-language or synthetic material.

## How to judge two recognizers without a model judge

Align the same close and far passages by reference time. First read the names, negations, amounts, conditions and dates. “Can” versus “can't” can erase the reason for the answer, while an omitted filler hardly matters. Mark each disagreement as missed speech, insertion, substitution, segmentation or unclear reference. Keep the literal transcript next to any normalized comparison. A fixed expected phrase that only one engine sees is a regression case. A system that only hears the close mix has not passed a room test. Do not record any new voice for this exercise.

## Privacy proof that can actually pass

The original L7 formulation searches the whole project for a phrase already in a stored test transcript. That can fail before Live even starts. First baseline the synthetic fixture and enumerate the known reference copies. Use an ephemeral distinct canary injected into a fake recognizer after file reading. Leave it out of source code and command-line arguments. Snapshot output paths, then run the non-debug exercise. Inspect only new or modified outputs for the canary; verify no new audio file was written. Include exception handlers, temporary files, logs, crash reports, UI state and queued tasks. End the session with a callback deliberately delayed. Let it complete. Check again. This tests retention by the app, not physical erasure of every memory cell or remote provider retention. Record the narrower claim honestly.
