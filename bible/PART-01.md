# SILVER TONGUE - THE BIBLE
# PART 1 OF 12 - THE ENGINE (THE SIMULATIONS)

## 1.1 Purpose

The Engine is the crystal ball of one conversation. From what our guy tells it, it builds the people in the room, plays the conversation several times with variations, lets a Coach learn from each run, plays again with the lessons, and packs everything useful into one file: the Cheat Sheet. Robots are trained mostly in simulation before they touch the real world; our guy is too.

Run it with:  python -m engine.simulate <event-id>
Report with:  python -m engine.report <event-id>

## 1.2 What goes in

    events/<id>/input/event.json    {"title": "", "tone_set": "meeting"}
    events/<id>/input/goal.txt      what our guy wants from this conversation, in his words
    events/<id>/input/people.txt    who will be there and whatever he knows about each
    events/<id>/input/sources/      any text files: emails, documents, notes, pasted profiles

Create events/sample-meeting with this content, for all tests:
event.json: {"title": "Thursday budget review", "tone_set": "meeting"}
goal.txt: "Thursday budget review. I am Alex, a team lead. I want approval to hire two engineers and I do not want my project date moved earlier."
people.txt: "Dana, my director, under pressure from above to cut costs. Marcus, finance, counts every dollar and dislikes my team. Priya, a peer team lead, wants the same headcount for her team. Tom, a senior engineer on my team, is honest to a fault."
sources/status.txt: "Project Falcon is three weeks behind because a vendor delivered the API late. Two engineers left in March. Overtime has doubled since April. The customer demo is fixed for 14 September."

## 1.3 Settings (config/settings.example.env, the Engine's lines)

    LLM_BASE_URL=https://openrouter.ai/api/v1
    LLM_API_KEY=
    THINKING_STYLE=openrouter
    MODEL_DIRECTOR=
    MODEL_STAGE=
    MODEL_AVATAR=
    MODEL_COACH=
    MODELS_CAST=
    THINKING_COACH=on
    THINKING_DIRECTOR=on
    THINKING_STAGE=off
    THINKING_AVATAR=off
    THINKING_CAST=off
    ROUNDS=2
    RUNS_PER_ROUND=4
    MIN_TURNS=12
    MAX_TURNS=30
    GAP_COUNT=30
    LIVE_MAX_MOMENTS=100
    PARALLEL_RUNS=3
    TEMPERATURE_CAST=0.9
    TEMPERATURE_OTHER=0.6
    MAX_TOKENS_THINKING=30000
    MAX_TOKENS_PLAIN=4000
    LLM_TIMEOUT_SECONDS=300
    LLM_MAX_RETRIES=3
    MAX_TOTAL_CALLS=1500

MODELS_CAST is a comma-separated list. Persons are given models from it in turn, so different people are played by different models.
Any role may be sent to another server with <ROLE>_BASE_URL and <ROLE>_API_KEY, for example COACH_BASE_URL.
The builder fills the model lines by reading the live list at https://openrouter.ai/api/v1/models and choosing, with Nir, from DeepSeek and the Chinese mid-range models he names. Never invent a model slug.

## 1.4 What to copy from Crystal Balls, and what to change

Copy only these from crystal-balls common.py into engine/common.py: load_settings, load_json, save_json, log, fill_prompt, _extract_json, _chat_completion, llm_json, llm_ping. Keep the MIT notice. Leave everything else behind.
Changes:
a. llm_json takes a role name (DIRECTOR, STAGE, AVATAR, COACH, CAST) and an optional explicit model, and reads that role's model, temperature, thinking and token limit. Drop the round and country arguments. The seed is a hash of event id, step name and attempt.
b. The system message is fixed: "You are part of Silver Tongue, a system that prepares one person for one real conversation. Do the task exactly. Return one JSON object and nothing else: no Markdown, no commentary. Write natural spoken English."
c. Thinking switch, in one function. Style "ollama": send reasoning_effort "none" when off. Style "openrouter": use OpenRouter's reasoning parameter; read its current documentation for the exact field. Verify with llm_ping per role and print whether reasoning text came back. A thinking role always uses MAX_TOKENS_THINKING, because thinking can eat the whole budget and leave no JSON.
d. HTTP 429: wait and retry without using up an attempt.
e. Refusal fallback: if a cast model fails all retries for a person, switch that person to the next model in MODELS_CAST and log it.
f. Count every call and its tokens. Stop cleanly at MAX_TOTAL_CALLS, saving everything. Print the totals at the end.

