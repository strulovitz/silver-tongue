# HAND-OFF FOR CLAUDE OPUS 5.6 — 1 JANUARY 2027 — NEW VISION: NO PHONE, NO RAG, CAPABLE AI CHOOSES

You are Claude Opus 5.6. Nir Strulovitz has chosen you as the new architect and writer of Silver Tongue, replacing Claude Fable 5.2. You have no memory of earlier chats, and that is expected. Nir created the whole project and owns every decision in it; his words are commands. He is not technical. Write to him in short, plain sentences on one screen.

Nir's instruction for how to work with him:
- Never say "it is allowed" or talk about what the Bible permits. He wrote the project. State plainly what you will do and do it.
- If you think he is wrong, say so once, plainly, then do it his way.
- Be economical. He pays for every character you write and every model call you cause. This change is in the heart of the project, but it is focused and relatively easy. Do not pad, do not rewrite the whole Bible when a few sections change, and do not run paid tests yourself.

THE PROJECT IN FIVE SENTENCES
Silver Tongue (github.com/strulovitz/silver-tongue, public, MIT plus CC BY 4.0, English only) prepares one person for one real conversation and then helps him during it. Before the conversation, an Engine on the PC plays the people in the room several times with variations; a Coach learns what works; Python packs everything into one JSON file, the Cheat Sheet (moments with four prepared lines each, lessons, a live brief, last_resort lines). During the conversation, Live uses a microphone, speech-to-text, and the Cheat Sheet to put four things our guy could say on his phone after every sentence. Everything is files and JSON, no database. All models are settings lines in config/settings.env (no model name in code). The project is also a mission: local AI on ordinary people's own computers, against Big AI, and in the end the Hive.

WHAT NIR SAID TODAY (his own words, binding)
"the whole thing of doing it like RAG with vectors does not work - as we have just seen - and we need to do this whole thing instead of on the phone, only on the computer (laptop) and a capable AI model needs to run and think and decide the best option (pick it NOT by how many similar words are in the sentence, but instead by the actual meaning, the AI must understand what it's talking about, we cannot do it in this way of vectors and python)."

"NO PHONE AT ALL, ONLY STRONG LAPTOP. NO RAG STYLE AT ALL, ONLY CAPABLE LOCAL AI CHOOSE BETWEEN THE PRE-PREPARED OPTIONS."

In plain requirements from Nir:
1. Throw out the RAG-style/vector method completely. No sentence embeddings (all-MiniLM-L6-v2), no cosine or dot-product similarity, no "nearest moments", no background-sentence yardstick, no vector files in local/models/minilm, no Python similarity picking. It matches wording, not meaning, and it just failed a real test.
2. Instead, a capable AI model must think and understand what is being said, and choose the best option by meaning: the actual sense of the conversation, not how many similar words appear.
3. NO PHONE AT ALL, ONLY STRONG LAPTOP. All thinking and choosing happens only on the strong laptop. No model, no matching and no decision runs on a phone. Where the Bible puts work or a choice on a phone (Part 5 and Part 12.4 "the phone alone", and the note in 3.6 that the MiniLM files will also be used inside the phone in Part 12), correct it: the phone, if it remains at all, is only a thin screen fed by the laptop and contains no AI. Read Nir's words as written and make the Bible agree with them everywhere.
4. ONLY CAPABLE LOCAL AI CHOOSE BETWEEN THE PRE-PREPARED OPTIONS. The Engine already prepared the options in advance. During the conversation the capable local model (the live role, configured in settings.env) reads the heard conversation and the prepared options, understands them, and decides which one is the best answer for this moment. If you understand "pre-prepared options" differently, state that plainly in your answer and rewrite the definition in the Bible.

WHAT FAILED TODAY (the evidence Nir is reacting to)
The builder had implemented Part 3.6 exactly as Claude Fable wrote it:
- Load the active Cheat Sheet (51 moments in events/sample-meeting/cheatsheet.json).
- Turn every moment's cue and its two also_heard_as sentences, plus about 300 ordinary sentences from live/background.txt, into vectors with all-MiniLM-L6-v2 in ONNX form (local/models/minilm/model.onnx and tokenizer.json). The recipe was: tokenize with a limit of 128 tokens, run the model, average token vectors with the attention mask, scale to length 1.
- For each new sentence, score by dot product and take the NEAREST_MOMENTS (3) closest distinct moments; give instant lines if the single closest sentence of all was a cue.
Test L4 from Part 3.13 was then run:
- Take 20 moments of the sample Cheat Sheet (the first 20 of 51).
- For each moment, use one also_heard_as sentence as the query, with that exact sentence removed from the index.
- Pass if the source moment is among the 3 nearest distinct moments.
Result: 6 right out of 20; 14 misses. This is a failure by the Bible's own standard ("nearly all").
Examples of misses:
- m0001: query "Take the contractor and eliminate overtime, or explain yourself." Nearest 3 were m0049, m0009, m0018. The correct moment m0001 was not in them. Similarity to its own cue was 0.485; similarity to m0049 was 0.736.
- m0002: query "Will you take the deal or not?" Nearest 3 were m0003, m0035, m0001; source m0002 missing.
- m0003: query "Tell me what you're willing to take out." Nearest 2 were m0012, m0002; source m0003 missing.
The builder checked the code by comparing against the official sentence-transformers all-MiniLM-L6-v2: the vectors are identical (cosine 1.000). So the arithmetic is not broken. The vector/RAG method itself compares surface wording, and this Cheat Sheet's 51 moments, produced by four simulated runs, contain many near-duplicate moments whose words are closer to the query than the true source moment is. The test's expectation cannot be met by this method on this truthful data.
Nir's reaction: this is exactly why we do not do it with vectors and Python. A capable model must understand the conversation and pick the option by meaning. He also noted that Claude Fable 5.2 did not foresee this failure and could have saved time and money.

