# SILVER TONGUE - THE BIBLE
# PART 11 OF 12 - THE TWELVE (RECRUITING AND KEEPING THE APOSTLES)

## 11.1 Purpose

The twelve come in two steps. First they install the app from our own APK, use it for fourteen days, and tell the truth about it in public. Later, when Nir says so, they stand with him before Google, which lets a new developer publish only after at least 12 testers were opted in to a closed test for 14 days without a break. Nir has no audience. The series exists, among its other reasons, to find those people; this part is the practical side: how a stranger becomes an apostle, what he is asked, what he receives, and how the fourteen days are kept.
The twelve come from the public, through the series. No paid testers and no tester-exchange services are used, unless Nir himself decides otherwise and it is written in memory/DECISIONS.md.

## 11.2 What an apostle needs and gives

Needs: an Android phone. For the later step with Google, also a Google account. Nothing else.
Gives: fourteen days opted in, and a few honest words now and then. No money, ever.
Two kinds, equal in honor and equal for Google's count:
- Phone apostles have only the phone. They use the demo, the Reading screen, the installation, the wording, and tell us what a newcomer feels.
- Full apostles also install the PC program and try real sessions.
Agreeing with Nir's beliefs is not asked. One chair is kept for a doubter on purpose (11.6).

## 11.3 The call

This text, verbatim, is the call. It is published only when there is an APK to install, and Nir approves it once more before that. It stands on the join page, at the end of episode 1, and wherever Nir posts it.

"WANTED: TWELVE APOSTLES
My name is Nir Strulovitz. I live in Haifa, Israel, and I cannot write a line of code.
With AI I am building Silver Tongue: a free app that rehearses your important conversation in advance, with AI playing everyone in the room, and then, live, shows you four things to say and whispers the best one in your ear. During the conversation the AI runs on your own laptop.
You can install it today from my own site, without Google Play. Google asks for twelve people who test it for fourteen days, and it did not accept my papers. So first I want to show that it works. I have two people: my mother and my father.
There is a bigger reason. I believe the AI of the giant companies is the greatest danger mankind has ever faced, and that the answer is AI that runs in your own home and answers to you. This app is the first small proof. The rest of the story is in the comic.
I am not asking for money. I am asking for an Android phone and fourteen days.
There are twelve chairs. One of them is yours."

## 11.4 The join page (site/join.html)

The site is static, so the page collects nothing by itself and uses no outside form service. It has:
- The call.
- The Hall of Twelve Chairs as a picture, with the true count.
- One large button, "Take a chair". It opens the visitor's own email program with a letter already written to the address Nir chooses for this, with the subject "A chair, please" and this body to fill in:
  "The email address of my Google account (the one my phone's Play Store uses):
  The name I want to be known by (a nickname is fine):
  My phone model:
  Do I also have a Windows or Linux PC, and does it have an NVIDIA graphics card?
  May I appear in the comic? (yes, as the character I describe below / no, keep me out of it)
  If yes, describe the character you want to be:"
- The same address written out, for people whose button does not work.
- Three lines on privacy: "Your email address is used only to add you to the test and to write to you about it. It is never published. Tell me and it is deleted."
The page stays open after the twelfth chair is taken. The thirteenth chair is always the reader's.

## 11.5 The private list and the public hall

story/apostles/private/list.json is git-ignored and never leaves Nir's computers: for each person the Google email, the chosen name, the phone, whether there is a PC, the consent for the comic, the role, the date of the letter, the date he said he opted in.
The public side has only what each person agreed to: story/apostles/hall.md with chair number, chosen name, role, and the character card if he asked to be drawn.
story/apostles/count.txt holds the one true number. The comic's counter, the site and the hand-offs all read it from there.
Chairs 1 to 12 are filled in order of arrival. Everyone who joins during the gathering is a founding apostle; from the thirteenth on, each gets a lamp along the wall of the hall. No one ranks above another.

## 11.6 The twelve roles

Each apostle may choose one. A role is a point of view for his reports, not a job.
The Listener: does it hear what was really said?
The Timekeeper: do the lines arrive in time to be used?
The Keeper of Secrets: permissions, privacy, what stays on the device.
The Jester: are the funny lines funny?
The Diplomat: would the "boss" lines really please a boss?
The Native: do the lines sound like natural English?
The Cartographer: can a newcomer find his way through the screens?
The Teacher: are the instructions clear to someone who is not technical?
The Minimalist: how does it behave on a modest phone or PC?
The Watchman: battery, heat, what happens with the screen off.
The Storyteller: which real situations should it be tried on?
Thomas: the doubter, whose task is to prove the whole thing useless. If he fails, that is the best news of the series; if he succeeds, it is the most important.

