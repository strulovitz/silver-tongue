# AMENDMENTS

## The mission comes first — 16 December 2026, Nir's correction to Part 10.3

The audience is the public. The history of offers and hiring is background, not a demand for money or a threat to companies. Give people a reason to use each project and pass it to someone else. Show how that chain can lead to people running AI on their own computers and joining the Hive. Explain unfamiliar references or leave them out.

In Nir's voice this is a conviction: Big AI will kill all mankind unless stopped. His goal is to collapse the business of the Silicon Valley companies funding that race by making their customers independent of them. Show how an ordinary person tips the first domino. Never substitute a powerful man, the inventor's hometown or a celebration of the inventor for the mission. Retire the lit-window anthem idea. Keep all three songs.

Corrections from the architect, appended verbatim. An amendment overrides the part it names.

AMENDMENT TO PART 8, SECTION 8.4 (append verbatim to bible/AMENDMENTS.md, and replace the NIR card in story/book/characters.md). Nir has corrected his card once, as the Bible allowed. It is now frozen:

"NIR: a thin, athletic, handsome man who looks about thirty-five, with short brown hair in a crew cut, slightly grey at the sides, a clean-shaven face, no glasses, thick expressive eyebrows and a confident smile; he wears an old, faded olive-green T-shirt with a large yellow print on the chest of the emblem of the Israel Defense Forces (a sword wrapped in an olive branch inside the outline of a six-pointed star) and the letters "IDF" in big yellow capitals under it, long blue jeans, and black strappy trekking sandals; he gestures with both hands when he talks and stands with his chin slightly up."

If an image model garbles or refuses the emblem twice, remove only the words about the emblem and keep the letters "IDF".

Add to story/book/facts.md: "He was a software developer in the army and afterwards at Elbit. That was long ago; today he builds only by directing AI, and says himself that he cannot code."

Add to story/book/facts.md: "A favorite saying of his, from The Sound of Music: when a door is closed, somewhere a window is opened."

Write "next" for panel 1, The Moment.