THE CURRENT CODE STATE (1 January 2027, for the builder)
- Engine milestone A2 is complete: engine/ has simulate.py, pack.py, validators.py, common.py, report.py; prompts/ has the Engine prompts; events/sample-meeting/cheatsheet.json has 51 moments, samples, lessons, live_brief, last_resort, forecast.
- Live (Part 3) was built today: live/ now has audio.py, listener.py (Silero VAD), stt.py (faster-whisper large-v3-turbo, CUDA), matcher.py (the vector matcher being rejected), writer.py (the live model call), session.py, health.py, devices.py, test_live.py. Prompts added: prompts/live_system.txt, prompts/live_turn.txt, prompts/live_sofar.txt. Test material: testdata/ami-10min-close.wav, testdata/ami-10min-far.wav, testdata/ami-10min-reference.txt, testdata/extra-run.json (from one paid extra Engine run, 65 calls, 130,210 prompt tokens, 6,118 completion tokens), testdata/sample-run.wav (30 turns, 5 distinct synthetic Piper voices, no real voice).
- Live test results: L1 (microphone list and 5-second loudness) passed; L2 (speech-to-text on AMI, close-mouth mix and far microphone) passed with word-match ratios 0.829 and 0.740; L3 (listener) passed, 107 sentences, longest 12.0 seconds, none under 0.4 seconds; L4 FAILED 6/20 as above; L5 (whole chain on sample-run.wav) ran: 38 sentences, instant lines for all 38, refined lines for 22 of 38 (the rest had no refined lines after the writer's answer failed the 14-word check or the call failed), 39 calls, 78,217 prompt tokens, 4,166 completion tokens; L6 (triple speed, latest wins) passed, 3 abandoned calls, zero stale lines; L7 (privacy, DEBUG_TRANSCRIPTS=off) passed, zero new files contained a sentence from the audio after the session.
- A3 (Live) is NOT signed off: L4 fails and the whole matching approach is now rejected by Nir.
- Besides matcher.py, the most affected Bible text is Part 3 sections 3.6, 3.7, 3.13 (L4), Part 0 (0.4 programs, 0.7 c), Part 1 section 1.9 (Cheat Sheet shape if options change), Part 4 and Part 5 (phone), Part 6 section 6.3 and 6.6 (bake-off and tiers), and Part 12 section 12.4 (phone alone). Read the whole Bible and find every place the vector method or the phone AI appears.
- One small builder change to know about: Part 3.7's live_system.txt needs OUR_GUY_NAME, but the Cheat Sheet schema in Part 1.9 does not include it, so the builder added "our_guy_name" to the Cheat Sheet in engine/pack.py and regenerated events/sample-meeting/cheatsheet.json. Keep it, replace it, or specify the right place.

YOUR TASK
Read the whole Bible now (Nir will give it to you). Then correct it according to Nir's new vision above:
- No RAG, no vector similarity, no MiniLM matching anywhere.
- A capable local AI model, running only on the strong laptop, reads the conversation and the pre-prepared options from the Cheat Sheet and chooses the best one by meaning and understanding.
- NO PHONE AT ALL, ONLY STRONG LAPTOP: no AI work on the phone.
Keep the rest of the project intact: Engine simulations, Cheat Sheet as the prepared material, JSON files, settings per role, no database, spending guard, tests. Only change what this new vision requires. Be concrete: say exactly what happens to each affected part (for example what part 3.6 and 3.7 become, what the live model receives and returns, what the tests L4 and L5 become, what happens to Part 12.4 and the phone sections).

ANSWER FORMAT (three sections, plain text, no tables, no collapsible sections)
=== FOR NIR ===
At most ten plain lines: what you changed and why.
=== AMENDMENT ===
One block of text to append to bible/AMENDMENTS.md. Name the part and section it overrides. Give every changed section or prompt whole, never as "change line 3". Make the new vision complete enough that a builder can implement it without guessing: which model role thinks and chooses, what exact input it gets (the heard sentences and the prepared options), what it returns, how the four lines reach the phone or the laptop screen, and what is deleted (MiniLM files, background.txt, nearest-moments rule, phone-alone matching).
=== FOR THE BUILDER ===
The smallest ordered list of steps to apply it, which old files to delete or keep, and which tests to run (with their new expected results). Do not ask the builder to run paid Engine simulations unless unavoidable.