## 11.7 What an apostle receives

- A chair and a lamp in the Hall, and his name in the public hall, if he wishes.
- A character in the comic, drawn from the card he approved (Part 8, 8.4), if he wishes.
- His name on the "The Twelve" screen inside the app (add this screen under Settings) and in the README.
- An apostle card: one picture, his alone. The image prompt is built from this template:
  "{{STYLE CARD}} A single upright collector's card with a thin gold border. In the center, standing beside an old wooden chair under a small lit lamp in a stone hall: {{THE APOSTLE'S CHARACTER CARD}}. At the top, in capital letters: 'STRULOVITZ AND THE 12 APOSTLES'. At the bottom: 'CHAIR {{NUMBER}} - {{CHOSEN NAME}} - {{ROLE}}'."
- Every day of the test, the day's comic page before anyone else sees it.

## 11.8 The welcome letter

There are two letters. The first goes out with the APK:
"Welcome. Chair {{NUMBER}} is yours.
1. On your Android phone, open this link and install Silver Tongue: {{APK PAGE}}. The page shows every window Android will open and what to press.
2. Put in an earphone, open the app and tap 'Try the demo'.
Then answer this letter with the two words 'I'm in'.
Each day for fourteen days I will send you that day's page of the comic and one small thing to try. Answer when you feel like it, in one line or in twenty. Tell me the truth, especially when it is unpleasant.
Thank you. Nir"
The second letter, below, is kept for the day of the Google test.

The builder prepares it; Nir sends it from his own mail. Exact text:

"Welcome. Chair {{NUMBER}} is yours.
Four steps, about three minutes:
1. On your Android phone, signed in with the Google account you gave me, open this link: {{OPT-IN LINK}}
2. Tap 'Become a tester'.
3. Tap the link on that page to install Silver Tongue from Google Play.
4. Open it and tap 'Try the demo'.
Then answer this letter with the two words 'I'm in'.
One thing matters more than all the rest: please stay in the test for fourteen days without leaving it. If you leave and come back, Google starts your count again from zero.
Each day I will send you that day's page of the comic and one small thing to try. Answer when you feel like it, in one line or in twenty. Tell me the truth, especially when it is unpleasant.
Thank you. Nir"

## 11.9 Starting the clock (only for the Google test, Part 7, 7.6)

Google counts only what its own console shows. So:
- Collect addresses first. Do not send the opt-in link to people one by one as they arrive.
- The Day of Gathering: when the list is as long as Nir is willing to wait for, at least twelve and preferably twenty or more, add all the addresses to the test and send all the welcome letters on the same day.
- The clock starts on the day the console shows 12 opted in. The builder writes it in release/APOSTLES-CLOCK.md (Part 7, 7.6) and computes the first day on which production access can be requested.
- Someone who joins later helps only after his own fourteen days, but he is insurance if someone leaves. Keep the page open.
- If the count falls below 12, tell Nir the same day, with the new earliest date. It is also an episode.

## 11.10 The Fourteen Trials

One small thing a day, sent with that day's comic page. Each is optional, takes a few minutes, and ends with a question. Trials marked (PC) are for full apostles; the others are for everyone.
1. The Arrival. Install, open, run the demo. What did you think it was before you ran it, and after?
2. The Reading. Read the sample Forecast. Would you want one before a hard conversation of your own?
3. The Four. In the demo, which of the four tones would you really say aloud? Which never?
4. The Whisper. Put in an earphone and run the demo. Could you listen to the voice and stay in a conversation?
5. The Glance. Put the phone on a table and read the lines from where you sit. Too small, too much, too fast?
6. The Words. Find one line in the demo that no real person would say. Rewrite it.
7. The First Event (PC). Install the PC program and prepare any real conversation of your own. Where did you get stuck?
8. The Theatre (PC). Watch a simulation play. Did the people sound like your real people?
9. The Forecast (PC). Read your own Forecast. What did it get right, and what is nonsense?
10. The Room (PC). Try a session with a video of people talking playing in the room. What did it hear, and how late were the lines?
11. The Keeper. Read the privacy page and the permissions. What worries you? What is unclear?
12. The Long Day. Leave the app in the demo for an hour with the screen off. Battery? Heat? Did it survive?
13. The Friend. Show it to one person and watch his face. What did he say?
14. The Verdict. If you were not helping Nir, would you keep Silver Tongue on your phone? Why?
The answers are kept in story/apostles/trials/day-NN.md under the chosen names, with consent. The summary of each day is public, including the bad news. The answers of day 14 are published whole, and they are the truthful basis of what is told to Google when production access is requested.