## 1.5 The steps (engine/simulate.py)

One status entry per step in events/<id>/work/status.json: "done", "failed" or absent. Save after every step. On start, skip what is done.

    0  digest            Director   only if the sources exceed the Director's context: condense each file into notes relevant to the goal
    1  sheets            Director   -> work/sheets.json
    2  variations_r1     Director   -> work/variations_r1.json
    3  run_r1_vK         Stage manager, Cast, Avatar -> work/runs/r1_vK.json   (one per variation, in parallel)
    4  coach_r1_vK       Coach      -> work/coach/r1_vK.json
    5  variations_r2     Director, shown what the Coach learned
    6  run_r2_vK and coach_r2_vK    the Avatar now plays with the lessons
       (repeat 5 and 6 for every round up to ROUNDS)
    7  moments_rN_vK     Coach      -> work/moments/rN_vK.json   (one per run)
    8  gaps              Coach      -> work/moments/gaps.json
    9  merge             Coach      -> work/merge.json   (final lessons, live brief)
    10 forecast          Coach      -> work/forecast.json
    11 last_resort       Coach      -> work/last_resort.json
    12 pack              Python only -> cheatsheet.json

status.json also holds "progress": a list of short plain lines ("Round 1, run 3: turn 14 of 30"), which the Desk shows.

## 1.6 How one run is played

For turn 1 to MAX_TURNS:
1. Call the Stage manager. It returns who speaks next and a one-sentence direction.
2. Python enforces: next must be a known id or OUR_GUY; nobody speaks twice in a row; if OUR_GUY has not spoken in the last 3 turns, next is OUR_GUY; "end" is ignored before MIN_TURNS.
3. Call that speaker: a Cast model for a person, the Avatar for OUR_GUY. It returns its spoken words only.
4. Append {"n", "speaker", "name", "direction", "says"} to the run file and save.

Who sees what:
A person sees its own sheet, the setting, the names and roles of the others, its own mood and plan from the variation, and the transcript. It never sees what others hide.
The Avatar sees our guy's sheet and the lessons. It never sees the hidden parts.
The Stage manager sees the public cast and the whole variation.
The Coach sees everything.

Python rejects a spoken line that is empty, longer than 60 words, or contains another name followed by a colon.
Transcript text form inside prompts: one line per turn, "[n] Name: words".
A run file: {"round", "variation_index", "variation": {...}, "cast": {"p1": "model"}, "turns": [...], "ended": "natural or max_turns"}.

## 1.7 The prompts (prompts/*.txt, placeholders in double braces)

sheets.txt
    OUR GUY'S GOAL:
    {{GOAL}}
    WHAT HE TOLD US ABOUT THE PEOPLE:
    {{PEOPLE}}
    SOURCE MATERIAL:
    {{SOURCES}}
    You are the Director of a simulation of this conversation. Build the cast. Be realistic, not kind: real people want things for themselves, hide things, and did not come to help our guy. Where the material is silent, infer what is most probable from the role and the situation.
    Return this JSON object:
    {"setting": {"title": "", "where_when": "", "at_stake": "", "likely_agenda": [""]},
     "our_guy": {"name": "", "role": "", "interest": "what truly serves him, beyond the stated goal", "must_get": [""], "must_avoid": [""], "strengths": [""], "weak_spots": [""], "facts": ["short facts from the sources he can use aloud"]},
     "persons": [{"id": "p1", "name": "", "role": "", "wants": "", "hides": "", "style": "how this person talks: length, vocabulary, habits", "attitude_to_our_guy": "", "pressure_points": [""], "likely_moves": [""], "sample_phrases": ["three sentences this person would really say"]}]}

