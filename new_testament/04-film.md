# 04. Edit before spending frames

Nir and his girlfriend love each other. Watch their scenes muted. Keep both the gesture and the answer in frame, even in a phone crop: she squeezes his hand and he squeezes back. A cut after only the first gesture can make mutual love look one-sided.

## Paper trailer made from the existing overview

This is a timing exercise for a local editor. It is not a production assignment or an announcement that a release exists. Sources are the numbered wide panels in `story/episodes/001/`. Use still crops only for these lettered pictures. Never feed a balloon or lettering to an animation tool. Do not pay for a moving shot to settle a question a still edit can answer.

0-4 seconds. Panel 1. Begin with the clock alone. Bring in the eyes staring across the desk. Keep the phone out of frame. Three hard ticks and an extra beat with none. The fourth beat is where the answer should have been.

4-9. Panel 1. Cut to the light reflected in Alex's face, then the phone inset. Hold only the relevant choice at reading size. Q4's existing line is enough. The audience must see that there is a choice, not a robot taking over a mouth.

9-15. Panel 2. The clapperboard strikes on the same screen location as the phone. Pull back into the rehearsal, then notice the suit. Keep tomorrow's clothes on the edge of frame. A soft rewind can carry the time change. Do not force all the holograms to be legible at once.

15-20. Panel 3. Start outside at the roof. Move down to the signal indicator and cut to the orange path from the bag. The sound of the threads bouncing is the final broad joke before the change of scale.

20-26. Panel 4. Hold on Seeker's tool and tilt up to the entire room. In a vertical edit, use two cuts instead of squeezing the team onto a phone. End with the white thread at the window. If time is too tight, lose an exchange, never speed the voices into a cartoon squeak.

26-32. Panel 5. Match the thread into the skyline. Drop the comic sound bed. Hold on the tiny warm patch below the immense shadow. No explanation of the whole system in this space. Let Nir's view of the stakes come from the approved text.

32-38. Panel 7. Match a candlelit cell to a home lit by a desk lamp. Center the hexagon at the same position in both crops. The second tap of the theme answers the first. This is the reader's bridge between isolated tasks and useful collective work.

38-43. Panel 8. Start with a worker, then reveal the higher tiers. Keep the motion upward. The split and the reunion need separate visual beats; do not add a second analogy.

43-48. Panel 10. The threads snap, then the warm windows. Hold a human detail, such as the baker's hand. This is the envisioned outcome, not documentary evidence of a business transaction. Label the sequence as the vision in release copy.

48-53. Panel 11. Reverse the scale: the skyline yields to the reader's fingertip. If the text and motion compete, stop moving. Give Q4 room for the line that invites a push.

53-57. Panel 12. The empty frame faces us. Leave just enough of the workshop in shot to catch the smoking phone. The Father's Voice can cut the grandeur down to size. Do not add an invented remark from him.

57-60. End card. Series name, verified address, one-friend sentence. No untested download button. Check readability on an actual small screen. If three seconds are inadequate borrow two from the workshop, don't shrink the type.

## Cutting daily pages

The companion `plates.py` handles horizontal rows independently, which allows a full-width last panel under paired panels. It reads EXIF orientation before taking coordinates. Remove the title and footer by naming the body rectangle in upright image pixels. Rectangles are left, top, right exclusive, bottom exclusive. For a hypothetical 1000 by 1600 upright source:

    {"layout":[1,2,2],"body":[0,120,1000,1500]}

Save a real measured spec locally, then use `python3 -m new_testament.plates page.png plan.json logs/crops-take-01`. Output is a new folder. If gutters are broken, override with `boxes` in reading order and the same layout. Refuse overlapping crops; a diagonal or inset panel needs a human mask or a whole-page hold. This is why continuous white gutters are part of art direction. The overview posters are already independent sources; do not run gutter detection over their internal diagrams.

At the first pass put each panel at its natural ratio inside the destination rectangle. If a source has width W, height H and target w,h, the fit scale is min(w/W,h/H). Crop only when you know the important rectangle. A face and its balloon belong in the same safe rectangle. If that is wider than the portrait frame, show the balloon and the response in separate held shots or return to the fitted composition. A portrait edition is a second edit, not an automatic center crop.

## Cue-sheet contract

`plates.timeline` accepts a list of dictionaries. Example of one independent five-second cut, checked with `length=5000`:

    {"source":"001/panel-01:bag","ms":5000,"lettered":true,"mode":"still",
     "voice":[[700,2400,"Q4","Psst. Pick one."]]}

Time zero belongs to this shot. The exclusive stop permits the next line to begin there. The checker rejects crossed voice windows, a missing source name, a generated shot with existing lettering, and drift in total duration. It does not know whether the audio is long enough or the source exists. Measure the accepted file; if the line overruns, shorten dead air, recut the shot or return the wording to the writer. Never invent dialogue to fill an undershoot.

## Movement brief, only after a clean plate exists

    Source: unlettered original plate with confirmed cast cards and no interface text. Lock viewpoint and silhouette. Allow exactly one action by the subject. Describe the initial pose, the single verb and the held final pose. Name the one background motion, if any. Preserve light direction, eye count, hand occupancy and cable endpoints. No change of camera side. No new writing. Leave a still head and tail for the cut. State duration and target orientation separately from artistic prose.

For a talking shot use a plate with an unobstructed face. Use only an invented character's designed sound. An object with no mouth does not need lip-sync: the gaze, a light pulse or a lean can carry the line. Test a single short passage before allocating the rest. Compare opening, midpoint and last frame side by side for a changed design. Reject drift, not merely a difference in texture. A moving comic cut remains available if the shot fails.

## Finish and restore

Keep `source -> crop -> shot -> assembly -> export` as five separately named things. Record source hashes, crop coordinates, frame rate, integer frame count, voice offsets, chosen take and actual duration. At 25 frames per second the 60-second exercise has 1,500 frames. Round cumulative cut positions once, then subtract adjacent positions; rounding each short shot independently accumulates drift. Confirm the last sound ends in the final picture, both orientation files have audio, captions agree with the spoken words and neither export overwrote a master. The end card must point to a real destination at approval time.
