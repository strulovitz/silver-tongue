# SILVER TONGUE - THE BIBLE
# PART 10 OF 12 - THE SIDE DISH AND PUBLISHING

## 10.1 Purpose

The comic page is the main dish and comes from the architect every day (Part 9). This part is everything around it: songs, voices, films, lessons, and the machinery that puts each day's work in front of the public. The texts of the side dish (lyrics, film scripts, voice lines, tool prompts, lessons) also come from the architect, through the SIDE DISH hand-off. The simple models run the tools, cut, assemble, file and publish. They follow the comic's plot; they may add small flavor of their own, and the closer they stay to the script, the better.

Division of machines: the laptop builds the app. The desktop makes the series, so that neither waits for the other. Tools that exist only on the laptop are used when the laptop is not testing Live.

## 10.2 First task: wake the tools and write story/book/tools.md

Nir's machines hold many local art tools that were installed and never joined into one line. Known from the survey of 13 December 2026:
- Laptop, Linux: ACE-Step 1.5 (songs, port 7860), Ruach Studio (songs, port 7777, HTTP API), VoxCPM2 (speech, port 8808), LatentSync 1.6 (lip-sync, command line), Whisper, ffmpeg.
- Desktop, Linux: ComfyUI with FLUX.2-dev (images, port 8188, HTTP API), Pinokio with WanGP (video), Drama 3 (speech, port 8035, HTTP API), VoxCPM2, Zonos, Voicebox (speech, voice design, Whisper Large; API port 17493), Blender, ffmpeg.
- Laptop, Windows: WanGP with Wan 2.2, LTX-2.5, HunyuanVideo 1.5, MiniMax H3, InfiniteTalk, LongCat Avatar (video and talking heads), FLUX.2 Dev and Fibo 2.0 (images); MiniMax Music3 Studio (songs).
- Desktop, Windows: not yet surveyed. Ask Nir to run the three listing commands once and paste the result.

For each tool: start it with its own start script or icon, read its Quick Guide, make one small test output without a human click where the tool allows it, and write into story/book/tools.md: what it makes, which machine and system, how to start and stop it, the exact form of input it takes, one working example call, how long the test took, and one word: works, or not yet.
Nir wants the video tools used (Wan 2.2, LTX-2.5, HunyuanVideo 1.5, MiniMax H3, InfiniteTalk, LongCat Avatar). They were never tested. Get them working; a tool that does not start is a fault to repair, not a reason to drop it. If one tool still resists after a full working session, mark it "not yet", tell Nir plainly, and go on with the others.
Only one heavy tool runs on a machine at a time. Stop each tool after use so it frees the graphics memory.

## 10.3 Songs

