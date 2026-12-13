# SILVER TONGUE - THE BIBLE
# PART 5 OF 12 - THE PHONE (THE ANDROID APP)

## 5.1 Purpose

The phone is the face of Silver Tongue. It shows the four lines all the time during a session, speaks the best one into the earphone when Whisper is pressed, lets our guy read the Forecast the night before, and can lend its microphone to the laptop. It contains no AI. Everything it knows comes over the Wire (Part 4).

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

Start session. A choice of two: "The laptop's microphone" or "This phone's microphone". The second shows the microphone disclosure (5.8) the first time.

Lines, the main screen during a session. Built to be read in one glance from a table:
- Black background, large type, portrait and landscape.
- At the top, small and grey: the sentence the laptop just heard.
- The best line first, largest, with its tone name. The other three below it, each with its tone name and color.
- When a new sentence was heard and its lines have not arrived, the old lines turn dim and a small dot pulses.
- A small mark tells instant lines from refined ones.
- A thin strip of state: connected or not, the laptop's battery, heat, which microphone.
- A large Whisper button at the bottom. Smaller: Pause, End.
- The screen stays on while this screen is in front. The back gesture does not end the session.
- Tapping any line whispers that line.
- By default the phone makes no sound and no vibration when lines change.
Warnings appear as one plain line under the strip: "Laptop battery low", "Laptop battery nearly empty", "Laptop is hot: open the bag", "Lost the laptop. Reconnecting", or the text of an error message.

Settings. Laptop address by hand. Whisper voice speed. "Test Whisper" speaks a test sentence. A button that opens the system page where the app's battery use is set, with the instruction "Choose Unrestricted". Vibrate on new lines (off). The notice, the privacy policy link, the licenses, the version.

When End is pressed: send end_session, wait for session_ended, and clear the heard sentence and all lines from memory.

## 5.6 Whisper

Whisper speaks one line with Android's built-in TextToSpeech, in English, as media sound.
The iron rule: Whisper never speaks through the phone's loudspeaker. Before every Whisper, check the current sound outputs. Only if a Bluetooth headset or earphone, or a wired or USB headset, is connected does it speak. Otherwise the phone gives one short vibration and makes the best line flash once.
What it speaks: the best line of the newest lines. Pressed again within 5 seconds, it speaks the next tone, and so on around the four.
Three ways to press it:
1. The button on the Lines screen, or a tap on a line.
2. The play/pause button of the headset, with the screen on or off. For this the service owns a media session and, at the start of a session, plays one second of silence, which makes Silver Tongue the app that receives the headset's buttons.
3. The volume-up key while the Lines screen is in front.
Prepare the TextToSpeech engine at the start of the session, because it starts slowly. If English voice data is missing, tell the user in plain words how to install it.

## 5.7 The phone's microphone

Used only when chosen. Record with AudioRecord, source VOICE_RECOGNITION, 16,000 samples per second, one channel, 16-bit. Read 3,200 bytes at a time and send each as one binary frame. Stop on Pause, on End, and when the connection is lost; resume when it returns.
Debug builds only: if the file mic-test.wav exists in the app's own files folder, the app sends that file in place of the microphone. This is how the builder tests this path with no human voice.

## 5.8 Permissions and disclosures

Manifest: INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE, CHANGE_WIFI_STATE, CHANGE_WIFI_MULTICAST_STATE, WAKE_LOCK, VIBRATE, POST_NOTIFICATIONS, RECORD_AUDIO, FOREGROUND_SERVICE, FOREGROUND_SERVICE_CONNECTED_DEVICE, FOREGROUND_SERVICE_MEDIA_PLAYBACK, FOREGROUND_SERVICE_MICROPHONE.
A network security configuration that permits unencrypted traffic, because the laptop is reached by a local address.
POST_NOTIFICATIONS is requested at first start. RECORD_AUDIO is requested only when "This phone's microphone" is chosen, and only after this disclosure, shown as a full screen with the buttons "I agree" and "Not now":
"When you choose this phone's microphone, Silver Tongue sends the sound of the room from this phone to your own laptop over your local network. It keeps doing so with the screen off, until you pause or end the session. The sound is not stored and is not sent anywhere else."

