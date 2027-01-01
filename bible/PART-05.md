# SILVER TONGUE - THE BIBLE
# PART 5 OF 12 - THE PHONE (THE ANDROID APP)

## 5.1 Purpose

The phone is the face of Silver Tongue: a screen and a voice. During a session it shows the four options and says the best one into the earphone. It lets our guy read the Forecast the night before, and can lend its microphone to the laptop. It contains no AI, no matching and no choice, now or later. Everything it knows comes over the Wire (Part 4).
To the room it must look like a man who glances at his phone now and then. Nothing on it may light up, ring or speak aloud.
It is installed from our own APK, not from Google Play (Part 7).

## 5.2 Technology

Language: Kotlin. Interface: Jetpack Compose, one activity. Build: the Gradle wrapper from the command line, never an IDE.
Package name, permanent: org.strulovitz.silvertongue. App name: Silver Tongue.
minSdk 29. targetSdk: the level Google Play requires for new apps on the day of building; read it from Google's official page.
Libraries, and no others: OkHttp (the WebSocket), kotlinx-coroutines, androidx.media (the media session for the headset button), Compose. JSON is handled with the built-in org.json.
The app makes no network connection except the Wire. No analytics, no crash reporting service, no advertising, no accounts.

    cd android && ./gradlew assembleDebug
    adb install -r app/build/outputs/apk/debug/app-debug.apk
    adb logcat -s SilverTongue

## 5.3 The signing key (do this before the first release build)

Create one release keystore with keytool. If this file or its password is lost, the app can never be updated again, anywhere.
Keep it outside the repository, in ~/silver-tongue-keys/ on both computers. Give Nir these steps: "1. Plug in a USB stick. 2. Copy the folder silver-tongue-keys onto it. 3. Put the stick somewhere safe." The passwords go in a text file in the same folder. Record in memory/STATE.md that the backup was done, never the password.
Debug builds, used for all tests, use the ordinary debug key.

## 5.4 The service (WireService)

One foreground service holds everything that must survive the screen turning off: the Wire connection, the search for the laptop, the reconnecting, the Whisper voice, the headset button, and the microphone when the phone's microphone is used. The screens only watch the service's state and send it commands.
It is started from the visible app, never from the background.
Foreground service types: connectedDevice and mediaPlayback always; microphone is added only when a session starts with the phone's microphone, after the RECORD_AUDIO permission was granted.
Its notification is always visible while it runs: "Silver Tongue is connected to your laptop", or "Silver Tongue is listening" during a session with the phone's microphone, with the actions Pause and End.
It holds a partial wake lock during a session and releases it at the end.

Finding and connecting, as in Part 4: listen on UDP 8772 with a Wi-Fi multicast lock held; then the fallbacks. When the phone is a client of a Wi-Fi network, ask ConnectivityManager for the Wi-Fi network without requiring internet, and build the WebSocket with that network's socket factory, so Android does not send the connection over mobile data. When the phone itself is the hotspot, use the ordinary sockets.

## 5.5 The screens

Notice (first start). The same text as the Desk's notice (Part 2, 2.3) and one button.

Home. One line of state in plain words: "Looking for your laptop", "Laptop found. Pair this phone", "Ready: <event title>", "Reconnecting". Buttons: Pair, Read the forecast, Start session, Settings.

Pair. Six digits and a button.

