# 10. An answer has an expiry date

## A failure a fast network cannot fix

The person asks, “Can you sign?” A moment later: “Actually, can you just read it?” A delayed answer to the first question arrives while the second is on screen. This is worse than a spinner. The rejected commitment is now a rejection of a review. The audio, writer, Wire and phone must agree on which answer still has permission to appear.

`replay.Session` assigns a local epoch and a rising sentence number. These are not two new Wire fields. The epoch invalidates internal callbacks; the sentence number is the existing `n`. The callback must have the current pair and an outstanding writer slot. Success, invalid output and timeout each consume the slot once. Pause and End invalidate outstanding tickets. A new conversation may also have a sentence 1. Comparing only the number would let yesterday's callback pass.

## Walk the exact race

1. Start the synthetic session. Hear A with a saved match. Emit `heard 1` and `lines 1 instant`. A writer request gets local ticket (first epoch, 1).
2. Hear B with no match before A returns. Emit `heard 2` and `pending 2`. Keep the earlier choices dimmed for orientation; they are unavailable to Whisper.
3. A finishes. Drop it before any outbound queue. If A was already in the queue when B arrived, the consumer rechecks the ticket immediately before send. On the phone `n` is already 2. Never depend solely on transport cancellation.
4. B times out. Use the last-resort set once. A later success for the same ticket cannot overwrite it. A new valid utterance will replace it normally.
5. Disconnect the phone. If USB is the source, the server keeps only the current display snapshot for recovery; it does not replay every old suggestion. If the microphone is the phone, the source is absent. Set the microphone indicator accordingly and close any partial fragment at the boundary rather than creating a fictional continuous word.
6. Reconnect on the current connection. Validate welcome, then status, then the current heard and current lines or pending. Treat old connection callbacks as dead. If the active event differs, invalidate stale reading material and request the current version. Do not open the microphone solely because the app relaunched.
7. End. Stop capture first, invalidate jobs, drain and clear buffers, transcript, summary, snapshots and outgoing queues, then acknowledge. The oracle clears only the state it owns. The real adapters must separately release native audio buffers, stop speech playback, and prevent logging. Never claim physical memory erasure from setting a Python reference to None.

## Recovery gap in version 1

Suppose the phone disconnects after sentence 47. While it is away, the laptop ends that session and a different one is started against the same event. The phone returns to sentence 1. There is no permanent session ID in version 1. Do not maintain the old high-water number blindly across a fresh verified connection. Make a fresh display instance for the new connection, render only the authoritative snapshot and ignore callbacks captured by the old connection. That resolves display ordering but cannot prove semantic continuity of an interrupted session. An explicit session identifier is a potential later amendment, not a silent message extension.

Likewise, if a user presses End while disconnected, stop local microphone and speech immediately, show that laptop confirmation is pending and avoid implying that remote erasure is complete. A blind queued End after an entirely different conversation begins could destroy the wrong session. Treat the ambiguity as an unresolved protocol case to settle before release. The rule about ending after the last sound does not necessarily bound time away if the room never goes quiet. Test a continuous sound fixture, not just an empty room.

## A transcript-free trace

Give every fixture a non-personal run label. Track monotonic event time, local connection generation, local session epoch, sentence index, message category, accepted or ignored, reason and queue depth. Never record sentence bodies, suggested lines, snippets in exception messages, pairing material or packet dumps from a real room. For synthetic W2 only, keep a separate expected-output file with words. Do not enable transcript debugging as a workaround for missing ordering information.

    0000 begin / epoch 1
    0810 heard 1 / accepted
    0820 instant 1 / visible
    1260 heard 2 / accepted
    1261 pending 2 / dim 1
    1330 refined 1 / ignored: newer utterance
    1750 refined 2 / visible
    1752 instant 2 / ignored: already refined
    2010 end / cleared
    2040 callback 2 / ignored: expired epoch

This timeline is a teaching trace. It is not measured performance. Use integer fixture times to drive a fake scheduler, not real sleeps. Repeat event order with equal timestamps and both orders of finishing and hearing. A completion accepted just before the new heard event is permissible for that fraction of time; a completion accepted after it is not.

## The transport seam

Separate discovery, connection ownership, message validation, session state and display state. A test should be able to bypass discovery and feed a previously captured synthetic JSON frame into the same decoder. A connection sends no meeting content before successful pairing and hello. Define one owner for keepalive deadlines. An incoming ping should get a pong even during busy audio. The phone and server must agree on how the “pong” is represented; verify a golden fixture before writing separate decoders. Frame-size and state checks precede handing phone audio to the recognizer. Do not invent a conversion path for arbitrary sample rates.

On a private hotspot with no internet, distinguish failure to discover from failure to connect. Record which path succeeded: announcement, last address, gateway or manual. Measure a dropped connection first with no audio, then with fixture frames. A fake phone talking to a fake laptop validates the test harness, not a real handset's routing. Run each genuine partner against its fake before combining them. Keep all code in this book transport-free; the reference is reusable on both sides and cannot start a listener by accident.

## One-page acceptance receipt

For a test report state: source and fixture; epoch resets; largest sequence seen; stale sends accepted, which must be zero; duplicates displayed; missing final acknowledgements; status during source loss; resume time from reconnection to latest display; first unexpected transition with the two preceding categories. A successful reconnect that displays a previous answer fails. A successful End that keeps speaking fails. A disconnected icon that conceals a surviving session is a product decision, not a cosmetic bug.