## 5.9 What the phone stores

Only: the pairing token, the settings, the acceptance of the notice, and the reading material of the active event. Never the heard sentences, never the lines, never sound. None of these appear in logcat either, in debug or release.

## 5.10 Pitfalls

a. Whisper through the loudspeaker in a meeting would be a disaster. The check in 5.6 has its own test and is never removed.
b. Android refuses to start a microphone foreground service from the background. The session is always started by a press inside the visible app.
c. Samsung puts apps to sleep. Without "Unrestricted" battery use the service can be killed with the screen off. The app checks this at session start and shows the instruction if it is not set.
d. The text-to-speech engine and the media session must be released when the service stops.
e. Do not rebuild the whole screen for every message. Only the lines change.
f. Do not add a library to save twenty lines. Every library is a future break.
g. If the service is killed and restarted during a session, it reconnects, and the welcome message tells it the state.
h. The app icon for now is a simple silver feather on black. The final icon comes from the series art (Part 8).

## 5.11 Tests (the builder runs these alone)

android/test_phone.py drives the real phone over adb and talks to wire/fake_laptop.py on the laptop. It reads the screen as text with "adb shell uiautomator dump" and presses with "adb shell input tap", so no model needs to look at pictures. It also saves a screenshot of every screen to logs/phone/ for Nir.
P1. The debug app installs and starts. The notice is accepted.
P2. The phone finds fake_laptop and pairs with the code 000000. A wrong code shows a plain message.
P3. The Reading screen contains the headline of the sample Forecast. After the laptop program is stopped, the Reading screen still shows it. "Forget this event" removes it.
P4. A session against the script: at five chosen moments the text on the Lines screen equals the newest lines of the script, the best line is first, and a pending message dims the lines.
P5. The script's warnings each appear in plain words: battery low, battery nearly empty, hot, an error.
P6. The script's dropped connection shows "Reconnecting"; when fake_laptop is started again the session screen recovers by itself.
P7. Whisper with no headset connected: logcat shows that nothing was spoken and the vibration was given.
P8. The phone's microphone: push testdata/sample-run.wav as mic-test.wav, start a session with the phone's microphone against the real Live, and confirm that Live hears the same sentences as in test W3.
P9. Screen off for 10 minutes in the middle of a scripted session. The service is alive, and the lines are current when the screen is turned on.
P10. The whole chain: real Live reading testdata/sample-run.wav, real phone. The lines on the phone match Live's session report.

Then give Nir this list, exactly:
1. Put on your Sony headphones and connect them to the phone.
2. Open Silver Tongue. Tap Settings, then "Test Whisper". You should hear a sentence in the headphones.
3. Tap Start session and choose "The laptop's microphone".
4. Turn the phone's screen off. Press play/pause on the headphones. You should hear a line.
5. Disconnect the headphones. Tap the Whisper button. The phone must stay silent and vibrate once.
6. Tell the builder what happened at each step.

Milestone A4 is reached when W1 to W6 (Part 4), P1 to P10 and Nir's list pass.

## 5.12 The real-room test (milestone A6)

No human voice is needed.
1. The laptop runs Live for the sample event, on battery, lid closed, in the bag, with the Rode receiver on USB. The bag is at one side of a room.
2. The Rode transmitter lies on a table in the middle of the room.
3. A second device plays testdata/sample-run.wav through an ordinary loudspeaker at speaking volume, about two meters from the table.
4. The phone, paired, lies on the table with the Lines screen open.
Record in memory/LOG.md: whether the sentences heard match the file, the seconds from the end of a sentence to instant and to refined lines, the battery lost in 30 minutes, the temperatures. Repeat once with "This phone's microphone" in place of the Rode.
Tell Nir the plain results. If the laptop on battery is too slow or too hot, say so now (Rule 10); Part 6 has the remedies.

END OF PART 5
