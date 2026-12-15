# 12. The unplugged laboratory

## The first measurement is a warning, not a prediction

The recorded A1 exercise consumed 65 percentage points over about twenty minutes of steady generation. It reached about 49 tokens per second after warm-up on battery compared with about 85 plugged in. The measured maximum temperature was 55 C. These are statements about that specific hardware load. A model generating continuously, a recognizer waiting between utterances and an idle laptop with a phone connected have different duty cycles. Extrapolating that run to a promised meeting length would be misleading. Do not treat a cool temperature as proof of adequate runtime.

The engineering question is how often the expensive path must work and how long it takes to return to idle. The product question is how often the answer is there before the user needs to speak. A larger model may improve the reading copy yet leave the real screen waiting. These two questions require separate evidence.

## Four controls, one recording

After A6 and approval for local candidates, keep the speaker order and recording constant. Write down the fixture fingerprint, selected audio source, room geometry where applicable, power state and starting charge, display and lid state, model file and quantization, server version, context setting, active speech engine, number of cached tokens if reported, and whether this is the first or a repeated turn. Record changes to the environment before comparing runs.

1. Idle control. Load the approved chain and connect the phone. Feed synthetic silence for the measured interval. Count unexpected requests and measure the power cost of staying ready. A recognizer hallucinating polite closings must not become an invisible model workload.
2. Listening control. Replay the fixed recording through segmentation, recognition and matching with a deterministic writer stub. Measure where the queue becomes nonempty. The resulting delay is the part a faster language model cannot remove.
3. Writer control. Send the saved test-only text contexts without audio. First request cold, next warm, one with a deliberately changed prefix to measure caching effects. The changed prefix belongs only to the diagnostic. Use the identical real prefix for ranking candidates.
4. End-to-end. Reconnect the real components. Run the same file at normal speed and later with the specified congestion test. Use the real-room measurement separately. A performance win in the writer-only control may disappear when both models share graphics memory.

For a battery comparison start at a comparable charge and thermal condition. Recharging between trials can heat the machine. Keep ventilation clear, obey equipment limits, stop for heat or insufficient charge, and record an early stop as an incomplete observation. Do not compare a ten-minute fragment on one model against an entire session on another without clearly labeling the common portion. Carry forward the most recent baseline, not a historical peak from another setup.

## Context proof before a quality judgment

Record the actual size of the assembled fixed prefix, user block and reserved completion. Put a synthetic marker near the beginning of a long test, ask for it at the end, and inspect both the answer and server-reported input length. One correct marker does not prove the middle was retained. Repeat with a distinguishable second marker near the middle and a final marker near the end. Do not use personal material. A server returning less context than requested is an integration fault. A model that sees all markers but misses one instruction is a different problem. A token counter from another model can provide an estimate but cannot certify the limit.

Check thinking-off by observing both returned metadata and elapsed response behavior using the provider's documented controls. A missing visible reasoning field alone is not proof of zero hidden computation. Check for truncated output, finish reason, empty JSON, and repeated prompt ingestion. If the server supports parallel requests, test with a summary job overlapping an utterance. Preserve the more urgent reply first. If caching only works in one slot, measure the cost of a summary occupying that slot. Do not solve a slow writer by allowing old answers onto the phone.

## Blind reading bench

Take twelve exercise positions that span short, long, angry, tentative and ambiguous speech. Select them before seeing results. For example: m0001, m0004, m0008, m0011, m0018, m0024, m0032, m0035, m0039, m0042, m0047 and m0050. Include one off-topic ordinary sentence in a separate control. Hide candidate names and vary their presentation order deterministically by fixture ID. Retain an answer key locally. Show the recent exchange, the new utterance, each candidate's lines in presented order, whether validation passed and the time. Don't allow a technically valid candidate to look good by omitting all failed outputs.

For each exchange ask the reader: Which line could you say now? Which would get you in trouble? Does the first line answer the actual question? Do all four preserve the same facts? Does the funny line relieve pressure without humiliating someone? If none would be usable, keep that observation. Write a reason such as “it agrees to an earlier customer date after calling it internal.” That is a useful future fixture. A numeric average would conceal it. Compare with the designated reference, not an assumption that a cloud answer is automatically right.

## A failure tree for the builder

- Slow first request only: confirm process warm-up, speech model residency and whether the fixed prefix was actually evaluated before the first real turn. Time the preload separately.
- Every request slow: compare prompt ingestion with decoding. If a long identical prefix is reprocessed, inspect byte differences before reducing model size. If decoding dominates, compare actual output lengths before comparing tokens per second.
- Good on mains, poor on battery: establish the power state and concurrent GPU use with the same fixture. Do not claim a general model failure. Follow the original remedy order with Nir's approval where required.
- Correct raw lines, wrong screen: inspect sequence IDs, best-key ordering and render delay. Changing the prompt cannot fix a race after generation.
- Fast but unrelated lines: compare transcription, the winning cue, the public brief and the newest sentence as separate observations. A wrong negation in text makes a plausible writer answer look incompetent.
- No candidate meets the requirement: report the fastest acceptable instant path and the measured gap for refinement. Do not relabel an eight-second timeout as the two-second goal.

## Installers as repeatable experiments

Give installation a resumable list of artifacts: exact version, source, bytes expected, integrity digest when published, destination and owner. Download into a partial file, validate it, then expose the completed name. A double-click tomorrow should resume a verified partial or discard an incompatible one. Do not erase a user's preexisting model because the installer also knows its name. Keep a manifest of what this installer created, what it reused and what the user supplied. Make the final deletion summary explicit for event data. An upgrade should not be implemented as an uninstall.

Test on a clean account with no inherited environment, then in an account with a preexisting local server, a path containing spaces, an interrupted network and insufficient disk space. Test CPU fallback for speech and label it. On Windows record the previous lid policy before any temporary change. Restore it after a normal exit and on the next start after an interrupted exit. On Linux check that the inhibitor disappears with the launched process. Test rollback by returning to the preceding application version against a copy of synthetic settings. Neither a tested laptop nor a successful download proves another hardware tier works.
