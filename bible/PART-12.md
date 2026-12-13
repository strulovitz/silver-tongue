# SILVER TONGUE - THE BIBLE
# PART 12 OF 12 - AFTER CHRISTMAS

## 12.1 Purpose and order

Everything here is built after milestone A8 (the release on GitHub). The order below is the architect's suggestion; Nir may change it, and the change is written in memory/DECISIONS.md.
1. The watch.
2. Encryption of the Wire, with pairing by QR code.
3. The phone alone, with no laptop.
4. Other screens: iPhone, iPad, headsets, glasses.
5. More kinds of conversation.
6. The bridge to the Hive.
Each item is small enough to be an amendment-sized job. Before starting any of them, the builder makes an architect hand-off of the kind DESIGN CHANGE with what was learned since the release, and builds from the answer. This part gives the direction and the traps, so the hand-off starts from solid ground.

## 12.2 The watch (Galaxy Watch6 Classic and other Wear OS watches)

Step one, with no watch code. During a session the phone keeps one ordinary notification that is not marked as ongoing, and rewrites it silently whenever refined lines arrive: the best line as its title, the other three in its expanded text. Android copies ordinary notifications to the watch by itself. Test on the real watch whether the rewritten text appears there each time, and whether a setting "tap the wrist on new lines" is bearable in a real conversation. Record the plain result.

Step two, a small watch app. Kotlin, Compose for Wear OS, same package name and same signing key as the phone app, talking to the phone app through the Wearable Data Layer (messages), never to the laptop directly.
- One screen: the best line, large. Turning the bezel or swiping moves through the four tones.
- A tap on the line asks the phone to Whisper it into the headset.
- A long press pauses and resumes.
- The watch shows the session as an ongoing activity so the line stays one glance away.
- The watch stores nothing.
An experiment for Nir's old idea of a secret signal on the wrist: when lines arrive that came from a simulated moment (an instant hit), the watch gives one soft tap; when only refined lines exist, none. He learns to glance when tapped.
Traps: a watch app reaches ordinary users only through Google Play, so it follows milestone A9; the watch's battery; text must be readable at arm's length, so the watch shows one line at a time and never four.
Tests: on the Wear OS emulator against the scripted fake laptop; then on the real watch over wireless debugging; then Nir's wrist in the real-room test.

## 12.3 Encryption of the Wire

Version 1 of the Wire is unencrypted and relies on a private hotspot. Version 2:
- Live creates its own certificate at first start.
- Pairing is done by a QR code on the Desk that carries the laptop's address, the certificate's fingerprint and a one-time secret. The phone scans it with its camera and from that moment speaks only to a laptop that shows that certificate, over an encrypted WebSocket.
- The six-digit code remains for phones whose camera cannot be used, with a line saying it should be done on a private hotspot.
The Wire's "wire" number becomes 2. Live and the phone both keep speaking version 1 to older partners for a while and say so on screen. This is an amendment to Part 4 first, then code.

## 12.4 The phone alone

For the day our guy has no laptop with him. The phone then gives the instant lines only: what it hears is matched against the moments the simulations prepared. No language model runs on the phone in the first version of this mode.
- The Cheat Sheet travels to the phone over the Wire the evening before (a new message, an amendment to Part 4). The phone keeps the moments, the lines and the last-resort lines. "Forget this event" deletes them.
- Hearing: sherpa-onnx for Android, with its voice detection and a streaming English speech model. Choose the model by a bake-off on testdata/, read side by side, exactly as in Part 6; start with the small streaming Zipformer models and the newest streaming Parakeet, and take the best that the phone runs cool.
- Matching: the same recipe as Part 3, section 3.6, with the same model files (all-MiniLM-L6-v2 from local/models/minilm/) through the Sentence-Embeddings-Android library, and the same background sentences. First prove by test that the phone and the laptop produce the same nearest moments for the same 50 sentences.
- The phone shows the sentence it heard, as always, so our guy can judge whether to trust the lines; small speech models make more mistakes across a room.
- At session start, if no laptop is found, the app offers: "No laptop found. Use this phone alone? You will get the prepared lines only."
- Test for an hour on the Samsung S22 Ultra, screen off, on the debug WAV microphone: battery lost, warmth, and whether Android let it live.
Only after this works: an experiment with a small language model on the phone for refined lines, judged by the same bake-off reading and by heat. If the phone runs hot or slow, the experiment ends and the mode stays as it is.
With this mode, phone apostles can use the real thing, and the promise "it works in an elevator" holds even without the bag.

## 12.5 Other screens