variations.txt
    THE SHEETS:
    {{SHEETS}}
    EARLIER ROUNDS AND WHAT THE COACH LEARNED (empty in round 1):
    {{EARLIER}}
    Write {{COUNT}} variations of how this conversation could go. In round 1 the first is the most probable course and the others are different kinds of trouble that fit these people: hostility, a surprise, a change of subject, an alliance against him, pressure to decide on the spot. In later rounds, write new variations that test the Coach's lessons and go where earlier rounds did not. Each must differ in what happens, not in wording.
    Return: {"variations": [{"title": "", "twist": "what is different this time", "opening": "how it starts and who starts it", "moods": [{"id": "p1", "mood": "", "secret_plan": "what this person intends to do in this variation"}], "trouble": "the hard moment that should arrive for our guy"}]}

stage.txt
    PEOPLE (ids, names, roles): {{PUBLIC_CAST}}
    Our guy is OUR_GUY ({{OUR_GUY_NAME}}).
    THIS VARIATION: {{VARIATION}}
    THE CONVERSATION SO FAR:
    {{TRANSCRIPT}}
    You are the stage manager. Decide who speaks next. This simulation exists to test our guy: put him on the spot often, and let the trouble of this variation build step by step and then arrive. Say "end": true only when the conversation has reached its natural end.
    Return: {"next": "p2 or OUR_GUY", "direction": "one sentence: what this speaker is trying to do right now", "end": false}

character.txt
    You are playing {{NAME}}, {{ROLE}}, in a simulated conversation. Stay in character completely.
    YOUR PRIVATE SHEET (nobody else sees it): {{SHEET}}
    THE SETTING: {{SETTING}}
    YOUR MOOD AND PLAN TODAY: {{MOOD}}
    THE OTHERS PRESENT: {{PUBLIC_CAST}}
    THE CONVERSATION SO FAR:
    {{TRANSCRIPT}}
    WHAT YOU ARE TRYING TO DO RIGHT NOW: {{DIRECTION}}
    Speak now as {{NAME}}: one to three spoken sentences, in this person's own style. Go after what you want and protect what you hide. Do not help {{OUR_GUY_NAME}} unless it serves you. Real people interrupt, dodge, push, change the subject and ask awkward questions. No narration, no actions, no stage directions, never speak for anyone else.
    Return: {"says": ""}

avatar.txt
    You are playing {{OUR_GUY_NAME}} in a simulated conversation.
    YOUR SHEET: {{OUR_GUY_SHEET}}
    THE OTHERS PRESENT: {{PUBLIC_CAST}}
    LESSONS FROM EARLIER RUNS (follow them; empty in round 1):
    {{LESSONS}}
    THE CONVERSATION SO FAR:
    {{TRANSCRIPT}}
    Speak now as he really could: a normal person under pressure, at most two short spoken sentences, using only facts from the sheet. Serve his interest. No narration, never speak for anyone else.
    Return: {"says": ""}

coach.txt
    ALL SHEETS, INCLUDING WHAT EACH PERSON HIDES: {{SHEETS}}
    THE VARIATION THAT WAS PLAYED: {{VARIATION}}
    THE FULL RUN, WITH TURN NUMBERS:
    {{TRANSCRIPT}}
    You are the Coach. You see everything and you know how it ended. Judge only by our guy's real interest. Be blunt. Find where he lost ground, where he gained it, and what he was not ready for.
    Return: {"outcome": "how it ended for him, in three sentences", "turning_points": [{"turn": 7, "what_happened": "", "better": "what he should have said or done, and why"}], "lessons": ["plain advice he can follow next time, one or two sentences each, at most 6"], "surprises": ["what the others did that he was not ready for"]}

