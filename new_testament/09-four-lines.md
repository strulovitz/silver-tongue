# 09. Four answers that are actually four choices

## An experiment in one breath

“Can you bring the demo forward?” and “Can you bring the internal review forward?” share most of their words. They should not get the same commitment. In m0038 the external date is fixed. In m0039 calling a milestone internal does not make a customer-ready obligation harmless. A good assistant must preserve the important difference even when it hears both words in the same minute. Start every matcher demonstration with the easy case and end it with the reversal. The first proves the pipeline can find something. The second tests whether the result is useful.

## The paired deck

`drills.txt` contains 51 separately written pairs rooted in the saved sample. Each row has a stable anchor, a fresh question, the distinction a person should hear, an example reply, a changed premise and a second reply. These are constructed exercises, not additional turns that really occurred. The examples are not approved changes to the Coach or an instruction to recite exact words. Each reply fits the fourteen-word limit. The sheet fingerprint is fixed in `workbook.py`. If the sample changes, do not silently attach these keys to different meetings because the IDs happen to start at one again.

Read each lab in this order:

1. Stop at the first voice. Say one answer aloud. Underline the commitment it makes. Do not consult the historical four yet.
2. Read the changed premise. Say what is no longer true. If you would keep the same answer, explain exactly which part survived.
3. Read the editorial key. It contains one defensible choice, not the only English sentence allowed. An alternative passes the human check if it addresses the speaker, preserves the facts and leaves Alex able to keep his word.
4. Inspect the exact rehearsal cue, its alternate forms and saved lines in phone order. The workbook forces the anchor for this exercise. It has not measured a vector hit. Mark which saved lines would be harmful after the change.
5. Inspect the paired challenges. These come from overlap of word counts with other saved cues. A distractor that works equally well is evidence that more than one reference is acceptable. A distractor that sounds fluent but trades away a commitment is a valuable regression case. Do not mistake word overlap for semantic retrieval.

`cases.json` is a local machine-readable working copy. A future listener test may consume the two cues. Never include `reply`, `second`, `distinction`, the anchor ID or the decoy answers as privileged hints to the model under test. Keep the answer key behind the evaluator boundary. The assisted writer may see only what the real chain would retrieve.

## Building the index once

Record a manifest for the embedding model file, tokenizer, normalization policy, maximum length, output layer, pooling, background sentences and sheet fingerprint. One changed field invalidates the cache. The token limit includes special tokens. Apply the attention mask to token vectors, divide by the number of retained tokens, then normalize to unit length. Remove no additional tokens unless the reference tokenizer recipe requires it. `replay.pool` demonstrates the arithmetic. Test a padding vector full of very large numbers: masking it must leave the result unchanged. Reject zero norms, a missing mask or unequal dimensions. A broken vector must not quietly select the first moment.

For each saved moment index the cue and its alternate sentences with the same ID. Keep duplicate wording linked to different IDs when their decisions differ. Encode ordinary background examples with an explicit background tag. Each query compares against the complete index. Keep the maximum similarity per distinct ID over the single utterance and the previous-plus-current utterance. In the reference `nearest`, equal scores among real IDs use stable ID order; an exact tie with background yields no immediate answer. That tie policy is a proposed conservative convention, not a tuned probability. Even when background wins, the distinct nearest real moments remain available to the writer.

Worked miniature: let the query have normalized coordinates 0.6 and 0.8. A matching row of the same coordinates has dot product one. A vertical row has 0.8. A horizontal background row has 0.6. Index the first row twice: it still consumes one slot. Now replace the query with a horizontal vector. The background wins, so send pending and retain the two candidates for context. The vector example is deliberately small enough to check by hand; it is not a claim about English meaning.

## The held-out test and the hard negative

For L4 remove the selected alternate from the index before querying. Search for normalized copies anywhere else in the index, including a repeated alternate on a different moment. Report leakage separately. Choose at least twenty examples spanning source runs and gap moments. Start with cases 1, 2, 4, 8, 9, 13, 17, 19, 21, 24, 27, 30, 33, 35, 37, 38, 39, 44, 47 and 51. Record the first three distinct IDs and the background decision without model scores. An alias already used to generate a sheet is a weaker test than the paired deck. Run the fresh questions separately and label the two sets.

For the hard negative, hold the previous sentence fixed. First ask for a guarantee. Then change only the verb to review. Inspect whether the two-sentence query overrules the fresh evidence. The Bible's best-similarity rule can prefer a stale context. Before recommending a change, collect the exact pair, both rankings and the resulting proposed lines. A bad result may be retrieval, missing coverage, or writing. Run the writer with the right moment forced only in a diagnostic fixture to distinguish them. Do not tune a threshold to this one budget meeting.

## Tones as actions

A smart line makes an important distinction easy to repeat. A funny line relieves pressure without giving away the answer. A boss line helps a decision-maker act; praise alone does not do this. A peers line protects collaboration without volunteering someone else's labor. The facts underneath all four must agree. If one line promises zero and another refuses, the person is choosing a contract, not a tone.

Editorial exercise, not a production prompt replacement. Cue: “Can we show the customer next Friday instead?”

    SMART: The customer date stays September 14. Friday can be an internal check.
    FUNNY: Let's give Friday a rehearsal, not an opening night.
    BOSS: I can bring you a progress review Friday without moving customer delivery.
    PEERS: Let's check progress together Friday and keep the team's customer date intact.

Read FUNNY without the cue. It is less explicit than SMART. Under high pressure pick the unambiguous line. In a friendly meeting, if the date was just confirmed, the shorter joke might work. There is no obligation to rank the joke first because it took the most work to write.

## The writer's evidence window

Freeze stable instructions, approved live brief, lessons, public people and tone definitions once. Keep the newest utterance separate from the twelve previous utterances; do not duplicate the same sentence in both slots by accident. A rolling summary needs a coverage cursor. At utterance 20 the newest twelve occupy 9 through 20, leaving 1 through 8 for the summary. If the last completed summary covers 8 and the next task begins at 40, its input starts at 9 and stops at 28. If the first task fails, the next starts at 1. Never advance a cursor merely because a call started. Keep pending summary inputs in bounded, session-owned memory. A late summary from an ended session must fail the same epoch check as a late suggestion.

Build a context-size receipt using the actual model tokenizer. Twelve lessons, public expectations and three nearest excerpts can exceed the intended budget even when each component looks short. Reserve output and framing first. Show the builder which field exceeded the bound. Do not silently cut the user's primary goal. Verify the prefix is identical byte for byte; a timestamp in the system message can defeat caching. The model does no thinking in Live. One invalid response, one timeout or one failed check means no further paid retry for that utterance. Keep the instant set if present. Otherwise use the approved last-resort bank. The bench chooses the first configured tone for fallback as a deterministic fixture; a production default is still a decision to review.
