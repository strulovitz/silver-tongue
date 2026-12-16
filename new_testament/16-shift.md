# 16. The foreman's book: finish a day and hand it over cheaply

Every creative handoff must say: Nir and his girlfriend love each other. Name how each shows it in the scene. Check the standalone prompt too: the next artist may never see the script.

Carry Nir's whole-project craft standard across shifts. Give the next writer the human detail, the intended effect, the correction that must survive, and the test for a good result. In a comic, cover the words and follow the eyes. In film, watch the cut muted. In a lesson, try the exercise without its answer. In an interface, try the decision with one glance. For songs use the paired-rhyme and meaning pass in 03 before recording. If the chosen detail could be replaced with anything and the piece would still work, look for a more revealing one.

Every creative shift starts with the human-story amendment and the interview. Pass on what the person wanted, the choice they made and what remains uncertain. If a newer AI solving the bug would erase the whole story, stop and reconsider. Give the machinery its own close-up in Moodle.

## The unit of work is a result someone else can inspect

“Work on audio” can consume an entire day with nothing to hold. “Given these speech flags, return the four expected intervals and explain the forced cut” has an end. “Improve the comic” is open-ended. “Make a five-panel thumbnail from one reviewed incident; show what changes in each panel with all lettering hidden” is a deliverable. Scope the assignment before choosing the model. Put the most expensive attention where a decision changes many downstream actions. Route repetition after the design is explicit.

Nir selects the model manually. No script here delegates, sends a prompt or switches an account. A change of builder in OpenCode does not change the Stage manager, Cast, Coach or other Engine settings. The active written amendment appoints Astra as architect and DeepSeek as builder. Nir's December 15 instruction makes Kimi available for bounded assignments that require interpretation. Use the below as the working instruction for that arrangement. The approved Bible and amendments remain controlling for the product.

## Copyable builder instruction

    DeepSeek V4.1 Flash 1017, you are the builder. Work only on Nir's currently approved ticket. Use the named source, exact contract and fixture. Do the mechanical implementation and run the named checks locally. Preserve approved wording and private material. Do not invent a design change, alter production prompts, buy another run, publish or push. If the check fails, reduce it to the smallest example. Return the changed paths, check results and one unresolved point in plain English. If the remaining question is interpretation of existing rules, tell Nir: “Please switch to Kimi K3.1 Pro.” If a design decision, creative choice, new spending or conflict between requirements is needed, stop and tell Nir: “Please switch back to Astra.” Do not repeat the whole conversation.

## Copyable integration instruction

    Kimi K3.1 Pro, resolve the one named integration question against the approved contract. Identify the first boundary where actual behavior differs from expected behavior. Use the smallest local fixture. If the contract already determines the repair and the ticket permits it, apply that repair and verify the boundary on both sides. Hand mechanical remainder to DeepSeek through Nir. If there are two plausible product behaviors, an architectural tradeoff, an artistic decision or a new charge, stop. Say “Please switch back to Astra” and give the evidence, consequence and one precise question. Do not redesign the product or change paid model allocation.

## Return to the architect

    Astra, decision needed. Approved goal: [one sentence]. Evidence: [path and exact observation]. Contract: [section and the disputed clause only]. Failed example: [one input, expected, actual]. What is reversible: [one sentence]. Cost if repeated: [measured amount, or unknown]. Decide the narrow question and give the next builder the acceptance check. Do not rerun the original job to rediscover the problem.

These are worker instructions, not invitations to paste the whole book into a new chat. Follow the existing size limits for formal handoffs. A clean chat can save a large carried history; point it at the smallest authorized work packet. The morning builder reading and a formal handoff are different operations. Do not keep reinserting the same reference material every time a short test fails. The old brief still names Fable. It is frozen text under Rule E; tell the receiving model outside the quoted historical text that the later role amendment controls. A permanent wording replacement would need a decision.

## What goes on a ticket

    Ticket and owner:
    Approved action and its stopping point:
    Inputs and immutable reference revision:
    One expected example and one forbidden outcome:
    Output path, command to check, observable pass condition:
    External calls allowed and maximum spend:
    What requires returning to Nir:
    End receipt: actual, evidence, next unresolved question.

The last line is completed after the work. Blank permission means no permission. Keep the receipt in the existing session record only when authorized. If a tool fails, capture the exact diagnostic once and the minimal surrounding context. Do not paste a full build log into an architect handoff. A 500-line repetition of one warning is one observation with a count. A single unexpected line in the middle may be the whole answer.

## A proposed first shift, not a started job