Reading. The Forecast (headline, summary, forecast, what to expect from each person, do, don't, how to open) and the lessons. The phone keeps the reading material of the active event in its own storage so he can read it in bed with the laptop off. A button "Forget this event" deletes it. A new event replaces it.

Start session. First the earphone: the button works only when an earphone or headset is connected to the phone; until then the screen says "Put your earphone in and connect it". The earphone is a required part of the system. One small wireless earbud is best; large headphones are seen by everybody.
Then a choice of two: "The laptop's microphone" or "This phone's microphone". The second shows the microphone disclosure (5.8) the first time.

Lines, the main screen during a session. Built to be read in one glance from a table:
- Black background, large type, portrait and landscape.
- At the top, small and grey: the sentence the laptop just heard.
- The best line first, largest, with its tone name. The other three below it, each with its tone name and color.
- While the laptop is choosing, the last lines stay, slightly dimmed, and a small dot pulses. On "quiet" they return to normal. On "pending" the words "writing a new answer" appear in small type.
- A small word tells the kind: nothing for prepared lines, "new" for lines written just now (weaker, so he can judge), "buy time" for last_resort.
- A thin strip of state: connected or not, the laptop's battery, heat, which microphone.
- A large Whisper button at the bottom (it says another option). Beside it a clear switch "Voice on / off", on at the start of every session. Smaller: Pause, End.
- The screen stays on while this screen is in front. The back gesture does not end the session.
- Tapping any line whispers that line.
- The phone itself makes no sound and no vibration when lines change; the voice is only in the earphone.
- The screen is dark and its brightness low by default, so it does not light his face.
Warnings appear as one plain line under the strip: "Laptop battery low", "Laptop battery nearly empty", "Laptop is hot: open the bag", "Lost the laptop. Reconnecting", or the text of an error message.

Settings. Laptop address by hand. Whisper voice speed. "Test Whisper" speaks a test sentence. A button that opens the system page where the app's battery use is set, with the instruction "Choose Unrestricted". Vibrate on new lines (off). The notice, the privacy policy link, the licenses, the version.

When End is pressed: send end_session, wait for session_ended, and clear the heard sentence and all lines from memory.

## 5.6 The voice in the earphone (Whisper)

Whisper speaks with Android's built-in TextToSpeech, in English, as media sound, to the earphone.

The iron rule: nothing is ever spoken through the phone's loudspeaker. Before every spoken line, check the current sound outputs. Only if a Bluetooth headset or earphone, or a wired or USB headset, is connected does the phone speak. Android also announces when an earphone is disconnected (ACTION_AUDIO_BECOMING_NOISY); then stop speaking in that instant.

By itself. Each time a lines message of kind prepared or new arrives, the phone says its best line, once. Rules:
- If it is still saying an earlier line, it finishes that line, and then says only the newest one. It never keeps a queue.
- On quiet and on last_resort it says nothing.
- It says only the line: no tone name, no "new", no beep.

By a press. There is one press, and it does the obvious thing:
- while the voice is speaking: stop.
- while it is silent: say the next option of the four, and so on around.
Three ways to press:
1. The Whisper button on the Lines screen, or a tap on a line, which says that line.
2. The play/pause button of the earphone, with the screen on or off. For this the service owns a media session and, at the start of a session, plays one second of silence, which makes Silver Tongue the app that receives the button.
3. The volume-up key while the Lines screen is in front.

If the earphone is lost during a session: one short vibration, the plain line "Earphone lost. Reading only", and the session goes on with the screen. When it is connected again, the voice returns by itself.

Prepare the TextToSpeech engine at the start of the session, because it starts slowly. If English voice data is missing, tell the user in plain words how to install it. Use a voice that works with no internet. Speed a little above normal, adjustable: 12 words should take about 4 seconds.

## 5.7 The phone's microphone

Used only when chosen. Record with AudioRecord, source VOICE_RECOGNITION, 16,000 samples per second, one channel, 16-bit. Read 3,200 bytes at a time and send each as one binary frame. Stop on Pause, on End, and when the connection is lost; resume when it returns.
Use the phone's own built-in microphone explicitly (setPreferredDevice), never the microphone of the earphone: opening that one switches Bluetooth to telephone quality and hears only our guy.
Debug builds only: if the file mic-test.wav exists in the app's own files folder, the app sends that file in place of the microphone. This is how the builder tests this path with no human voice.

## 5.8 Permissions and disclosures

Manifest: INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE, CHANGE_WIFI_STATE, CHANGE_WIFI_MULTICAST_STATE, WAKE_LOCK, VIBRATE, POST_NOTIFICATIONS, RECORD_AUDIO, FOREGROUND_SERVICE, FOREGROUND_SERVICE_CONNECTED_DEVICE, FOREGROUND_SERVICE_MEDIA_PLAYBACK, FOREGROUND_SERVICE_MICROPHONE.
A network security configuration that permits unencrypted traffic, because the laptop is reached by a local address.
POST_NOTIFICATIONS is requested at first start. RECORD_AUDIO is requested only when "This phone's microphone" is chosen, and only after this disclosure, shown as a full screen with the buttons "I agree" and "Not now":
"When you choose this phone's microphone, Silver Tongue sends the sound of the room from this phone to your own laptop over your local network. It keeps doing so with the screen off, until you pause or end the session. The sound is not stored and is not sent anywhere else."

## 5.9 What the phone stores

Only: the pairing token, the settings, the acceptance of the notice, and the reading material of the active event. Never the heard sentences, never the lines, never sound. None of these appear in logcat either, in debug or release.

## 5.10 Pitfalls

a. A voice from the loudspeaker in a meeting would be a disaster, more so now that it speaks by itself. The check in 5.6 has its own test and is never removed.
b. Android refuses to start a microphone foreground service from the background. The session is always started by a press inside the visible app.
c. Samsung puts apps to sleep. Without "Unrestricted" battery use the service can be killed with the screen off. The app checks this at session start and shows the instruction if it is not set.
d. The text-to-speech engine and the media session must be released when the service stops.
e. Do not rebuild the whole screen for every message. Only the lines change.
f. Do not add a library to save twenty lines. Every library is a future break.
g. If the service is killed and restarted during a session, it reconnects, and the welcome message tells it the state.
h. The app icon for now is a simple silver feather on black. The final icon comes from the series art (Part 8).
i. Wireless earphones fall asleep and swallow the first word. Put about 300 milliseconds of silence before every spoken line and test that the first word is heard.
j. Other apps also make sounds. At session start remind him in one line to turn on Do Not Disturb.

## 5.11 Tests (the builder runs these alone)

android/test_phone.py drives the real phone over adb and talks to wire/fake_laptop.py on the laptop. It reads the screen as text with "adb shell uiautomator dump" and presses with "adb shell input tap", so no model needs to look at pictures. It also saves a screenshot of every screen to logs/phone/ for Nir.
P1. The debug app installs and starts. The notice is accepted.
P2. The phone finds fake_laptop and pairs with the code 000000. A wrong code shows a plain message.
P3. The Reading screen contains the headline of the sample Forecast. After the laptop program is stopped, the Reading screen still shows it. "Forget this event" removes it.
P4. A session against the script: at five chosen moments the text on the Lines screen equals the newest lines of the script, the best line is first, a pending message shows "writing a new answer", and a quiet message changes nothing.
P5. The script's warnings each appear in plain words: battery low, battery nearly empty, hot, an error.
P6. The script's dropped connection shows "Reconnecting"; when fake_laptop is started again the session screen recovers by itself.
P7. The voice. With no earphone, Start session is refused with its plain message. Debug builds only: a switch lets the builder pretend an earphone is connected, and logcat then shows when speech starts and stops, never the words. Check: each lines message of kind prepared or new is spoken once; quiet and last_resort are not; of two messages arriving during speech only the newest is spoken; a press stops it; a second press says the next option. With the earphone lost in the middle, nothing is spoken and the vibration is given.
P8. The phone's microphone: push testdata/sample-run.wav as mic-test.wav, start a session with the phone's microphone against the real Live, and confirm that Live hears the same sentences as in test W3.
P9. Screen off for 10 minutes in the middle of a scripted session. The service is alive, and the lines are current when the screen is turned on.
P10. The whole chain: real Live reading testdata/sample-run.wav, real phone. The lines on the phone match Live's session report.

Then give Nir this list, exactly:
1. Put your earphone in your ear and connect it to the phone.
2. Open Silver Tongue. Tap Settings, then "Test Whisper". You should hear a sentence in the earphone.
3. Tap Start session and choose "The laptop's microphone".
4. Wait. The earphone should say the best answers by itself. Press play/pause while it speaks: it should stop. Press again: it should say another option.
5. Turn the phone's screen off and listen for a minute. The voice should go on.
6. Take the earphone off and disconnect it. The phone must vibrate once and stay silent.
7. Tell the builder what happened at each step.

Milestone A4 is reached when W1 to W6 (Part 4), P1 to P10 and Nir's list pass.

## 5.12 The real-room test (milestone A6)

No human voice is needed.
1. The laptop runs Live for the sample event, on battery, lid closed, in the bag, with the Rode receiver on USB. The bag is at one side of a room.
2. The Rode transmitter lies on a table in the middle of the room.
3. A second device plays testdata/sample-run.wav through an ordinary loudspeaker at speaking volume, about two meters from the table.
4. The phone, paired, lies on the table with the Lines screen open, and the earphone is connected to it.
Record in memory/LOG.md: whether the sentences heard match the file, the seconds from the end of a sentence to the lines on the screen and to the voice in the earphone, the battery lost in 30 minutes, the temperatures. Repeat once with "This phone's microphone" in place of the Rode.
Tell Nir the plain results. Then the secrecy check, with Nir: one person sits across the table and is asked afterwards what he noticed: a voice from the earphone, light from the phone, noise of the fans, heat. Everything he noticed is a fault to fix.
If the laptop on battery is too slow or too hot, say so now (Rule 10); Part 6 has the remedies.

END OF PART 5
