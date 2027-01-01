# SILVER TONGUE - THE BIBLE
# PART 7 OF 12 - RELEASE (GITHUB, THE APK, GOOGLE, THE SITE PAGE)

## 7.1 Purpose

Two doors to the public, in this order, by Nir's decision of 1 January 2027:
1. GitHub: our own APK and the PC program (milestone A8). Anyone can download the app straight to his phone. Google Play has no part in it.
2. Google Play: optional and later (milestone A9). Google did not accept Nir's identity documents, and asks for twelve testers. So first we build it, show the world that it works, and let people use it. Then, if they want it, they help Nir ask Google to open the door. This is the road of 14 Peaks: the climb that looked closed was opened because the public asked.
Google's pages change. Before each step in 7.4 to 7.7 the builder reads the current official page and follows it where it differs from this part, telling Nir (Rule 10).

## 7.2 Demo mode (an addition to the phone app, needed before any release)

A person who has only a phone must be able to see what Silver Tongue does. So must an apostle with no strong PC, and later Google's reviewer.
Home gains a button "Try the demo". It needs no laptop and no network:
- The app carries the sample meeting inside it: the wire script (testdata/wire-script.jsonl), the sample Forecast, and the sound of the sample run as a compressed audio file.
- The demo first shows the Reading screen with the sample Forecast, then opens the Lines screen and replays the script with its real timing.
- A switch "Play the meeting aloud" plays the sound of the simulated meeting through the phone, so the person hears each sentence and sees the four lines arrive. In the demo, and only there, sound through the loudspeaker is allowed.
- The voice works in the demo under its normal rules (earphone only), except that the demo also runs without an earphone, silently.
- A banner says "Demo" at all times. At the end: "This was a demo. To use Silver Tongue in your own conversations, install the free PC program", with the address.
Test P11: with the phone in airplane mode, the demo runs from start to end.

## 7.3 GitHub (milestone A8)

The repository github.com/strulovitz/silver-tongue is public from the first day; building in public is part of the series.
Files at the top: README.md, LICENSE (MIT), PRIVACY.md, ROADMAP.md, CONTRIBUTING.md, CHANGELOG.md.

README.md, in this order, in plain words, with no tables:
1. One sentence: what it is.
2. The 30-second demo video and one picture of the Lines screen.
3. What you need: a strong Windows or Linux laptop with an NVIDIA graphics card (the tiers of Part 6 in three lines), an Android phone, and one earphone.
4. Install the PC program: the download, and the exact sentence about the blue Windows box from Part 6.
5. Install the phone app from the APK: "Download the file on your phone and open it. Android will ask you to allow your browser to install apps: allow it. On a Samsung phone, if the installation is blocked, open Settings, Security and privacy, Auto Blocker, and turn it off. If Play Protect asks, choose to install anyway." Under it, what 7.5 says about phones on which Google already checks developers, in plain steps.
6. Your first event, in five steps.
7. Privacy, in five lines, with a link to PRIVACY.md.
8. The story: one paragraph and the link to the series; the link to join the apostles.
9. How to help without knowing how to code.

A release (tag v0.1.0 and onward), made with the gh command, carries: SilverTongue-<version>.apk, SilverTongueSetup.exe, the Windows portable zip, the Linux installer, and a file of SHA-256 checksums. versionCode rises by one with every APK ever given to anyone.

Issue labels: good first issue, help wanted, non-coder friendly, documentation, privacy, android, live, engine, story. Open real "non-coder friendly" issues only: unclear instructions, lines that sound unnatural, scenarios to try. Never invent work.

## 7.4 The Google Play Console account (for later)

State on 1 January 2027: Nir opened the account and paid. Google did not accept his license and identity card. Nir sends no more identity documents unless he himself decides to. Nothing in milestone A8 waits for this account. The steps below are kept for the day it is tried again.

Give Nir these steps, one at a time, waiting for "done" after each:
1. On the computer, open play.google.com/console/signup and sign in with the Google account you want to use for this forever.
2. Choose a personal account. Developer name: Nir Strulovitz.
3. Pay the 25 dollars with a card in your own legal name.
4. Verify your identity with your government ID when asked, and your email and phone number.
5. Install the app "Google Play Console" on your phone, sign in, and let it verify the phone.
6. Tell the builder: "account open".
Identity checks can take days.

