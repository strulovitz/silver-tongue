# SILVER TONGUE - THE BIBLE
# PART 4 OF 12 - THE WIRE (HOW THE LAPTOP AND THE PHONE TALK)

## 4.1 Purpose

The Wire is the one agreement between Live (Part 3) and the Phone (Part 5). Both sides are built against this part and against the two fake partners in 4.9, so each side can be built and tested without the other.
This part adds the folder wire/ to the repository: wire/fake_phone.py, wire/fake_laptop.py and the test scripts.

## 4.2 The link: a local network with no internet

The laptop and the phone must be on the same local network. No internet is needed or used. Three ways, in order of preference; day one (0.10 d) showed which ones work on Nir's devices:
a. The phone's hotspot. The phone makes the network and the laptop joins it. Only the two devices are on it.
b. The laptop's hotspot. The laptop makes the network (on Linux: nmcli device wifi hotspot) and the phone joins it.
c. Any Wi-Fi both are on, at home or at the office.
On ways a and b the network is private and protected by its own password. On way c other people share the network, and the Wire's messages are not encrypted beyond what the Wi-Fi itself does. The app says this in one line when it detects way c. Encryption of the Wire itself is in Part 12.

## 4.3 Finding each other

Live announces itself every 2 seconds with a small UDP message to port 8772:
    {"st": 1, "name": "<computer name>", "port": 8771}
It sends this both as a broadcast to the whole local network and directly to its own default gateway, because on way a the gateway is the phone.
The phone listens on UDP port 8772. When it hears the announcement it connects to the sender's address.
If nothing is heard within 10 seconds, the phone tries, in this order: the last address that worked; the gateway address of its own Wi-Fi (on way b that is the laptop); an address typed by hand in the app's settings. The Desk home shows the laptop's address for that purpose.

## 4.4 The connection

One WebSocket: ws://<laptop address>:8771/wire
Text frames carry JSON messages, each with a "type". Binary frames carry sound from the phone to the laptop.
Only one phone is connected at a time. A second connection is refused with an error message.
Either side sends {"type": "ping"} every 5 seconds and expects {"type": "pong"}. After 15 seconds of silence the connection is considered lost. The phone then reconnects, waiting 1, 2, 4, then 5 seconds between tries, forever, while the app is in use.
Both sides state "wire": 1. If the numbers differ, Live answers with an error whose message is "Update the phone app and the PC program to the same version" and closes.

## 4.5 Pairing, once per phone

1. On the Desk, our guy presses "Pair a phone". The Desk shows a six-digit code for 5 minutes.
2. The phone connects and sends: {"type": "pair", "wire": 1, "code": "123456", "device": "<phone name>"}
3. If the code is right, Live creates a long random token, stores it with the phone's name in config/paired.json (git-ignored), and answers: {"type": "pair_ok", "token": "<token>"}. If wrong: {"type": "pair_fail"} and close.
4. The phone stores the token. From then on every connection begins with: {"type": "hello", "wire": 1, "token": "<token>", "app": "<app version>"}
Live closes any connection whose first message is not a valid pair or hello. The Desk can list paired phones and remove one.

## 4.6 Messages from the phone to the laptop

    {"type": "hello", ...}                      see 4.5
    {"type": "pair", ...}                       see 4.5
    {"type": "get_event"}                       ask for the reading material of the active event
    {"type": "start_session", "mic": "auto"}    "auto", "usb" or "phone"
    {"type": "pause"}                           stop listening without ending the session
    {"type": "resume"}
    {"type": "end_session"}                     stop and erase
    {"type": "ping"}
    binary frames                               sound, only in a session whose microphone is the phone

Sound format: 16,000 samples per second, one channel, 16-bit signed little-endian, 100 milliseconds per frame (3,200 bytes). Nothing else is accepted.

## 4.7 Messages from the laptop to the phone

welcome, sent after a valid hello:
    {"type": "welcome", "wire": 1, "state": "idle", "event": {"id": "", "title": ""}, "tones": [{"key": "", "meaning": ""}], "debug_transcripts": false}
state is "idle", "session" or "paused".

event, the answer to get_event; everything our guy reads the night before:
    {"type": "event", "id": "", "title": "", "forecast": {...}, "lessons": [""], "people": [{"name": "", "role": "", "expect": ""}]}

heard, when a sentence has been turned into text:
    {"type": "heard", "n": 17, "text": "..."}
n counts the sentences of the session from 1.

