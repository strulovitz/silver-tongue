# SILVER TONGUE - THE BIBLE
# PART 2 OF 12 - THE DESK (PREPARING AN EVENT ON THE PC)

## 2.1 Purpose

The Desk is where our guy sits the evening before. He describes the conversation, pastes his material, starts the simulations, watches them play, and reads the Forecast. It is a local web page served by a small Python server on his own computer. Nothing in it is reachable from outside the computer.

Start it with:  python -m desk      (it opens the browser at http://127.0.0.1:8770)

## 2.2 Technology

Server: Python with FastAPI and uvicorn. The same two packages are used by Live (Part 3), so the whole project has one web stack.
Page: plain HTML, CSS and JavaScript files in desk/static/. No framework, no build step, no CDN. The page talks to the server with fetch().
The server binds to 127.0.0.1 only.
The Desk never calls a model itself. It starts the Engine as a separate process and reads the Engine's files.

## 2.3 The screens

Screen 0, the notice (first start only). Plain text, one button "I understand". The exact text:
"Silver Tongue listens to conversations you take part in and suggests what you could say. Nothing is recorded to disk and the text of a conversation is deleted when you end the session. You are responsible for how you use it. Laws about listening to and recording conversations differ from place to place; know the law where you are. Use it for good."
The acceptance is stored in config/accepted.txt.

Screen 1, home. The list of events, each with its title and one word of status: Draft, Simulating, Stopped, Ready. A button "New event". A link "Settings". At the top, one line showing which event is active for Live and whether Live is running (Part 3).

Screen 2, the event form.
- Title.
- Kind of conversation: Meeting or Date (this is the tone set; the list comes from config/tones.json).
- "What do you want from this conversation?" A large text box. Saved as goal.txt.
- "Who will be there, and what do you know about each?" A large text box. Saved as people.txt.
- "Paste anything that helps." Any number of boxes, each with a short name and a large text area: emails, documents, notes, profiles. A button to upload .txt and .md files as well. Each is saved as a file in sources/.
- Depth, in words: Quick, Normal, Deep.
- The cloud line (2.5).
- Buttons: Save, Start simulations, Delete event.

Screen 3, the simulations in progress.
- The progress lines from status.json, newest at the bottom.
- The run viewer: the run being played now, turn by turn as it is written, each speaker's name in its own color, one bubble per turn. Our guy's bubbles on the right, everyone else's on the left.
- Calls and tokens used so far.
- A button "Stop". Stopping is clean and the job can be continued later with "Continue".

Screen 4, the event when Ready. Four tabs.
- Forecast: headline, the short summary, the forecast, what to expect from each person, three things to do, three things not to do, how to open.
- Lessons: the final list.
- Runs: every run in the run viewer, with the Coach's outcome and turning points beside it.
- Lines: every moment, with its cue, its situation, its four lines, and the best tone marked. These are the answers the live model will choose from.
- Buttons: "Make this the active event", "Export Cheat Sheet" (downloads cheatsheet.json), "Add material and simulate again".
Home also has "Import Cheat Sheet", for when the simulations ran on another computer than the one that goes into the bag.

Screen 5, settings.
- The OpenRouter key. Shown masked. Written to config/settings.env.
- One model line per role (Director, Stage manager, Avatar, Coach, Live) and the cast list. Each is a text field with a "choose" button that lists the models from OpenRouter's live model list.
- A button "Test" that runs llm_ping for every role and shows, per role, the model, the seconds, and one word: works or failed.
- The spending guard limit.
The Live line names a model on this computer (Part 3). The presets are added to this screen in Part 6.

The run viewer is also what Nir films for the series. Make it readable from a camera: large type, dark background, strong colors.

## 2.4 Depth

event.json gains one field: "depth": "quick", "normal" or "deep". The Engine reads it and sets its own counts:
quick: 1 round of 2 runs, at most 16 turns.
normal: the counts in settings.env.
deep: 3 rounds of 6 runs.
This is the only change Part 2 makes to the Engine besides the stop file (2.6).

## 2.5 The cloud line

Above the Start button, always visible, one sentence built from the settings:
If any Engine role points to a server that is not this computer: "The simulations will run on <host of the base URL>. What you pasted will be sent there."
If every Engine role points to this computer: "The simulations will run on this computer. Nothing leaves it."
The Desk decides this by looking at the base URLs: localhost and 127.0.0.1 are this computer; anything else is not.

## 2.6 The server (desk/server.py)

    GET    /api/events                      list: id, title, status
    POST   /api/events                      create from the form; returns the id
    GET    /api/events/{id}                 the input: event.json, goal, people, source names
    PUT    /api/events/{id}                 save the form
    DELETE /api/events/{id}                 delete the whole folder
    POST   /api/events/{id}/sources         add one source {name, text}
    DELETE /api/events/{id}/sources/{name}
    POST   /api/events/{id}/start           start or continue the Engine for this event
    POST   /api/events/{id}/stop            ask the Engine to stop
    POST   /api/events/{id}/again           delete work/ and cheatsheet.json so a new job can start
    GET    /api/events/{id}/status          status.json
    GET    /api/events/{id}/runs            the list of run files
    GET    /api/events/{id}/runs/{name}     one run file, with its Coach report if it exists
    GET    /api/events/{id}/cheatsheet      cheatsheet.json
    POST   /api/events/import               upload a cheatsheet.json; creates a Ready event
    POST   /api/events/{id}/activate        writes the id into config/active_event.txt
    GET    /api/settings                    the settings, with every key masked
    PUT    /api/settings                    write settings.env
    POST   /api/settings/test               llm_ping for every role
    GET    /api/models                      OpenRouter's model list, passed through

Event id: the title in lower case with dashes, plus the date and time, for example "thursday-budget-review-20261214-2130".
Start: the server launches "python -m engine.simulate <id>" as a child process and remembers its process id in work/engine.pid. Only one Engine job runs at a time; a second Start is refused with a plain message.
Stop: the server creates the empty file work/STOP. The Engine checks for this file before every model call; when it sees it, it saves, deletes the file, and exits. Add this check to the Engine.
Status: an event is Draft when it has no work/ folder, Simulating when engine.pid names a living process, Ready when cheatsheet.json exists, Stopped otherwise.
The run viewer reads the run file every two seconds while the status is Simulating.

## 2.7 Pitfalls

a. Do not build a single-page-application framework. Five screens of plain HTML are enough and can be fixed by any model.
b. The key must never be sent back to the page in full, and never be written to a log.
c. A source can be very long. Send it in the body of a POST, never in a URL.
d. If the server is restarted while the Engine runs, the Engine keeps running. On start, the server reads engine.pid and shows the true status.
e. Deleting an event must delete everything, including work/. This is a privacy promise.
f. Text pasted by the user is shown back as text, never inserted as HTML.
g. PDF and Word files are not read in this version. The form says: "Paste the text."

## 2.8 Tests (the builder runs these alone)

desk/test_desk.py uses the API only, with the requests package.
D1. Start the server. Create an event with the sample-meeting content and depth quick. Start it. Poll the status until Ready. Fetch the cheat sheet and check it passes the Engine's validators.
D2. Start a normal job, stop it after the first run, check the status is Stopped, continue it, check it finishes without repeating finished steps.
D3. Export the Cheat Sheet, delete the event, import the file, check a Ready event exists with the same forecast headline.
D4. Settings test returns "works" for every role. The settings answer contains no full key.
D5. Open each screen in a headless browser and save a screenshot to logs/desk/. Look at each screenshot and confirm nothing overlaps and all text is readable.

Then give Nir this list, exactly:
1. Double-click the Silver Tongue icon.
2. Click "New event". Type a title.
3. Fill the two large boxes in your own words.
4. Choose "Quick". Click "Start simulations".
5. Watch the run viewer until the status says Ready, then read the Forecast tab.
6. Tell the builder, in your own words, anything that confused you.

Milestone A5 is reached when D1 to D5 pass and Nir has done the list once.

END OF PART 2