Creative desk: resume the 14 December interview at question 1. Ask Nir what he hoped to accomplish that day. Keep the known engineering record beside the answers. Have Nir choose what may appear. Select one spine from part 01 based on the actual answers. Do not equate a decision to reduce spending with permission to publish his private circumstances. Choose a station based on the incident, not the date. The next daily episode follows the overview; preserve it as a distinct work. Record pending media separately so a slow tool does not block the page.

Engineering desk: first demonstrate what already exists. `python3 -B -m new_testament.bench` should return the four measured failures, coverage of the 51 moments and the two different IDs. Read the last-name counterexample in part 06. If Nir wants that fixed, give the builder a failing test with names in both orders before changing production. Verify no stale direction travels to a substitute speaker. There is no reason for another full paid job merely to check string positions.

When A3 is approved, an inexpensive first ticket is to port the frame cases from `test_book.py` to the future listener adapter. Give the builder synthetic block boundaries, expected intervals, the forced-cut case and the EOF versus End rule. No paid generation is needed to settle the adapter. A second ticket can feed synthetic writer results out of order and prove that a stale result never reaches the display. These fixtures are scaffolding; the real recognition, model, transport and room tests remain separate gates.

## The daily studio tool

From the repository root, `python3 -B -m new_testament.studio sources 2026-12-14` lists numbered builder lines for that date and the public facts for editorial selection. It does not send them anywhere. Select relevant lines rather than the last ten of an unrelated session. Review each for private information and relevance. Use approved public extracts only. For the next step create an instruction file outside the tracked manuscript. Shape example, not an approved selection:

    {"take":"episode-002-brief-a","day":"2026-12-14","episode":2,"station":2,
     "builder":[1],"fact_ids":[1],"extra":[],"pages":1}

Run `python3 -B -m new_testament.studio comic instruction.json` after approval and the interview. The current unfinished interview must stop the build. The compiler reads the script of the immediately preceding episode. The special overview has no compact daily script: for episode 002 it uses the closing scene only and explicitly labels the exception. Review that editorial choice before use. A later episode requires the actual preceding `script.txt`; do not quietly fall back to the overview. Confirm `story/so-far.md` is current. The compiler cannot tell whether an editor has updated a stale paragraph. Extra characters need a quoted frozen card in the original format. Handle special non-card voices by manual editorial review. Never write a fake card to evade a stop.

The output is an exclusive local take under `logs/studio/`. A second invocation with the same take name must fail rather than replace the first. Review the byte content and reported characters before Nir sends anything. If over budget, remove irrelevant selected source lines, not half a quotation. If the required material alone is too large, stop for a decision. The daily packet remains bound by 12,000 characters, the optional same-chat follow-up by 5,000, and an allowed architect packet by 30,000. Token counts are estimates. Images and carried chat context are additional costs.

To check a returned daily answer, point a new instruction at its exact file and list the visible cast for each page. Example:

    {"take":"episode-002-answer-a","answer":"returned-answer.md","casts":[["NIR","Q4","SEEKER","THE ARCHITECT"]]}

`python3 -B -m new_testament.studio archive instruction.json` preserves the original bytes before parsing. A failure leaves the evidence in the take. The parser requires ordered marker lines, a fenced prompt per page, exact recognized cards and style, and limits on the recap, post and notes. It cannot check the truth of a quotation, a tail direction or how many words the image model actually drew. Count balloons and panels against the original yourself. Only after review copy the accepted materials to a new canonical episode folder and update the recap deliberately. Do not put an unpublished answer in a public GitHub commit under the mistaken impression that it is still private.

For a same-chat follow-up use `python3 -B -m new_testament.studio side instruction.json`. For a Devlog-only rehearsal the shape is `{"take":"devlog-a","requests":["DEVLOG"],"notes":[],"tools":{}}`. Each previous episode's notes are a three-line string. A song, film, voice or art lesson requires the relevant exact tested survey extract under the matching section name in `tools`. A missing survey means stop, not improvisation. The generic follow-up lists available sections, but only requested sections are to be written. After receipt, preserve it verbatim. No generation program is started by the compiler.

## Close the room

Record technical evidence first, then the approved story state, then the one next action in each lane. Confirm that billable work has stopped by inspection before saying so. Note any ticket with uncertain cost. Record a skipped check as skipped. A planned test, passing paper oracle, passing device test and a result verified by another person are four different levels of evidence. Keep those distinctions in every handoff. The whole point of this room is that tomorrow's builder can begin with something stronger than yesterday's confidence.
