# 06. The rehearsal room has two doors

At the first door the question is whether the jobs finished. At the second it is whether a person can use what came out. Do not let a green status at the first door unlock the second automatically. A reference audit, `python3 -B -m new_testament.bench`, reads only the public sample and its saved tuning report. It does not regenerate either one.

## What the saved run actually bought

Eight runs at thirty turns give 240 speaking turns. Thirteen cuts across the entire rehearsal might look reassuring. That denominator is wrong for the agreed test. Group by run and speaker. Multiply the cuts by five; the product must be strictly less than that speaker's turns in that run. This avoids rounding a boundary. A missing speaker is not a zero-percent success; report absence separately. In r1_v2 Priya had two turns. One cut suffices to fail. A change that simply gives Priya more turns might improve the fraction without improving her behavior. Compare both counts and examples.

Count the evidence that reached the user separately. The submitted sheet has 18 moments from r2_v1, 19 from r2_v4 and 14 from the gap exercise. No packed moments are from r2_v2 or r2_v3. The log records both jobs failing after retries. The Coach's other outputs may still use those runs. Do not describe the failures as the loss of two entire simulations. A valid object need not contain a representative set of situations. The useful question now is which decisions are underrepresented.

The first two moments both concern a zero-overtime condition. In one Marcus insinuates that a larger team is padding. In the next Dana wants an immediate yes or no. A superficially similar sentence might now request only a review of the condition. Copying the refusal would be a social error. Cases m0001 and m0002 give the builder a controlled pair. Other high-value boundaries are m0038 and m0039, which separate a progress check from a disguised earlier delivery, and m0047, where a vague assurance changes into an approved position with an unknown start date.

## Before ordering more language

1. Make a map from final run ID to run status, Coach status, moment status, number received, number retained, and reason omitted. Use the actual `work` directory only for the authorized event. The public pack deliberately excludes it. Where no record exists write unknown, not zero. Never ask a model to infer this map from a transcript.
2. If the raw response failed syntax, separate truncation, absent fields, and an actual refusal. If JSON was correct, classify the smallest rejected unit: bad turn, missing key, overlong line, missing alternate or invalid best. The correct remedy for a 15-word line is not buying another 30-turn meeting.
3. Inspect the recorded rejection first. The overshooting word-count retry was approved. A partial-object salvage policy was not. If a new policy is desirable, present precisely which valid material would be retained and how the report would show incomplete coverage. Never reclassify a failed step as done to make the dashboard green.
4. Build the counterexample without models. Save a synthetic object containing two valid moments and one bad line. Exercise the actual validator. Ask what the user should see if only two can survive. That decision comes before writing a new retry path.
5. The smallest later paid experiment, if approved, is a single failing role with the same input fingerprint and a bounded attempt count. Compare the original failure and the new behavior. Preserve both. A full job is justified only if the change affects later interactions across speakers or rounds.

## The distinction between an instruction and an enforcement mechanism

The character prompt still has an early instruction allowing three sentences and a later block limiting replies to two. The latter explicitly wins. This is a candidate source of confusion for a Cast speaker, not an explanation of three Avatar failures. The Avatar has its own prompt. Do not edit both at once and claim a causal finding. The cutter itself can be wrong. It splits after punctuation followed by whitespace and a capital, or at the end. `Dr. Lee can start. Can Tom review?` can look like three sentences. `No. 14 September stays fixed. Can Tom review?` may hide a boundary before a numeral. The logs count decisions by this algorithm, not grammatical facts about English.

Build a small challenge set for the cutter: abbreviations, decimals, initials, ellipses, a quoted question, a sentence starting with a number, missing final punctuation, apostrophes and two names. Write the human boundary positions before measuring. Track false cuts separately from extra speech. A better split can change who speaks next because a question may survive or disappear. Always run the speaker test after changing the cutter. Do not reconstruct discarded wording from a saved, already shortened transcript.

## A concrete speaker-order defect to isolate

In `engine/conversation.py`, within one question, the production function walks the public cast and remembers the last person whose first name occurs anywhere. With cast order Dana then Tom, the sentence “Tom, what about Dana?” therefore selects Tom. The literal amendment says the last name in the question, Dana. Reverse the cast list without changing a word: the old answer can flip. `bench.last_named` is the comparison implementation for a single already segmented question. It walks matches by text position and refuses ambiguous identical first names. It does not change production.

Decide with Nir whether the intention is literally the last name or the person being addressed. Those are different for that example. Until a change is approved the literal amendment is the test oracle. For multiple sentences, retain the last named question, not a later unaddressed statement. For a person whose name is a substring of another word, require word boundaries. For two people with the same first name report the ambiguity during sheet setup. A stage direction should follow the final speaker. If an override replaced Marcus with Priya, do not send her a private instruction written for Marcus. Use a neutral direction about answering the public question until a consistent one is available. This last rule is an integration proposal, not a claim that the current picker implements it.

## Knowledge boundaries, not just file boundaries

`bench.scope` positively selects public identity and spoken lines. The other person's hidden plan must not survive in a nested field or an incidental direction. A useful synthetic test gives each private sheet a different unusual word. Build one prompt per speaker. Its own word may occur; every other private word must be absent. Then put one of the words into public dialogue. It may now occur in the dialogue, not in a private direction. This separates a genuine leak from information legitimately learned in the room. A vocabulary check by itself cannot catch paraphrased leakage; inspect an assembled synthetic prompt too.

Keep four origins distinct on the editor's desk: material submitted by the user, a person's inferred motive, an assertion someone made in a simulation, and advice proposed by the Coach. “Marcus said expenses doubled” does not establish that they did. The sample says overtime doubled, not its dollar cost. An answer can use a figure from speech to challenge it; it cannot silently convert the figure into an admitted fact. In m0044 any precise revenue loss requires separate evidence. A short falsehood is still a failure.

## Review instruction for the architect

Use as a local review method on the approved excerpt. Do not append a new block to a capped handoff.

    For each selected turning point, quote the smallest phrase that changes the decision. Name the fact available to Alex at that point. Distinguish a demand, a threat, a concession and a decision. Identify any fact the proposed answer could only know from a private sheet. Write a single speakable replacement when necessary. Point to the earliest responsible stage, not every downstream symptom. If the evidence cannot distinguish bad generation from a bad cut, say exactly what observation would settle it. Do not issue a numeric grade.

## When is the second round better?

Different variations are not a controlled trial. Pair decisions, not endings. In each round find a demand for a guarantee without supporting data. Identify whether Alex refused, who would check the missing fact, whether he gave a decision date, and what happened next. Then find an example where an earlier internal meeting was confused with delivery. Look for a lesson that changed the action, not a repeated phrase from the Coach. If only one round contains the problem, mark it unpaired. If the report ends at maximum turns, don't claim the room reached agreement. A meaningful result might be “He stopped conceding unverified savings; the second run still never settled who owned the decision.”