pending, when nothing prepared fits sentence n and new lines are being written:
    {"type": "pending", "n": 17}

quiet, when sentence n needs no answer:
    {"type": "quiet", "n": 17}

lines:
    {"type": "lines", "n": 17, "kind": "prepared", "lines": {"TONE_KEY": ""}, "best": "TONE_KEY"}
kind is "prepared", "new" or "last_resort". There is one lines message, or one quiet message, for a sentence, never two. Some sentences get neither, when a newer one overtook them.
The laptop decides everything, also which line is best. The phone shows and speaks what it receives.

status, every 30 seconds and whenever something changes:
    {"type": "status", "state": "session", "mic": "usb", "mic_alive": true, "model_alive": true, "battery": {"percent": 64, "on_mains": false, "level": "ok"}, "heat": "ok"}
battery level is "ok", "low" or "urgent". heat is "ok" or "hot". mic is "usb", "phone" or "none".

session_ended, after the erasing is done:
    {"type": "session_ended"}

error:
    {"type": "error", "message": "plain words for the user"}

pong.

## 4.8 Order and loss

The phone always shows the newest lines message it has received. A lines or quiet message whose n is lower than that of the last lines or quiet message is ignored. Lines may arrive for sentence 17 when sentence 18 was already heard; they are shown, because they are still the newest answer there is.
If the connection is lost in a session, Live keeps listening. When the phone returns with a valid hello, Live sends welcome, then status, then the newest heard and the newest lines.
If the phone was sending the sound and the connection is lost, Live has nothing to hear; the status says mic_alive false, and the phone resumes sending when it reconnects.
When the phone sends end_session, Live erases the session (Part 3, 3.8) and only then sends session_ended. If the phone never returns, Live ends the session by itself 30 minutes after the last sound.

## 4.9 The two fake partners

wire/fake_phone.py: a Python program that plays the phone. It finds Live by the announcement, pairs or says hello, asks for the event, starts a session, optionally sends a WAV file as sound frames at real speed, prints every message it receives with the time, and ends the session.

wire/fake_laptop.py: a Python program that plays the laptop with no GPU, no microphone and no model. It announces itself, accepts pairing with the code 000000, answers get_event from the sample Cheat Sheet, and on start_session replays a script of heard, pending, quiet, lines and status messages with their real delays. The script is testdata/wire-script.jsonl, one message per line with the seconds to wait before it. Create it by recording the messages of test L5 (Part 3). It contains at least one of each kind and one quiet.
The script must also contain, near its end, one status with battery "urgent", one with heat "hot", one error message, and a 20-second silence followed by a dropped connection, so that the phone's handling of each can be seen.

## 4.10 Pitfalls

a. On way b the phone is on a Wi-Fi with no internet, and Android will prefer mobile data for new connections. The phone app must tie its Wire connection to the Wi-Fi network explicitly (Part 5).
b. Some networks block broadcast. That is why the announcement also goes to the gateway and why the phone has three fallbacks.
c. Never put the token or the pairing code in a log.
d. JSON messages are small. Sound frames are frequent. Do not wrap sound in JSON or base64.
e. Do not invent new message types on one side only. A new type is an amendment to this part first.
f. The laptop's firewall must allow TCP 8771 and UDP 8772 on the local network. The launcher checks this at start and tells the user in plain words if it is blocked.

## 4.11 Tests (the builder runs these alone)

W1. fake_phone pairs with Live using the code from the Desk. A wrong code is refused. A wrong token is refused. A second phone is refused while the first is connected.
W2. fake_phone runs a whole session while Live reads testdata/sample-run.wav as its FILE source. Every sentence produces heard; then quiet, or lines of kind prepared, or pending followed by lines of kind new, unless a newer sentence overtook it; n never goes down.
W3. The phone-microphone path: fake_phone sends the same WAV as sound frames. The sentences heard are the same as in W2, allowing for small differences in wording.
W4. Break the connection in the middle of W2 and let fake_phone reconnect. It receives welcome, status, the newest heard and the newest lines.
W5. end_session is followed by session_ended, and test L7 (privacy) still passes.
W6. fake_laptop replays the script to fake_phone from start to end, including the warnings and the dropped connection.
W7. Run fake_laptop on the laptop and listen for the announcement from a second device on the phone's hotspot and on the laptop's hotspot. Record in memory/LOG.md which ways work.

Milestone note: W1 to W6 are part of milestone A4, together with the tests of Part 5.

END OF PART 4