## 11.11 Keeping the twelve

- The daily letter: the comic page, the trial, one line of what was fixed because of what an apostle said the day before, with his chosen name.
- Fourteen candles on the series home, one more lit each day of the clock.
- Apostles enter the story as they arrive; their reports become scenes.
- Every answer from an apostle gets a reply from Nir within a day, even one line. The builder lists each morning who is waiting for an answer.
- A report of a fault becomes an issue in the repository, and the apostle is told when it is fixed.
- If someone leaves, his chair goes dark, without blame. He is thanked.

## 11.12 The fourteen peaks (ROADMAP.md and site/peaks.html)

The public map of the climb. Each peak carries one status in words: not attempted, in progress, blocked, demonstrated, or verified by a stranger. The last status is used only when someone outside the project has repeated the thing himself.
1. A simulation plays a meeting.
2. The second round plays better than the first, because of the Coach's lessons.
3. The laptop hears a room, understands it, and chooses the right answer.
4. The phone shows four options and the earphone says the best one.
5. It works from a closed laptop in a bag.
6. It works with no internet at all.
7. The first stranger installs it.
8. It is released on GitHub.
9. Twelve chairs are taken.
10. Fourteen days are completed.
11. Google Play.
12. The watch.
13. Nobody in the room noticed: a whole real conversation with the secret advisor.
14. Twelve computers of the apostles carry out one task together: the first step of the Hive.

## 11.13 The obstacle register (story/obstacles/, public)

One page per real obstacle, written so that a knowledgeable stranger can check it and, if he chooses, speak up about it with the facts in his hand. Each page: what I was trying to do; what I did, with dates; what happened, in the exact words received, with private details removed; what I know for certain; what I do not know; possible ways forward; the kind of help that would matter; the status.
The first pages: Google not accepting Nir's identity documents (only what he can show, and never a picture or number of a document); Google's rule of twelve testers; Google's developer verification of 2027; the unsigned-program warning on Windows; the payments that stopped the Hive; the closed accounts. For the last two the builder interviews Nir and writes only what can be shown with a date and a document.
When a company's decision looks wrong, its own appeal path is used first and the page records it. The pages are the series' evidence; they are written coolly even when the comic is not.

## 11.14 The press page (site/press.html)

For the day someone wants to write about this or invite Nir to speak.
- A short biography, verbatim: "Nir Strulovitz is an inventor and author from Haifa, Israel. For ten years he has warned about the danger of AI controlled by a few giant companies. He cannot code; he builds with AI that runs on his own computers. His free app Silver Tongue and the series 'Strulovitz and the 12 Apostles' tell that story as it happens."
- A photograph that Nir chooses, the trailer, the demo video, three comic pages, the apostle count, the links to the code and to his free books.
- Talks he offers: "I cannot code. I built an AI product anyway." "Who should own intelligence?" "Twelve strangers and a rule: building in public from zero." "Rehearsing reality: AI that plays your meeting before it happens." "From a room in Haifa to the Hive."
- A contact address. One line: "Nir's private life is not part of the project."

## 11.15 Pitfalls

a. The Google email must be the one the phone's Play Store uses. The most common failure is a different address; the welcome letter and the join page both say it.
b. The private list is the most sensitive file in the project. It is never committed, never pasted into a hand-off, never shown on a stream.
c. Never state a count that the console does not show.
d. Do not flood the apostles. One letter a day.
e. Nobody is drawn, named or quoted beyond what he agreed to in writing.

## 11.16 Tests

A1. The "Take a chair" button opens a prepared letter on a phone and on a PC; the address is also readable on the page.
A2. The first two apostles are Nir's parents, as in the story. Walk the whole path with them, from the welcome letter to the demo, and fix every step where they hesitated. Their names appear only if they wish.
A3. Given a list of opt-in dates, the clock program names the right first day for the request, and names a new one when a tester is removed.
A4. An apostle card is made for a sample character and filed.
A5. Changing count.txt changes the number on the series home, on the join page, and in the next comic hand-off.

END OF PART 11
