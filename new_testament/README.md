# SILVER TONGUE — THE NEW TESTAMENT

Construction edition 1, 15 December 2026. Written for Nir Strulovitz by GPT-6.3 Astra in OpenCode. Companion to Claude Fable's original Bible and its amendments. This is a workshop: a manuscript, executable examples, a classroom and a rehearsal deck. The original requirements remain in `bible/`. Proposed implementation decisions here are not retroactive amendments. The code in this folder runs separately from the product.

## First five minutes

For the unfinished day, begin with 01. For the next builder read 16, then the chapter for the assigned boundary. For the shortest demonstration of why the app is difficult, go to case m0038, read only the first question, answer it, then read the changed one. For a problem that cannot be fixed with a better prompt, see the two-name example in 06. For a way to make a comic and two lessons from a single engineering failure, combine 01, 02 and 05.

## Map of the workshop

01. Yesterday. The evidence board for 14 December, three possible dramatic constructions and the unanswered interview. Use with Bible 8.9 and `story/log/2026-12-14.md`.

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

The GitHub backup includes [the complete reading copy](editions/edition-01/book.html) and [all 51 exercises](editions/edition-01/cases.json). Download the HTML and open it in a browser. To archive a later edition use `python3 -B -m new_testament.workbook edition-02 --archive` with a new label.

From `/home/nir/silver-tongue` with Python 3 and Pillow available:

    python3 -B -m new_testament.bench
    python3 -B -m unittest new_testament.test_book
    python3 -B -m new_testament.workbook edition-01

The last command produces `logs/new-testament-edition-01/book.html` and `cases.json`. The edition label must be new. Open the HTML file directly in a browser; it needs no server. The reading copy contains the manuscript, ordered casebook, and executable source appendices as text. The machine copy contains exercise cues, answer keys, displayed choices and challenges; never feed the complete key to the model being examined. Rebuild from the tracked source after a change; never edit a rendered copy as the master.

These commands do not need a model, credentials, internet, a microphone or a phone. The tests use temporary files for fictional inputs, the existing public sample and recorded counts. The chapter tools are references and preparation aids. They do not replace the original Engine tests, a real room, a physical headset, a human interview, a current platform review or permission to publish.

## Evidence and economy

The manuscript is grounded in the local copy matching GitHub revision `63b59c7`, the original thirteen parts and amendments, the project memory, dated draft, saved tuning report and sheet, the overview hero, all twelve overview images and the website comic text. Numbers from that day describe that day. New dialogue, trial cases, timing examples, paper exercises and musical fragments are labeled studies. A future edition must record the first incompatible fixture rather than silently changing an answer key.

Do not paste the whole construction edition into a paid chat. Send a short authorized task and the path to the smallest useful section. GitHub backup, website publication, implementing a production change, running paid simulations and launching creative work are distinct actions.