Live gains one web page, the Screen: the Lines screen in a browser, fed by the same Wire, reached at the laptop's address with a token from the Desk. It shows; it does not listen and does not Whisper.
- iPhone and iPad. A native Apple app would need a Mac and Apple's paid developer program, which we do not have. The Screen in Safari is the way: the lines on the iPhone, the sound through the wireless microphone on the laptop.
- Meta Quest 3. The Screen in the headset's browser, as a floating window. This is our stand-in for testing how lines feel in front of the eyes.
- Smart glasses with a display. Before building, read the maker's current developer pages. If the glasses can show a web page or take text from a phone app, the Screen or the Android app feeds them the best line only, one line at a time. The glasses are the icing, not the cake; nothing else may wait for them.
Trap: browsers refuse a microphone without an encrypted page, so the Screen never promises listening.

## 12.6 More kinds of conversation

Tones are data, and the Engine's prompts speak of "a conversation", so a new kind needs a tone set, a sample event, and a reading of its report.
- The date: the tone set exists (WITTY, WARM, COOL, CURIOUS). Add events/sample-date, run it, and send its REPORT.txt through an architect hand-off before telling anyone it works; a date is not a meeting, and the Director's sheets and the Coach's lessons must be read for it.
- The friends: a hobby or a circle he wants to shine in. He loads what the circle talks about; tones for it.
- The negotiation: salary, landlord, contractor, car dealer.
- The interview. The appointment (doctor, bank, office), where the lines are mostly the right questions to ask.
Each new kind is one hand-off that returns the tone set and any wording the prompts need for it.
Also here: reading PDF and Word files in the Desk; and starter Cheat Sheets, made by us with deep simulations of common situations (a job interview, asking for a raise, a first date), shipped with the app so a new user or a phone apostle has something real on the first day. A Cheat Sheet of a general situation can be passed from one user to another as a file; a personal one should not be, and the Desk says so when exporting.

## 12.7 Rented machines

Some users will want to run a larger uncensored model on a machine rented by the hour. It already works by pointing a role's base URL at that machine (Rule 3). We do not build anything that starts or stops rented machines for the user. If Nir ever asks for it, it comes with a clock on the screen that cannot be hidden and an automatic stop, because of Rule 11.

## 12.8 The bridge to the Hive

Peak 14 and station 14: twelve computers of the apostles carry out one task together. Silver Tongue offers a natural task, because every run of a simulation is independent of the others: twelve homes can each play one run of the same meeting, and one Coach can then read all twelve.
The rules of this bridge:
- Only a public, invented event is ever sent to other people's computers (the sample meeting, or one written for the occasion). A user's own event, with his real material and real people, never leaves his machines for the Hive.
- Each apostle joins by his own choice, with his own computer and his own local model, and can leave at any moment.
- The result is shown whole: which home played which run, how long it took, what the Coach made of them, and what failed.
Before any design: the builder reads the Hive's own repositories on Nir's GitHub and reports to Nir, in plain words and with verbatim excerpts, how the Hive really works today: what a Worker Bee is, what a Queen is, how a task is split and joined, what is needed to run one. Do not assume. The last project that was "like" an older one turned out to rest on three wrong premises. Then make an architect hand-off of the kind DESIGN CHANGE with that report, and build the experiment from the answer.
What the Hive becomes after that, its rules and who decides them, is Nir's work and the subject of later seasons. It is not the builder's to design.

## 12.9 Ideas waiting for Nir's word

Not to be built unless he says so:
- A debrief: at the end of a session, before erasing, the laptop writes three lines on how it went and what to do next time, shown once and then erased with everything else.
- Captions: the heard sentences, large, on the phone, for people who hear badly. It is a by-product we already have.
- A listing on F-Droid, the store for free software.
- Apple computers and non-NVIDIA cards, if a volunteer with such a machine offers to test.

## 12.10 When this Bible ends

After Part 12 there is no Part 13. New work is specified the same way every time: Nir says what he wants in his own words; the builder makes an architect hand-off; the answer is appended to bible/AMENDMENTS.md; the builder builds from it and records it in memory/. In this way the Bible stays the one place where the truth of the project is written, whoever the builder is and whichever chat the architect is in.

A last word from the architect to the builder. Nir asks for exactly what he wants, and each time this design was bent away from that, it got worse, and each time it was bent back, it got better. The simulations, which are the heart of the product, were his idea. When you think he is wrong, say it once and plainly, then build it his way and build it well. Tell him every obstacle the moment you see it. Keep the comic daily. And when something works, tell him that too.

END OF PART 12
END OF THE BIBLE