## 7.5 Installing outside Google Play: what Google changes in 2027

Read by the architect on Google's own pages (developer.android.com/developer-verification) on 1 January 2027. Google is starting to check who made every app, also those outside Google Play. It began on 30 September 2026 with certain stores in Brazil, Indonesia, Singapore and Thailand, and is to reach the whole world during 2027; no exact date is given for other countries. Until it arrives in a country, our APK installs there as described in the README. After it arrives, an app that is not registered can still be installed, in three ways:
a. Cable (adb). Always works, no registration. This is how the builder installs on Nir's phone.
b. Limited distribution account, free. Up to 50 devices, each approved by its owner through a link or QR code. Google states that no government ID is needed. It asks for a Google account with two-step verification, a contact email, and a Google payments profile with a legal name and address. This is enough for Nir and for the first apostles.
c. Advanced flow. Any user may turn on, once, the installation of unregistered apps: developer mode, a restart, one day of waiting, and a confirmation. Then there is no limit on the number of people. The README explains it in plain steps when the time comes.

What to do:
1. For milestone A8 do nothing with Google. Release the APK.
2. Before Nir invites people, offer him the limited account, in one plain question, saying exactly what it asks for. Only he decides. If he agrees, the builder prepares the package name org.strulovitz.silvertongue and the SHA-256 fingerprint of our release key; Nir clicks.
3. Not known: whether the account that was refused affects a new limited account. Google says a limited account can later become a full one, and not the other way around.
4. Once a month the builder reads Google's page for a date for Israel and the other countries where our people are, and tells Nir if it changed.

## 7.6 Google Play, later: the public asks with us

This starts only when Nir says so, and only when all of this is true: the app works in a real room, the release is public, and strangers use it and say so in their own words.
1. Show it. A film of a real use, the release, the Fourteen Trials with their bad news included (Part 11).
2. Gather. At least twelve people who agree to be Google's testers for fourteen days, and anyone else who wants to put his name under the request.
3. Ask. One open letter from Nir to Google, on his site, in plain and polite words: what he built, who uses it, what was refused, and what exactly he asks for. People who agree sign it or write their own words through Google's official channels. Nobody writes to private addresses of Google's workers, nobody is insulted, and no support is ever invented.
4. Try again: the account (7.4), and then the closed test below.
Whatever Google answers is an episode. If the answer is no, the app is still on people's phones.

The closed test (the fourteen days). Everything from here to the end of 7.7 is for that day.
Google Play takes an app bundle, not an APK: ./gradlew bundleRelease.
One signature everywhere. When creating the app in the Console, choose to give Google our own existing signing key for Play App Signing, so that the Play version and the GitHub APK carry the same signature and one can update the other. If the Console no longer offers this, stop and tell Nir; the fallback is that a user keeps to one source and must uninstall to change.

Steps, each given to Nir one action at a time:
1. Create the app: name "Silver Tongue", free, category Productivity.
2. Fill the required "App content" pages (7.7).
3. Testing, Closed testing: create a track named "apostles". Upload the bundle.
4. Testers: one email list named "apostles". Each apostle gives the email address of his Google account (Part 11); Nir pastes the addresses.
5. Copy the opt-in link. It goes on the join page and into the welcome letter (Part 11).
6. Send the track to review.

The rule, as Google states it for personal accounts created after 13 November 2023: at least 12 testers must have been opted in for the last 14 days without a break when production access is requested. So:
- Upload the first bundle only when the gathering is complete.
- Do not let the clock start with exactly twelve. Gather at least 20, opted in on the same day.
- New versions may be uploaded during the fourteen days; testers stay opted in.
- The builder keeps release/APOSTLES-CLOCK.md: the date each tester opted in, the count each day, the first day on which the fourteen-day condition will be met.
When the condition is met: "Apply for production access". Google asks how the test went; the answers are written from the real results of the Fourteen Trials (Part 11). Google may ask for more testing. Whatever it answers is an episode.

## 7.7 What Google requires from an app like this

Privacy policy. A public page, not a PDF, reachable without login from any country, naming the app and the developer, linked in the Console and inside the app. It lives at www.strulovitz.org/silver-tongue-privacy.html and says, truthfully and in plain words:
- The phone app has no accounts, no advertising, no analytics, and contacts no server of the developer.
- The microphone is used only if the user chooses the phone's microphone. The sound goes only to the user's own computer over his local network, is used to produce suggestions, is never stored, and is deleted from memory when the session ends.
- The PC program runs simulations on the service the user himself chooses; if that is a cloud provider, what he pasted is sent to it under that provider's terms.
- How to delete everything: end the session; "Forget this event"; uninstall.
- A contact email address.

