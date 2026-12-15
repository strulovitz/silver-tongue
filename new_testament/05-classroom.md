# 05. Teach the mistake, not the menu

Nir's Moodle reference is How Do They Do It? Follow a thing through the workshop. In the art course, show how an observation becomes a picture and let the student change the framing. In the app course, show the input, the machine's work, the human correction and the evidence it helped. Teach a method that outlasts this model. Neither demonstration dictates the day's human story.

Two classroom prototypes for the same real day. These are authoring material for review, not a published lesson, not quotations from Nir, and not substitutes for the episode and its approved side-dish answer. Each student leaves with an object somebody else can inspect. The code course should work with pencil and paper. An art student should be able to learn composition without renting a GPU.

## Category 6, building the app. The perfect transcript that failed

**Opening on the board.** A machine is asked to give at most two sentences. There are thirty turns in a rehearsal. Every saved turn has at most two sentences. Has the machine learned to follow the instruction?

Give the class twenty seconds. Do not reveal that the transcript is edited. Ask the learner to write one sentence explaining what evidence would change their answer. Collect the prediction before showing the machinery. The essential lesson is to locate where a measurement was taken.

**Demonstration.** Write this invented classroom line on three strips, not as a quote from the recorded run:

    The deadline is fixed.
    I can review the work today.
    I cannot promise the full scope.

Put the first two strips under a camera, the third behind the desk. The class sees compliance. A manager might hear a promise where none was intended. Turn the third strip over. What was lost? It was a condition, not decoration. Give another student three strips with the refusal first. The same editor can have different consequences.

**Real evidence.** Open the per-speaker counts in `events/sample-meeting/TUNING-REPORT.txt`. In r2_v3 Alex had three turns cut in twelve. Three in twelve is one in four. A strict target of less than one in five is not met. But Priya's one in two is a smaller sample, not proof that her model is generally worse. Keep the raw denominators on the board. The edited transcript and the cut-rate test measure different properties. Eight completed runs and a failed quality check are compatible.

**Student lab.** The editor accepts two sentences. For five raw turns with sentence counts 2, 1, 4, 2, 2, write the saved lengths, the number of affected turns and the number of discarded sentences. Decide whether the strict target passes. Then add a sixth compliant turn. Without changing the failed example, explain why the verdict changed. Finally, identify a thing that neither count could detect.

**Answer key.** The saved lengths are 2, 1, 2, 2, 2. One turn was affected, two sentences discarded. One in five is equal to the boundary and fails. One in six passes. The counts cannot tell whether the discarded text was a redundant greeting or a crucial refusal. They also cannot identify an invented fact in a retained sentence. A test can be useful without answering all questions.

**Independent check.** Run the offline boundary examples in `new_testament/test_book.py`. Have the student describe why counting the final transcript cannot reproduce the raw cut flags. Ask where to add a counter if they were the developer. Correct answer: at the decision to cut, before the discarded portion disappears, not when the report is printed. This observation can be recorded without storing private speech.

**What I believe today.** Preserve the learner's original answer and date. For the public author's box use only approved words from the log. Do not pretend that an after-the-fact insight was a prediction.

**What actually happened.** The saved dialogue met the two-sentence limit. The stricter intervention check failed in four runs. No claim about what the actual missing words said follows from the counters. A later change belongs in a new dated block.

**Transfer exercise.** A thermostat says the office was always 22 degrees. How often did the heater run? What second measurement would you ask for? A learner who can transfer the distinction has understood the system better than one who memorized a command.

## Category 5, making the art. Let the background deliver the punchline

**Opening.** Show overview panel 3 with all dialogue covered. Ask: which assistant works? Which one cannot enter? Name the marks that prove it. If the first answer is “the person in the middle looks happier,” ask what makes him happier. Trace the warm signal from the briefcase to his ear and the threads bouncing on the roof. This is a demonstration drawn as a joke.

