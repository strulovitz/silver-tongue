# 03. A sound the reader can recognize with the screen off

## Composer's bench

Design study, not an episode deliverable. The anthem needs a fragment a listener can remember when it returns without words under a scene. Give it one physical origin: the interval between two taps on a dark window. Start with a single source on one side of the room. A second source answers from farther away, a little late. By the refrain, the listener should recognize the two taps as the beginning of a tune. The increase in scale is in the number of distinct sources, not just a louder master.

Working melodic exercise: 4/4, 96 beats per minute. Eight bars occupy twenty seconds. In D minor play D4 for one beat, leave one empty, F4 for one, A4 for one. Next bar hold G4 two beats, F4 one, E4 one. On the repeat let a distant voice answer D4 where the rest used to be. Leave the first resolution unfinished; give the answering instrument the low D. Transpose to the chosen voice. The shape and rest matter more than the key. A text music tool may not reproduce notes. When a take has the right human quality but misses the motif, record the motif as a separate original instrumental stem rather than claiming seed control. Label the actual keeper, including the tool and take. Use the selected recording, not a new generation, to cut the recurring ident.

### Lyric development exercise

    [verse]
    The last bus folded up its doors.
    The harbor put its cranes to bed.
    I tapped a nail against the glass
    to hear a voice outside my head.

    [answer]
    Two taps back.

    [refrain]
    Leave one light on across the water.
    I'll know which window's yours.
    A little square of kitchen gold,
    then two, then whole floors.

This is an original meter test, not the official song, a claim about Nir's evening or an approved side-dish answer. Stress TAP, GLASS, BACK. Try singing “then two” into a full bar of space. If the singer rushes, remove syllables before slowing the entire track. The lyric should work without the words cloud, future, destiny or revolution. A kitchen light can carry more meaning than all four.

### Three takes with a real question each

Lock the lyric and approximate duration. Keep the following as direction, not pretend API parameters. Translate into the tested fields of the installed tool after the survey.

1. Intimacy: close dry low lead, gentle picked strings, two knocks on wood, electric bass entering only on the answer. No massed voices until the last refrain. Question: does the silence feel like waiting for a person?
2. Distance: same lead register, glassy short synth, harbor ambience disappearing under the first word, an answering voice with a different room sound. No drum fill over the two taps. Question: can we point to the answering window with our eyes shut?
3. Community: same motif on alternating instruments, ordinary unison voices entering one by one, no virtuoso solo, instruments dropping away before the last answer. Question: will people remember their part after one hearing?

Nir listens to the same passage and approximate playback level, without model labels. Keep the decision in words: time in, time out, what to keep, what distracts. Do not count votes from models. If no take works, identify whether the fault is diction, melodic contour, register or arrangement. Change only that variable. No unattended reroll loop.

## Casting without impersonation

Use invented voices. Audition every voice with the same three texts so the test measures sound, not the strength of a joke. “One light, across the water.” “Did you say fifteen, or fifty?” “No. Wait. There it is.” Save an unprocessed dry reference; effects belong to a mix, not the character identity. Never reuse a real voice sample. A character who resembles the author on paper need not sound like him.

- Q4: compact adult speaking voice, alert rounded vowels, clean consonants, slightly breathless on long thoughts. No baby talk. Tries to earn the listener's confidence. Let the tiny relay click arrive after he finishes thinking, never on every syllable. In a serious scene remove the click.
- Seeker: audible readiness to start the next task. Light high-mid placement, short nearly equal groups, small optimistic rise on the last noun. No sleepy or confused affect when reporting a failure; he believes a good report is useful. His sound is the end of a wrench on the desk, not a constant mechanical loop.
- Architect: calm lower middle, measured opening, a very small delay before the decisive word. The comedy is in an immaculate explanation meeting the wrong scale of problem. Thin the ambient bed when memory fades rather than distorting intelligibility.
- Nir's drawn counterpart: relaxed conversational baritone, smile audible before the retort, acceleration as a new idea takes over, sudden plain stillness when the stakes change. Give him room to listen. The live Devlog is a different lane and uses the author's own recording.
- Father's Voice: dry, near, no visible source. A short remark at speaking volume. No character impression. The sound can arrive from the left but must survive a mono phone speaker.
- Cloud: reassuring service diction, full bandwidth, unhurried and entirely reasonable. No villain growl. Keep the same politeness when the city stops listening. Contrast its immaculately quiet background with the small real noises of the room.

## The sound editor's handoff

For each line keep: episode and take, panel, speaker, exact approved text, desired feeling as a verb, first possible start in milliseconds from shot start, last possible end, measured dry file duration, reference ID, selected take ID. A line crossing a cut is a deliberate exception; split the timing plan, not the word. Check names and numbers by listening. A transcription match cannot judge a misplaced emphasis.

Make separate stems: speech, room, effects, music. Work at one sample rate, normally 48 kHz for film. Keep an untouched copy of each master. Solo the dialogue; then listen to music alone; then bring it under the same words. Measure energy over the same voiced windows, not over a minute with long pauses. If dialogue disappears beneath the song, lower the competing stem there first. Sweep the mono sum, check the beginning of every line and the last consonant before a cut. A missing stream, a silent stream and a buried voice are three different faults.

Read-only media checks for an approved local render, substituting its path:

    ffprobe -v error -show_entries stream=index,codec_type,width,height,sample_rate,duration -of json film.mp4
    ffmpeg -hide_banner -ss 4 -t 3 -i speech.wav -af volumedetect -f null -
    ffmpeg -hide_banner -ss 4 -t 3 -i music.wav -af volumedetect -f null -

The last two commands compare the same three-second passage only if the stems start together. Save the printed mean and peak in the mix notes. If a stream is missing, repair assembly. If the speech stem itself is silent, return to the line asset. A program cannot establish that a joke landed. Nir's listening decision remains the last test.

## Tool survey that earns a working example

Create one entry per actual machine and operating system. Record exact version from the running tool, start/stop path from its own launcher, local interface, smallest manual or automated action, literal tested input with private details removed, measured time, output format, how to tell a completed result from a queued job, and how to stop. Check that a second attempt does not overwrite the first. Prove that the output opens; a successful HTTP reply alone is not a song. Mark unavailable tools untested and preserve the first exact error. Do not infer endpoints from a neighboring studio's port. Populate `story/book/tools.md` only from real observations. No tool is started by this chapter.