Input: the SONG section of a side dish answer (title, style line, lyrics).
Make three takes with a song tool (ACE-Step or Ruach on the laptop; Music3 on Windows as another flavor). Nir chooses by ear. The chosen take is the master.
The anthem (Nir's correction, 16 December). Start from his first domino. The phone leads to AI on the user's computer, one Hive, cooperating Hives, then the loss of the paying customers who fund Silicon Valley's Big AI companies. Nir is certain Big AI will kill all mankind unless stopped. Saving humanity is the purpose. Give the listener a part to play. Its melody is the theme of the whole series; short instrumental cuts of it open and close every film.

## 10.4 Voices

Each character of the cast has one voice, made once and reused in every film.
1. The VOICES section of the first side dish answer gives a voice description for each character.
2. Create each voice from its description with a voice-design tool (Voicebox). Save a clean reference recording per character in the shared files folder under voices/<character>/.
3. Every spoken line is then generated from that reference with a speech tool (Drama 3 or VoxCPM2).
Rules: no real person's voice is ever cloned. That includes Nir: his character in the films has a designed voice, and the Devlog is Nir himself speaking to a camera. Do not use the older reference recordings that exist on the machines from other projects.

## 10.5 Films

A film is made per station, and a 60-second trailer first. Two kinds of shot, mixed freely as the FILM section of the side dish answer directs:

The moving comic. story/tools/cut_panels.py finds the panels of a page by their white gutters and saves them in reading order. Each panel becomes a shot with a slow move across it (ffmpeg), the characters' voice lines under it, and the music below the voices. This kind always works and is the backbone of every film.

Generated shots. For a shot the script wants truly moving, the side dish answer gives a full image prompt for a clean picture with no balloons; Nir makes that picture with the image model like a comic page; an image-to-video model in WanGP animates it for a few seconds. For a speaking close-up, a talking-head tool (InfiniteTalk or LongCat Avatar) or LatentSync joins a still or clip of the character to its voice line.

Assembly, by ffmpeg, from a plain shot list file: title card, shots, voices, music, end card. The end card always carries the series title, the site address, and the line "Send this to one friend."
Every film is rendered twice: upright for phones and wide for computers.
Masters go to the shared files folder under films/; the repository keeps the shot list and the file names.

## 10.6 The Devlog and the live sessions

Nir records himself, in his own words, from the DEVLOG points of the side dish answer, and also streams some working sessions live. The builder does not edit what he says. It adds the title card and end card, makes subtitles with Whisper, and prepares the title and description text for each upload. Nir uploads to his own channels. Every link is written into that day's Captain's Log.

## 10.7 Lessons in Moodle

Two courses, built from the first day of the project and not afterwards:
- In the art category (category 5): "Making a series with local AI: Strulovitz and the 12 Apostles".
- In the inventions category (category 6): "How to build a start-up when you have nothing: Silver Tongue, day by day".
Each lesson comes from a LESSON section of a side dish answer and holds the text, the pictures, and the film or stream of that lesson (as a YouTube link, or as an uploaded file if there is no link).
Every building lesson has two boxes. "What I believe today" is written on the day. "What actually happened" is added later, under it. The first box is never rewritten.
How: copy the site's existing PHP command-line scripts (attract-mode/line/moodle/, starting from build-first-level.php), which write straight into Moodle on the serving computer. Keep them repeatable: running a script twice must not create anything twice. Follow the site's existing rule that only one computer serves at a time.

## 10.8 The series on the site

The site is static and built by its own export script. story/publish_site.py writes into the website's repository:
- site/apostles.html: the home of the series. Today's page large at the top; the apostle counter; "Become one of the twelve"; the list of all episodes; the anthem; the films.
- site/apostles/episode-NNN.html: one per episode. The page image; the title and station; the day's post; the script as plain text under the picture, for readers who cannot see it and for search engines; previous and next; the one-friend block; the link to join.
- site/apostles/feed.xml: a feed of all episodes, so readers can follow with no platform in between.
- Pictures in site/images/apostles/NNN/.
Each episode page carries the preview tags (title, description, picture) that make a pasted link show the comic picture in a messaging app. This matters more than anything else on the page: the series travels by one person sending a link to another.
The one-friend block, exact text: "If this made you laugh or think, send it to one person. One is enough." Under it, the page's address with a copy button.
Then the usual steps of the site: add the new files to the export list, run ops/build-export.py, commit, push, sites-on on the serving computer.
The series home is linked from the Silver Tongue page (Part 7, 7.8) and from the site's menu.

## 10.9 The other places

The repository shows the newest page at the top of story/README.md, which the builder regenerates daily.
Films also go to the Internet Archive, where Nir already keeps his books, so they exist outside any one company.
The weekly letter: people who ask for it by email are kept in a private, git-ignored list; the builder prepares the NEWSLETTER text and Nir sends it from his own mail with the readers in blind copy.
Posts for particular communities. This part adds one section to the side dish hand-off: "=== OUTREACH ===", a short post written for one named community (people who run local AI, open-source Android, people of faith who think about technology, solo founders, comic readers, groups in Haifa). Each community gets its own honest entrance to the same story; never the same text everywhere. The builder cannot post and does not pretend to; it gives Nir the text and the address, one at a time. A post goes only where the community's own rules allow it, and never twice to the same place after a refusal.

## 10.10 Nothing goes out unseen

Before anything is published, the builder shows it to Nir and asks one question: "Publish?" The comic page, a film, a lesson, a post: all the same. On "yes" it publishes. This check also guards decision 0.7 n: nothing about Nir's girlfriend, no real voice cloned, no real person shown who did not ask to be.

## 10.11 The rhythm

Every evening:
1. The Captain's Log interview (Part 8, 8.9).
2. The comic hand-off, the answer, the page picture (Part 9).
3. "Publish?" Then the page goes to the site and the repository, and Nir sends the day's post where he posts.
Once per station, or once a week if a station is long: the side dish hand-off, then the song or film, the two lessons, the letter.
On a short day, only steps 1 to 3 happen. The comic never skips a day because the side dish is late.

## 10.12 Where the big files live

A shared folder named silver-tongue-files, copied between the two computers by the Syncthing that is already installed, with the subfolders voices/, songs/, films/, plates/ and masters/. The builder sets it up and gives Nir the few clicks Syncthing needs. Nothing in it is ever deleted.

## 10.13 Pitfalls

a. The graphics memory. A song tool, a video tool and a speech tool cannot share a card. One at a time, and never on the laptop while Live is being tested.
b. The desktop has 12 GB of graphics memory. Choose the video models and settings that fit it, and use the laptop's Windows side for the heavier ones when the laptop is free.
c. A generated picture with balloons must not be animated; the letters melt. Animate only clean pictures.
d. cut_panels.py depends on clean white gutters. If a page defeats it, ask Nir to say how many panels there are and where, and keep going.
e. A film without sound, or with voices drowned by music, is the most common fault. Check every film by program: it has a sound track, and the voices are louder than the music.
f. Do not let any tool's output overwrite an earlier output. Every file name carries the episode number and a take number.
g. The series must never wait for a tool. The moving comic can always be made.

## 10.14 Tests

S1. story/book/tools.md has an entry for every tool in 10.2, each with its word of status and, where it works, an example that ran.
S2. A song is made from sample lyrics through a tool's API, with no human click, and the file plays.
S3. One line is spoken twice in the same character's voice from its reference; both files exist and have sound. Nir listens once and says whether it is the same voice.
S4. cut_panels.py on the first comic page finds as many panels as the script has, in reading order.
S5. The moving comic of episode 1 is assembled. A program confirms its length, its two sizes, and that it has sound.
S6. One generated shot of a few seconds is made by a WanGP video model from a clean picture. Record which model, which machine and how long it took.
S7. The episode page opens from the local export, the feed is valid, and the preview tags are present.
S8. A lesson appears in each of the two Moodle categories. Running the script again creates no duplicate.

END OF PART 10
