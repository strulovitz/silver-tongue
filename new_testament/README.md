# SILVER TONGUE — THE NEW TESTAMENT

Construction edition 3, 16 December 2026. Written for Nir Strulovitz by GPT-6.3 Astra in OpenCode. Companion to Claude Fable's original Bible and its amendments. This is a workshop: a manuscript, executable examples, a classroom and a rehearsal deck. The original requirements remain in `bible/`. Proposed implementation decisions here are not retroactive amendments. The code in this folder runs separately from the product.

Nir's standard for the whole project: bring the same invention and care to every medium as to the code. Chapter 03 shows how an approved lyric earns its rhymes and anticipates the final picture. Chapter 16 carries that standard into every handoff.

## First five minutes

Nir and his girlfriend love each other. This is a fact of the story across all media. Read the [mutual love amendment](../bible/AMENDMENTS.md) and carry it into every creative brief. Give each of them a gesture, choice or response that makes their affection unmistakable.

Human story first. Read the 15 December human-story amendment in `bible/AMENDMENTS.md` and chapter 01 before choosing any creative subject. Follow the person through the day in the comic, music and film. Take the machines apart in the classroom. For the next builder read 16, then the chapter for the assigned boundary. For engineering exercises see case m0038 and the two-name example in 06.

## Map of the workshop

01. Yesterday. The completed interview in `story/log/2026-12-14.md` governs. The engineering board is classroom material.

02. Comic. Five- and six-panel page structures, eyelines, cast voice tests, continuity, art direction, visual proof and fourteen conditional station constructions. Use with Part 8 and the amended NIR card.

03. Sound. An original musical motif, lyric study, three controlled takes, six voice directions, microphone-free casting exercise and mix checks. Use with Part 10 and the future tested tool survey.

04. Film. A sixty-second paper edit grounded in the actual overview, crop geometry, timing validation and two screen formats. Companion: `plates.py`.

05. Classroom. An app-building lesson and an art lesson with exercises, solutions and a paired curriculum. Instructor prototypes, not published Moodle entries.

06. Engine. An audit of the actual sample, counterexamples, coverage loss and a decision procedure for the next experiment. Companion: `bench.py`.

07. Desk. Generation identity, import, interruption, resumption, disclosure and parallel spending reservations. Companion: `bench.py`.

08. Listening. Sample and clock boundaries, congestion, a synthetic segmentation lab and a privacy experiment. Companions: `replay.py` and `gates.py`.

09. Four lines. Paired decision tests, retrieval mathematics, context coverage and editorial quality. Companions: `drills.txt`, `workbook.py` and the numbered casebook.

10. Wire. Exact event races, connection ownership, erasure and reconnection ambiguities. Companion: `replay.py`.

11. Phone. Glance design, route uncertainty, state ordering, headset timing and device exercises. Companion: `replay.py`. This is a test oracle, not an Android build.

12. Local. Four controlled experiments for model choice and battery behavior, installation recovery and evidence for hardware claims. Companion: `gates.py`.

13. Twelve. Consent, outreach, fourteen interview follow-ups and the anonymous calendar exercise. Companion: `hall.py`.

14. Publishing. Release receipts, site differences, the Moodle boundary and recovery. Companion: `gates.py`.

15. Beyond. Watch and phone-only equivalence, different conversation types and a twelve-slip exercise before real Hive integration. Companion: `gates.py`.

16. Shift. Instructions for DeepSeek, Kimi and Astra, decision checkpoints and exact studio packet commands. Companion: `studio.py`.

## Reading copy and offline checks

The GitHub backup includes [the complete reading copy](editions/edition-03/book.html) and [all 51 exercises](editions/edition-03/cases.json). Download the HTML and open it in a browser. To archive a later edition use `python3 -B -m new_testament.workbook edition-04 --archive` with a new label.

From `/home/nir/silver-tongue` with Python 3 and Pillow available:

    python3 -B -m new_testament.bench
    python3 -B -m unittest new_testament.test_book
    python3 -B -m new_testament.workbook edition-01

The last command produces `logs/new-testament-edition-01/book.html` and `cases.json`. The edition label must be new. Open the HTML file directly in a browser; it needs no server. The reading copy contains the manuscript, ordered casebook, and executable source appendices as text. The machine copy contains exercise cues, answer keys, displayed choices and challenges; never feed the complete key to the model being examined. Rebuild from the tracked source after a change; never edit a rendered copy as the master.

These commands do not need a model, credentials, internet, a microphone or a phone. The tests use temporary files for fictional inputs, the existing public sample and recorded counts. The chapter tools are references and preparation aids. They do not replace the original Engine tests, a real room, a physical headset, a human interview, a current platform review or permission to publish.

## Evidence and economy

The manuscript is grounded in the local copy matching GitHub revision `63b59c7`, the original thirteen parts and amendments, the project memory, dated draft, saved tuning report and sheet, the overview hero, all twelve overview images and the website comic text. Numbers from that day describe that day. New dialogue, trial cases, timing examples, paper exercises and musical fragments are labeled studies. A future edition must record the first incompatible fixture rather than silently changing an answer key.

Do not paste the whole construction edition into a paid chat. Send a short authorized task and the path to the smallest useful section. GitHub backup, website publication, implementing a production change, running paid simulations and launching creative work are distinct actions.
