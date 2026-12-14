=== FOR NIR ===

    The prompts are not good enough yet. The faults are in structure, not wording, so I am making four material changes and nothing cosmetic.
    Agreeable ghosts: not found, because Dana and Marcus are hard. The agreeable one is Alex, who opens with "Fair question", "Fair point" or "I hear you" at turns 5, 7, 13, 17, 25 and 27, swallows Marcus's six-week figure at 5, and concedes a false premise at 29.
    The ghosts' real fault is that they loop. Dana gives the same ultimatum four times (2, 8, 14, 18) and never carries it out, Marcus asks the same "second seat" question five times (22 to 30), and the run died at max turns with no decision. Marcus also invents history ("last week you told me" at 16) and treats an unfilled role as an employee since April.
    One voice for all: not found between Dana and Marcus, who sound different. I cannot judge Priya and Tom, because they never spoke once in thirty turns while Marcus spoke eleven times.
    Speeches: found. Alex broke the two-sentence rule in six of his fifteen turns, and turn 3 runs to nearly sixty words. The ghosts stack two or three demands per turn. The prompt alone was ignored, so code will now cut.
    Lessons not applied in round 2: found, and it is the worst fault. Alex asked five times to hold both roles for a later plan (3, 5, 9, 13, 15), though Dana refused it at 8 and 14. The lessons sit buried above the transcript, and half of them are homework (bring the hours, bring the plan) that he cannot do in the room.
    Obstacle: I was shown only avatar.txt, so I rewrite that whole. For the ghost prompt I give an exact block to add, not a blind rewrite. Send me the ghost prompt if you want it rewritten whole.
    Obstacle: I cannot see the lessons that were fed to round 2 or how the next speaker is picked. The report will now print the lessons, and two code rules will overrule the picker.
    Noticed but not touched: the four lines repeat across moments, FUNNY is not funny, and BOSS gives away one role three times against the report's own advice. Fixing that needs the lines prompt.
    No prompt can fix "bring the numbers". Only the user putting the numbers on his sheet can.

=== AMENDMENT ===

AMENDMENT — 14 December 2026 — ENGINE TUNING after first full Engine report

Overrides: "PROMPT FILE: avatar.txt" (replaced whole, below).
Adds to: the ghost prompt file (the prompt that plays the other people), the next-speaker rule, the Engine report. Nothing else changes.

1. avatar.txt is replaced whole by this text:

----- BEGIN avatar.txt -----
You are playing {{OUR_GUY_NAME}} in a simulated conversation.
YOUR SHEET: {{OUR_GUY_SHEET}}
THE OTHERS PRESENT: {{PUBLIC_CAST}}
THE CONVERSATION SO FAR:
{{TRANSCRIPT}}
LESSONS FROM EARLIER RUNS (empty in round 1):
{{LESSONS}}
Speak now as he really could: a normal person under pressure. Serve his interest. Use only facts from the sheet and words actually spoken above.
Rules for this turn:
- At most two sentences, under thirty-five words in all. Answer the single most dangerous thing just said and let the rest go.
- If lessons are given, find the one that fits this moment and do what it says now, in the room. A lesson that needs a fact not on the sheet cannot be done here; skip it.
- Once a request has been refused, do not repeat it in the same form. Hold his position but say something new: a plain yes or no, a counter-offer, or a question.
- If someone says something false or unproven about him or his project, correct it before anything else. Never accept another person's figure or estimate as fact.
- If asked for a fact that is not on the sheet, say once that he does not have it. Offer to bring it later once only, never again.
- Do not open with agreement or praise such as "fair point", "fair question", "you're right" or "I hear you".
- When another person present could settle the point better than he can, put one short question to that person by name.
No narration, never speak for anyone else.
Return: {"says": ""}
----- END avatar.txt -----

2. The ghost prompt file gets this block inserted, word for word, immediately before its final "Return" line. Nothing else in that file changes.

----- BEGIN GHOST BLOCK -----
RULES FOR THIS TURN (they win over anything above that disagrees):
- Make one point: one demand or one question, in at most two spoken sentences. Never stack several demands in one turn.
- Speak only for yourself. Do not state another person's position or wishes for them; leave that for them to say.
- Do not repeat yourself. If you have made the same demand or asked the same question twice without getting what you want, do not say it a third time: carry out what you threatened, change your offer, or move to a different concern from your sheet. Do not start two of your turns the same way.
- When someone gives you a clear answer or corrects you, treat it as said and react to it. Do not ask for it again.
- Use only facts from your sheet and words actually spoken above. Never claim that someone said something that is not in the conversation.
----- END GHOST BLOCK -----

3. Length guard (code, no model). New setting max_sentences_per_turn, default 2. After any avatar or ghost reply, code keeps only the first max_sentences_per_turn sentences of "says" and drops the rest. Each cut is counted per speaker.

4. Next speaker (code, runs after the existing picker and overrules its choice; the picker itself is unchanged).
   a. If the avatar's latest line contains a sentence ending in a question mark that names a person present, that person speaks next. If it names several, the last one named.
   b. Otherwise, new setting max_silent_turns, default 12: if a person present has not spoken in the last max_silent_turns turns (all speakers counted), that person speaks next. If several qualify, the one silent longest.

5. Engine report additions. Above every run of round 2 or later, print "LESSONS GIVEN TO THIS RUN:" followed by the exact text that filled {{LESSONS}}. Under every run, print turns per speaker and cuts per speaker.

=== FOR THE BUILDER ===

Steps

    Append the amendment above to bible/AMENDMENTS.md unchanged.
    Replace avatar.txt with the text between the BEGIN and END lines, character for character.
    Insert the ghost block immediately before the final "Return" line of the ghost prompt file and change nothing else in it. If any existing line contradicts the block (for example, a different sentence limit), do not edit it; quote that line in your report.
    Build the length guard. Split sentences on a full stop, question mark or exclamation mark followed by a space and a capital letter, or by the end of the text. Do not retry the model.
    Build the two next-speaker rules as overrides after the existing picker. Match first names from the cast list and ignore case.
    Add the three report additions.
    Do not adjust any prompt to make a test pass. If a test fails, report it.

Tests

    avatar.txt on disk equals the amendment text exactly.
    Round 1 runs with {{LESSONS}} empty and gives no error.
    Unit test: the avatar line "Tom, what can we defer?" makes Tom the next speaker.
    Unit test: the avatar line "Marcus, noted. Dana, will you hold both roles?" makes Dana the next speaker.
    Unit test: with the default setting, a cast member silent for twelve turns speaks on the next turn.
    Run "Thursday budget review" again in full, with the same models and settings as before.
    In that run, every person in the cast speaks at least once in every run.
    In that run, no turn in any transcript has more than two sentences.
    In that run, cuts stay under one turn in five for each speaker. If they are higher, report it, because it means the model is ignoring the prompt.
    In that run, no avatar turn contains "fair question", "fair point", "fair challenge", "fair deal", "I hear you" or "you're right".

Report back

    The full report of the new run, with all round 2 transcripts untrimmed and the lessons given to each.
    Turns per speaker, cuts per speaker and the result of each test.
    The ghost prompt file whole, as it now stands.
    Two lines on how the next speaker is chosen today.
    What ends a run other than max_turns, if anything.