AMENDMENT TO PART 8, SECTION 8.4 (append verbatim to bible/AMENDMENTS.md; it replaces any earlier NIR card, including the one in yesterday's amendment). Nir has corrected his card. It is now frozen. Replace the NIR card in story/book/characters.md with it. It must be used word for word in every comic hand-off, every side dish hand-off, and every image or video prompt of every series that shows Nir:

"NIR: a thin, athletic, handsome man who looks about thirty-five, with short brown hair in a crew cut, slightly grey at the sides, a clean-shaven face, no glasses, thick expressive eyebrows and a warm, modest smile; he wears an old, faded olive-green T-shirt with a large yellow print on the chest of the emblem of the Israel Defense Forces (a sword wrapped in an olive branch inside the outline of a six-pointed star) and the letters "IDF" in big yellow capitals under it, long blue jeans, and black strappy trekking sandals; his posture is relaxed and casual, and he gestures with both hands when he talks."

If an image model garbles or refuses the emblem twice, remove only the words about the emblem and keep the letters "IDF".

Also change "Who he is" under the NIR card to: "the hero. Inventive, stubborn, generous, easily distracted, never embarrassed; relatable and casual in manner. The cast teases him about his ego; he is drawn as a modest, likeable man, not as someone full of himself."

Add to story/book/facts.md: "He was a software developer in the army and afterwards at Elbit. That was long ago; today he builds only by directing AI, and says himself that he cannot code."
Add to story/book/facts.md: "A favorite saying of his, from The Sound of Music: when a door is closed, somewhere a window is opened."

AMENDMENT: CHEAP HAND-OFFS. Append verbatim to bible/AMENDMENTS.md. It overrides Part 0 section 0.2 f, Part 9 sections 9.1 to 9.6 and test H1, Part 1 section 1.13, the last paragraph of Part 3 section 3.13, and the hand-off sentences of Part 6 sections 6.3 and 6.8. Where this amendment and those sections disagree, this amendment wins.

REASON. The architect is the most expensive model in the project, and Nir pays per character. A chat is billed again for everything above each new message. So every hand-off must be small, and chats must be short.

RULE A. No hand-off ever contains the Bible, or a whole Part of it. Never. Delete {{ALL PARTS}} from every template. The architect does not need the Bible to write a comic page, and for engineering questions he needs only the section in question.

RULE B. Size limits, enforced by the program story/handoff.py:
- comic hand-off: at most 12,000 characters.
- side dish follow-up: at most 5,000 characters.
- architect hand-off: at most 30,000 characters.
The program prints the size in characters and the estimated tokens (characters divided by 4) and refuses to write a file above the limit. Before Nir pastes anything, tell him the number in one line: "This hand-off is N characters, about M tokens."

RULE C. One message in, one answer out. The only allowed second message in a chat is the side dish follow-up (Rule F) or one short correction of a failed image prompt. Never continue a chat beyond that. Never paste a second hand-off into an old chat.

RULE D. When an architect hand-off is allowed. Only these, and nothing routine, nothing "at the end of the day":
1. Once, after the Engine's full test (Part 1, T4 and T5).
2. Once, after Live's session report (Part 3, L5). If 1 and 2 are ready within two days of each other, send them together as one hand-off.
3. Once, after the local-model bake-off (Part 6).
4. A problem the builder could not solve in a full working session, and only after Nir says the words "ask Fable". Before that, the builder must try to solve it from the Bible itself, and may ask any cheap strong model through OpenRouter.
Any other use needs Nir's explicit decision, recorded in memory/DECISIONS.md.

RULE E. What every hand-off starts with. Replace the long fixed background (story/book/brief.md) with this short one, verbatim:

"You are Claude Fable, the architect and writer of this project. You have no memory of earlier chats; everything you need is here. Nir Strulovitz of Haifa builds software by directing AI. His free, open-source app Silver Tongue rehearses a user's important conversation in advance (AI plays everyone in the room) and then, from a laptop in his bag, shows four things to say on his phone, live. It is the first step toward his project the Hive: free local AI on ordinary people's PCs, joined together, as the answer to Big AI, which he calls Satan and believes will make mankind extinct. He tells the true story of the build as a daily comic, 'Strulovitz and the 12 Apostles'. Nir is not technical and pays for every character: answer completely but without padding. No tables, no collapsible sections, no equations. Anything to be pasted elsewhere goes in its own code block. Do not soften Nir's words or beliefs."

RULE F. The comic hand-off (daily). Contents, in this order, and nothing else:
1. The short background of Rule E.
2. The tone: use the current TONE and LOVE instructions in `story/handoff.py`. The mission is central. Nir and his girlfriend appear together in the agreed scenes.
3. The style card (story/book/style.md).
4. The cards of NIR, Q4, SEEKER and THE ARCHITECT, and the card of any other character named in today's log. Not the other cards.
5. The world, verbatim: "WORLD: Neo-Haifa, an anime cyberpunk port city on a mountainside at night. Above it floats the Cloud, an immense beautiful white cloud with a thread of light into every window: Big AI. Nir's small room has two gaming computers, a window on the bay, and a travel suitcase on the wardrobe."
6. One line: the station, the episode number, the apostle count.
7. story/so-far.md (at most 250 words).
8. The script of the last episode only.
9. Today's Captain's Log, and at most 10 lines of what the builder did today.
10. The task, verbatim: "Write today's episode: {{PAGES}} comic page(s) from today's events only. Answer in these marked sections: === TITLE === ; === SCRIPT === (panel by panel, every balloon word for word, at most 12 words per balloon and 6 panels per page) ; === IMAGE PROMPT 1 === (one code block per page, complete by itself for an image model with no memory: the style card and the card of every character on the page word for word, every panel with its exact balloon text, never 'as before') ; === SO FAR === (the story so far including today, at most 250 words) ; === POST === (today's public post, at most 60 words) ; === NEW MATERIAL === (new running jokes, new facts, a full card for any new character) ; === NOTES FOR THE SIDE DISH === (three lines)."
story/book/facts.md is no longer pasted whole. Include at most 10 lines from it: the running jokes already used, and facts that today's log touches.

RULE G. The side dish is a follow-up, not a new chat. On a day when a song, a film or lessons are wanted, Nir sends one more message in the same chat as that day's comic, immediately after the comic answer. Template, verbatim:
"FOLLOW-UP, SIDE DISH. Build on the episode you just wrote. Notes from earlier episodes of this station: {{NOTES FOR THE SIDE DISH of those episodes, three lines each}}. Write only these sections: {{REQUESTED}}. The tools and the input each one expects: {{only the lines of story/book/tools.md for the tools needed}}. Sections available: === SONG === (title, style line, lyrics with [verse] [chorus] [bridge]) ; === FILM === (numbered shots: source panel or full image prompt, movement, seconds, sound) ; === VOICES === (character, line, direction) ; === DEVLOG === (five to seven talking points for Nir) ; === LESSON: MAKING THE ART === ; === LESSON: BUILDING THE APP === ; === NEWSLETTER === (200 words) ; === OUTREACH === (one post for one named community). Each item to be pasted into a tool goes in its own code block."
Ask for the side dish once per station or once a week, not daily. Voice descriptions for the cast are requested once, in the first follow-up, and saved.

RULE H. The architect hand-off. Contents, in this order, and nothing else:
1. The short background of Rule E, plus this, verbatim: "You designed this system and wrote its specification (the Bible), which the builder has in full. You are being shown only the part in question. Rules you set: models produce words, never numbers; every model is a setting; the builder never rewrites prompts on its own. Say every obstacle now. If you disagree with Nir, say it once, then do it his way."
2. The kind of request, and the question in at most 15 lines.
3. Only the exact Bible section or prompt files the question is about, verbatim.
4. The material, trimmed:
   ENGINE TUNING: the forecast (headline, tldr, forecast), the final lessons, ONE full run from the last round with its Coach report, and 10 moments with their lines. Not two runs.
   LIVE TUNING: 25 consecutive sentences from the session report with their instant and refined lines and timings.
   BAKE-OFF: 12 sentences side by side for the three best candidates only, and the timing of every candidate in one line each.
   PROBLEM: what was tried, the exact error text, and the relevant code only.
5. The answer format, verbatim: "Answer in three sections: === FOR NIR === (at most ten plain lines) ; === AMENDMENT === (one code block to append to bible/AMENDMENTS.md; name the section it overrides; any changed prompt is given whole) ; === FOR THE BUILDER === (steps and tests to run again)."

RULE I. Tests, replacing H1. Build a comic hand-off, a side dish follow-up and an architect hand-off from the repository as it stands. Each is under its limit, contains no Part of the Bible, has no empty placeholder, and the comic hand-off contains the cards it includes word for word. Print the three sizes into memory/LOG.md.

RULE J. Whatever hand-off was built on day one under the old rules is discarded. Do not give it to Nir. If an architect hand-off is truly due under Rule D, rebuild it under Rule H.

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

AMENDMENT — 14 December 2026 — BUILDER AND ARCHITECT FOR TOMORROW

Nir has decided that tomorrow, 15 December 2026, GPT-6.3 Astra will replace Claude Fable as the architect, and DeepSeek V4.1 Flash will replace Kimi K3.1 Pro as the builder in OpenCode. This changes who does those jobs; it does not change the Engine's model allocation or any technical setting. All other Bible rules and amendments remain in force, including CHEAP HAND-OFFS. The next builder must first read the whole Bible, all amendments, and the three memory files, then follow memory/STATE.md exactly.

AMENDMENT — 15 December 2026 — THE HUMAN STORY COMES FIRST (Nir)

Binding across Parts 0, 8, 9 and 10, all creative work and future shifts. The series follows a person attempting something difficult in public. Begin with the interview: what did he want, who mattered to him, what stood in his way, what did he choose to do next? Find the detail he cared about. The build supplies evidence of that choice. A day's biggest engineering problem has no automatic claim on a single frame.

Nir's references are The Last Alaskans (ordinary life and the people a difficult undertaking depends on), Alone (the experience of carrying on without an answer) and 14 Peaks (the public can become part of the attempt). Nir remembers public support helping the climber gain access to China. He wonders whether people might help him with Google. Keep that possibility open; never invent support, a motive or an outcome. Let people see where their own action could matter.

Before any brief, song, film, comic, narration or public post, remove the software names and imagine tomorrow's AI has solved the bug. What would a stranger still want to know about the person? If there is no answer, go back to the interview. Keep Nir's humor, political purpose, ordinary desires and contradictions. Do not manufacture heroism or suffering. The creative and educational work carries equal weight with the app.

Moodle's two courses have a different pleasure: How Do They Do It? Take the viewer inside the workshop, show the making of the app and the making of the art, and let them try a transferable skill. A technical failure can make an excellent lesson without becoming the plot. Credit the human decision behind a fix.

CHEAP HAND-OFFS F and G: append the following exact direction to TONE and to the side-dish opening. F item 9 may use a dated public Captain's Log cut preserving the human account and chronology, with zero to ten relevant builder lines. Never silently truncate the interview. Keep existing size limits.

HUMAN FIRST: Follow the person, relationships, stakes and choices. The Last Alaskans, Alone, 14 Peaks: people watching may change what happens. If tomorrow's AI fixes the bug, why would a stranger still care? Put how it works in Moodle (How Do They Do It?).

AMENDMENT — 15 December 2026 — BUILD IN PUBLIC (Nir)

For Silver Tongue website and Moodle work this supersedes the separate “Publish?” step in Part 10 and earlier handoffs. Publish requested pages and updates publicly as they are made, one panel at a time. The work in progress is the point. Link new episodes from the preceding page and verify the page and media as a guest. Keep private material out as before. This applies to the website, not outbound posts or spending.

AMENDMENT — 16 December 2026 — GIVE THE WHOLE PROJECT YOUR BEST WORK (Nir)

Permanent direction for every writer and builder, especially Parts 8-10 and the CHEAP HAND-OFFS F and G openings. Nir wants as much invention, precision and revision in the art, music, humour, films, teaching, public writing and experience of using the app as in its engineering. Give each piece a detail only this story could supply. Make the reader feel or understand something they could not have got from a generic summary. Revise before handing it to Nir. He should not have to request the craft separately.

Songs: write in audible paired end rhymes by default. Give adjacent lines a singable pulse, natural stresses and room to breathe. The second line must earn its rhyme by adding an image, a joke, a discovery or a consequence. Start from lived detail. Plant the ending early enough that a changed final chorus can reveal what the first chorus meant. Test the lyric for sound and meaning separately. No padding, twisted syntax or betrayal of the person to get a rhyme. Rewrite the whole couplet when necessary. Keep a spoken refrain distinct from sung verse.

Correction from Nir, 16 December: he welcomed the move to rhyme in “As Long as She Likes”. He had not read or approved the whole lyric. Praise for one feature never approves a whole work. Check every line yourself, including the last spoken rhyme. Let us hear both people love each other in the words alone, without the performance notes or pictures. In the current draft, Monet/day leads to the family he imagines; awake/make anticipates “NO FATE BUT WHAT WE MAKE. RIGHT NOW.” See new_testament/03-sound.md.

Append these instructions to the creative handoffs within existing size limits:

CRAFT: Give every medium the care you give code. Use one unmistakable human detail, earn the turn and revise before delivery. Keep character true.

SONGS: Pair audible end rhymes with natural sung stresses. Make each rhyme add meaning. Plant the ending and change the last chorus to reveal it. Reject filler or a rhyme that falsifies the person.

## NIR AND HIS GIRLFRIEND LOVE EACH OTHER — 16 December 2026

Before revising, read the accepted story arc and compare against the original work. Preserve what each verse does for the episode. A request to show mutual affection calls for a precise edit within their story. Never replace their inventions, dreams, mission or foreshadowing with an unrelated romantic subplot.

Nir's correction, binding across the series and every medium: Nir and his girlfriend love each other. Their love is mutual, present and familiar. The gallery visit is imagined; the love is real. Never frame it as a distant admiration, a courtship still to be won or a reward for success.

In every relevant brief, comic, standalone image or motion prompt, film, song and lesson, give each person a way to express that love. Keep her own interests and initiative. She can be absorbed in Monet and still draw him closer. He can address the reader and still return her embrace. Show the response as carefully as the gesture. In music, listen for the ease of a shared life. Never invent private testimony, conversations or events.

Before a paid take, cover the lettering or mute the scene. What does each of them do that tells us they love each other? If the only answer is the title or the narrator's declaration, revise the direction first. Carry this rule into every creative handoff.

AMENDMENT: 1 January 2027, THE MODEL CHOOSES, THE PHONE IS A SCREEN, THE EARPHONE SPEAKS, GOOGLE LATER (Claude Opus 5.6, the new architect, from Nir's decisions of that day)

The parts of the Bible were corrected in place, so build from the parts themselves. This list says what changed. It wins over any older amendment that disagrees.

1. No vectors. The sentence-similarity matcher of Part 3, 3.6 is deleted with everything that belonged to it: matcher.py, background.txt, the MiniLM files, NEAREST_MOMENTS, "instant" and "refined". It compared words, not meaning, and found 6 of 20.
2. A capable local model on the laptop chooses. It has all the prepared moments in front of it, first writes in a few words what the speaker wants, then names one moment, or "none", or "quiet". Python copies the lines of the chosen moment. New Part 3, 3.6 and 3.7. Prompts: live_system.txt, live_choose.txt, live_write.txt.
3. When nothing prepared fits, the same model writes four new lines, marked "new". Nir agreed to this on 1 January 2027. Filler is used only when the model fails.
4. The live role is local from now on, not cloud (Part 0, Rule 4).
5. The laptop is closed, in the bag, never on the table. The advisor is secret (Part 0, 0.7 a).
6. The phone stays as a screen and a voice, with no AI and no choosing. "The phone alone" (Part 12, 12.4) is cancelled.
7. The earphone is required. It says the best option by itself after each answer; one press stops it or says the next option (Part 5, 5.6). The phone's loudspeaker is never used.
8. The app is installed from our own APK. Google Play is optional and later, after the public has seen it work and helps to ask (Part 7, 7.1, 7.5, 7.6). The twelve apostles stay (Part 11, 11.1).
9. Better preparation: gaps.txt asks for twice as many uncovered moments and for the moves that come in every meeting, such as a sudden call for a vote (Part 1).
10. our_guy_name in the Cheat Sheet, added by the builder, is accepted (Part 1, 1.9).
11. The architect is Claude Opus 5.6. Where the CHEAP HAND-OFFS amendment says Claude Fable or "ask Fable", read the architect and "ask Opus". Its size limits remain. In the short background of Rule E, the sentence about the app now ends: "and then, from a closed laptop in his bag, a local AI chooses the best prepared answer; his phone shows four options and his earphone whispers the best one, live."