moments.txt
    ALL SHEETS: {{SHEETS}}
    THE LESSONS SO FAR: {{LESSONS}}
    THE FULL RUN, WITH TURN NUMBERS:
    {{TRANSCRIPT}}
    TURNS TO ANSWER: {{TURN_NUMBERS}}
    THE FOUR TONES: {{TONES}}
    You are the Coach, writing his lines. For each listed turn, write what our guy could say immediately after it, once in each tone. You know how this run went and what each person hides; use it. Every line: at most 14 words, sayable in one breath, in words he would use, specific to this event and its facts. Never generic. Then name the one tone that serves him best at that moment.
    Return: {"moments": [{"turn": 4, "situation": "one sentence: what is really going on here", "also_heard_as": ["two other ways a real person might say the same thing"], "lines": {"TONE_KEY": ""}, "best": "TONE_KEY"}]}

TURN_NUMBERS is every turn not spoken by OUR_GUY. If a run has more than 15 such turns, split it into two calls.

gaps.txt
    ALL SHEETS: {{SHEETS}}
    THE LESSONS: {{LESSONS}}
    EVERYTHING THE RUNS ALREADY COVERED (one line per cue):
    {{CUES}}
    THE FOUR TONES: {{TONES}}
    List up to {{GAP_COUNT}} things that could be said to our guy in the real conversation that no run covered. Every one must be really different from what is covered and from the others: a new wish, not new words.
    Cover two kinds. First the hardest ones for this event: the question he fears, the accusation, the trap, the offer he must not accept. Then the moves that come in almost any conversation, in the form they would take here: someone calls for a vote or a decision right now; someone wants to postpone everything; he is asked for a plain yes or no; he is asked for a number he does not have; someone answers for him or takes his credit; someone says he already agreed; a half offer; an unexpected good offer; a personal question; bad news that changes everything; someone defends him.
    Write the lines by the same rules: at most 14 words, sayable, specific, a direct reply.
    Return: {"moments": [{"cue": "the sentence someone says", "also_heard_as": ["", ""], "situation": "", "lines": {"TONE_KEY": ""}, "best": "TONE_KEY"}]}

merge.txt
    OUR GUY'S SHEET: {{OUR_GUY_SHEET}}
    THE PERSONS (public parts and how they behaved): {{PERSONS}}
    ALL COACH REPORTS: {{COACH_REPORTS}}
    Merge the lessons into at most 12, the strongest first, with no repeats. Then write the live brief: at most 250 words that the live model keeps in front of it during the real conversation. It must hold his real interest, what he must get, what he must avoid, the facts he can use, and how each person tends to behave.
    Return: {"lessons": [""], "live_brief": ""}

forecast.txt
    ALL SHEETS: {{SHEETS}}
    ALL COACH REPORTS, BY ROUND: {{COACH_REPORTS}}
    Forecast the real conversation for our guy to read the night before. Reason in writing: start from the people and what they want, extend along how the runs went, then correct for what surprised us, like an archer aiming the second arrow into the wind measured by the first. Give your confidence in words, name the surprises that are more likely than they look, and say what you would not bet on.
    Return: {"reasoning": "", "headline": "at most 12 words", "tldr": "two or three sentences", "forecast": "how it will probably go, by theme", "people": [{"id": "p1", "expect": "what this person will probably do and want from him"}], "do": ["three things"], "dont": ["three things"], "opening": "how he should open"}

last_resort.txt
    OUR GUY'S SHEET: {{OUR_GUY_SHEET}}
    THE FOUR TONES: {{TONES}}
    Write three lines per tone for the rare moment when nothing prepared fits. They buy him a few seconds honestly and keep him in the conversation, and they still belong to this event's subject. At most 12 words each.
    Return: {"last_resort": {"TONE_KEY": ["", "", ""]}}

## 1.8 Tones (config/tones.json)

Two sets ship. The event names one in event.json; the default is "meeting". More sets can be added as data.
meeting: SMART "shows he understands the matter"; FUNNY "light, never at another person's expense"; BOSS "pleases the most senior person present"; PEERS "makes his equals like him".
date: WITTY "quick and playful"; WARM "sincere and romantic"; COOL "relaxed and confident"; CURIOUS "shows real interest in her".