The prominent disclosure and consent before the microphone permission: already in the app (Part 5, 5.8). Do not weaken it.

Foreground service declarations, one per type, each with a short video link showing the user starting the feature:
- microphone: "The user starts a session and chooses the phone's microphone. The app sends the room's sound to the user's own computer to produce suggestions, including with the screen off, until the user pauses or ends the session. A notification with Pause and End is shown the whole time. If interrupted, the suggestions stop."
- connectedDevice: "Keeps the connection to the user's own computer during a session so suggestions arrive with the screen off."
- mediaPlayback: "Speaks the suggestions of the session the user started into his own earphone, and stops or repeats when he presses its button."
The video is recorded from the phone during the demo and a real session; it is also used in the series.

Data safety form. Read Google's definitions on the day. Our reading: sound leaves the phone only toward the user's own computer, never to the developer or a third party, and is not kept. If the form counts any transfer off the device as collection, declare audio as collected, not shared, processed only in passing, for app functionality, and optional. When in doubt, declare more, never less; a mismatch is a listed reason for rejection.

App access. Tell the reviewer in the Console: "All screens can be reviewed with the built-in demo: open the app and tap 'Try the demo'. Full use needs the free companion PC program", with its address.

Target audience: adults. Content rating: fill the questionnaire truthfully. Ads: none.

The listing. Describe what it does, not what it hides.
Name: "Silver Tongue: conversation coach".
Short description: "Prepare for an important conversation, then get four things to say, live."
Full description: what happens before (the simulations and the Forecast), what happens during (four options on the phone and the best one in the earphone), that it is free and open source, that the thinking runs on the user's own computer, the notice about responsible and lawful use.
Do not use these words anywhere in the listing: secret, hidden, undetectable, cheat, spy, record.
Screenshots: the Reading screen, the Lines screen, the demo, the Desk's run viewer. The feature graphic comes from the series art.

## 7.8 The site page

Following the site's existing method: create site/silver-tongue.html with its pictures in site/images/silver-tongue/, add it to SHIPPING_FILES in ops/build-export.py, add the menu links in site/index.html and site/about.html and their style variants, run ops/build-export.py, commit, push, and run sites-on on the serving computer. Add silver-tongue-privacy.html the same way.
The page, top to bottom: the pitch in one sentence; the demo video; the download buttons, which point to the newest GitHub release; "What you need" in three lines; "Your first conversation" in five steps; the series, with today's comic page and a link to all of it; "Become one of the twelve"; privacy; the source code.
The pitch: "The perfect answer usually comes an hour too late. Silver Tongue rehearses your conversation in advance with AI playing everyone in the room, and then gives you four things to say, live. It runs on your own machines. Free."

## 7.9 Pitfalls

a. The package name and the signing key are forever. Check both before the first upload anywhere.
b. A tester who opts out and in again starts from zero. Tell every apostle in the welcome letter.
c. Never publish a phone app that needs a laptop to show anything. The demo is what lets a stranger understand it.
d. Whatever the forms ask, the answers must match what the app really does. If the app changes, the forms change the same day.
e. Do not put download files in the website's own repository. The page links to GitHub releases.
f. Every public text is read once more against decision 0.7 n: nothing about Nir's girlfriend, anywhere.

## 7.10 Tests

R1. On a clean user account, download every file of the release from GitHub, check the checksums, and install by following only the README (tests G7 and G8).
R2. On the phone, uninstall everything, download the APK from the release page in the browser, and install it by following only the README. Record every warning Android showed, in its exact words, and put those words into the README.
R3. Test P11: the demo in airplane mode.
R4. The privacy page opens in a private browser window with no login, from a phone on mobile data.
R5. The site page's download buttons lead to the newest release.
R6. The release bundle uploads to the closed track without errors, and the installed Play version shows the same signature fingerprint as the GitHub APK.

Milestone A8 is reached when R1 to R5 pass and the release is public. R6 and milestone A9 belong to Google Play and wait for Nir's word.

END OF PART 7