**Second look.** Compare the amber eye in the bag with the little circle of light on the rooftop in panel 5. The object is recognizable after a drastic change of scale. In panel 7 a medieval room and a modern room have the same geometry. In panel 11 the biggest object is farthest from the reader and the smallest is the only one we can touch. The artist has turned three abstractions into relationships a finger can trace.

**Hands-on exercise.** Draw three boxes. No dialogue. In box one a bell hangs above a closed door. In box two a string from one side cannot get through, while a second string already inside reaches the bell. In box three let someone on the outside discover the problem. Use only one warm color. Make a second draft moving the warm color to the other string. Ask a stranger which system they trusted and where their eyes went first. Do not explain until after the answer.

**Critique.** If nobody understands, change only the path of the string, not the caption. If everybody understands but nobody is surprised, hide the person outside until the last frame. If the bell is confused with a lamp, change its silhouette. Those are three different repairs. Record the before and after thumbnail and the exact response received. Never invent a favorable viewer reaction.

**Computer lab.** Make a page with three horizontal bands separated by white gutters. Give the top band one panel, the next two each a pair. Write the layout as `[1,2,2]`. Predict the reading order. Use the local crop exercise in part 04 and compare the returned rectangles. Now let a black balloon tail cross the full gutter. If the script refuses the layout, explain why that is better than putting the wrong mouth into a voice shot. Restore the white strip or supply explicit rectangles. A cropper is also a design constraint.

**Answer key.** A successful first draft lets a viewer trace both paths without text. The repeated warm accent should indicate the path that works; recoloring is a controlled comparison, not proof that all cultures read a color identically. Good ordering is left to right inside each band, then top to bottom. A broken gutter makes a continuous white-strip method unreliable. Never claim the class performed the test until it did.

**Assignment.** Bring two silent versions, one sentence reporting what changed, one observation from a viewer, and a single proposed shot that does not need generated movement. An expensive image is not a substitute for the second version. The lesson on the actual production tool must wait for a tested example from that tool.

## Curriculum spine, unlocked by evidence

Each line is a future pair of labs. The left-hand problem belongs to the app course, the right-hand problem to the art course. Their shared artifact is the gate. Do not publish an empty week because the calendar says to.

1. Cut versus comply; stage a hidden consequence. Bring the before/after counts and a silent thumbnail.
2. Restart in the middle of a job; cut on action. Bring the last completed turn and two edits with different seams. Can a peer spot the duplication?
3. Same sentence, different intent; same face, different eyeline. Bring a pair where context reverses the correct answer.
4. Lose a connection and recover; hold a shot through silence. Bring an ordered event trace and a storyboard with the same missing interval.
5. What stays on a device; what stays outside a frame. Redact a synthetic event for an export and crop a shot without losing its meaning. List the discarded context.
6. Power budget; musical economy. Compare actual minutes of two controlled runs and what two notes can communicate without the rest of the arrangement.
7. Installation by a stranger; seeing a page for the first time. Observe where the viewer hesitates without explaining. Write the first unclear word down exactly.
8. Twelve independent runs; a chorus assembled from independent rooms. Identify what has to be shared in advance and what each participant can decide alone.

## Moodle adapter contract

Stage lesson source as structured text: stable course slug, category number, immutable lesson slug, public title, source episode and exact take, objective, exercise, solution, evidence path, allowed media, belief with date, outcomes with dates and an approval reference. Keep educator notes separate. The answer belongs after an explicit “Try this first” break, not inside an inaccessible disclosure widget. Use plain English, meaningful alt text and a transcript for speech. Do not publish the private notes packaged with the instructor's working copy.

On the serving PC, inspect the actual Moodle scripts and their current course/module identifiers. Use a stable ID, not a translated display title, to locate an existing lesson. First run in a private staging course: plan creates, updates and identical entries. Stop on duplicate IDs. Store a content hash excluding timestamps. Apply only the approved difference. Repeat the plan: zero changes is the success condition. Read the page as a learner, not the administrator. Test the media from the other PC's clean export before calling it portable. The lesson is not live because a PHP script exited successfully.