## 1.9 The Cheat Sheet (events/<id>/cheatsheet.json), assembled by engine/pack.py, never by a model

    {"schema_version": 1,
     "event": {"id": "", "title": "", "created_at": ""},
     "our_guy_name": "the name from the sheets, copied by pack.py",
     "tones": [{"key": "", "meaning": ""}],
     "live_brief": "",
     "lessons": [""],
     "forecast": {the forecast object without "reasoning"},
     "people": [{"id": "", "name": "", "role": "", "expect": ""}],
     "moments": [{"id": "m0001", "source": "r2_v3_t7 or gap", "cue": "", "also_heard_as": [""], "situation": "", "lines": {"TONE_KEY": ""}, "best": "TONE_KEY"}],
     "last_resort": {"TONE_KEY": [""]},
     "made_with": {"models": {}, "rounds": 0, "runs": 0, "calls": 0}}

For a moment that comes from a run, pack.py copies the cue from the run file by turn number. Never trust a model to quote.
pack.py drops a moment whose lines are missing or over the word limit, and drops exact duplicates.
The live model reads all the moments at once, so there is a limit: at most LIVE_MAX_MOMENTS (100). If there are more, pack.py keeps all the gaps, then the moments of the last round, then those of earlier rounds until the limit, and prints how many were left out.
also_heard_as stays in the file. It is used by test L4 only; the live model is not shown it.
The sheets with the "hides" fields stay in work/ and are never copied into the Cheat Sheet.

## 1.10 Validators (engine/validators.py)

Check only: required fields exist and are non-empty; tone keys match the chosen set; "best" is one of the tone keys; "next" is a known id; word limits, counted by Python; list lengths within the stated maximum. Reject with a plain reason so the retry can fix it.

## 1.11 Pitfalls

a. Agreeable ghosts. Left alone, models play polite people who give in at once, and such runs teach nothing. The sheets' "wants" and "hides", the variation's "secret_plan" and the stage direction exist to prevent this. If the report shows runs where everyone is helpful, the cure is in these prompts. Do not weaken them.
b. One voice for all. If every person sounds the same, check that MODELS_CAST really holds several models and that each person's "style" and "sample_phrases" reach its prompt.
c. Speeches. Lines must be short enough to say. Keep the word limits.
d. Thinking with a small token limit returns no JSON. See 1.4 c.
e. Parallel runs write separate files. Only the main thread writes status.json.
f. A person never receives another person's sheet. Prove it: write one fully assembled character prompt into the log at the start of each job.
g. Seeds or temperatures must differ between runs, or the runs repeat.
h. A commercial model may refuse to play an unpleasant person or a romantic scene. That is what the refusal fallback in 1.4 e is for.

i. Near twins. Four runs of one meeting produce many moments that ask the same thing in other words. This does no harm to a model that understands, but every twin takes the place of something not covered. The cure is in gaps.txt, which asks for different wishes and not different words. Coverage is the limit of the product: what was never prepared must be written live, and that is weaker.

## 1.12 Tests (the builder runs these alone)

T1. llm_ping for every role. Print model, seconds, and whether thinking text came back.
T2. Small job on sample-meeting: ROUNDS=1, RUNS_PER_ROUND=2, MIN_TURNS=6, MAX_TURNS=12. It must finish, and cheatsheet.json must pass the validators.
T3. Kill the job in the middle of a run. Start it again. It must continue without repeating finished steps.
T4. Full job with the default settings. Record total time, calls and tokens in memory/LOG.md.
T5. engine/report.py writes events/<id>/REPORT.txt in plain text with no tables: the forecast, the final lessons, one full run from round 1 and one from the last round, the Coach report for each, and 20 moments with their four lines.

## 1.13 How the prompts are improved

The first REPORT.txt from T4 goes to the architect once, through an architect hand-off (Part 9). His corrections come back as an amendment. After that, the builder does not rewrite prompts on its own judgment. If it sees a recurring fault in the output, it describes the fault to Nir in plain words (Rule 10), and Nir decides whether to make another hand-off.

Milestone A2 is reached when T1 to T5 pass.

END OF PART 1
