# Episode 002 | Picture 1 | Desktop comparison results

Prompt file: story/episodes/002/panel-01-prompt-01.txt
Source commit: 5f40bd31a6f8d9dc03ef4289515ecb0710a8bb0f
Studio: Locally Uncensored (LU), local text-to-image, ComfyUI 0.46 backend
Studio versions: 3.1.2 for the Qwen and Krea takes; 3.1.8 for both MiniMax takes (the app was
updated mid-session because 3.1.2 had no built-in workflow for MiniMax H3 Image; the update was
already downloaded by the app, no separate download was started for it).
Steering: Improve my prompt off. No negative prompt. No reference image. No style preset.
Aspect requested: 3:2 landscape (Width 1536 x Height 1024).
Batch size 1. Native HiRes off.
Quality presets: both Standard and High were run for every model, kept as separate takes.
Note: LU's Standard preset equals the numbers in the operator's local guide (Qwen 25, Krea 8,
MiniMax 6). The High preset sets Qwen 38, Krea 12, MiniMax 9.

## Qwen Image 2.1

- Exact model name displayed: Qwen Image 2.1 / Qwen-Image 2.1 (INT8)
- File: qwen-image-2-1-01.png
- Size: 1536x1024
- Seed: 1056326397
- Displayed settings: Steps 25, CFG scale 1.0, Width 1536, Height 1024, batch 1, Native HiRes off
- Time: started 2026-12-15 18:44:43 local; output file written 18:45:01 local (about 18 s). Model loading time: unknown
- First observation (Nir): a phantom leg, cut at knee level, floats to the left of his body in the image file (his right in picture space). It sits inside the frame, not at the frame edge. Behind Q4 the continuation of Nir's own leg is missing.
- Additional observed deviations:
  - Phantom leg cut at the knee, inside the frame.
  - Nir's own leg does not continue behind Q4; it is absent.
  - Q4 rendered as a tracked box robot with a tank-like lower body, not a dented grey laptop on two short legs.
  - "IDF" lettering on the shirt partly clipped by his body; star emblem present.
  - Leaflet box present bottom left; top leaflet tilted but not clearly curled toward viewer.
- Lettering check: number badge "1" present; title strip "THE WEATHERPROOF INVENTOR" present; caption "EARLIER, IN HAIFA." present; poster header "STRULOVITZ — THE MAGIC OF AI" present; balloon "EXPECTING A TYPHOON?" present and tail points to Q4; bottom caption "I THOUGHT OF EVERYTHING. ESPECIALLY THE RAIN." present.
- Other: HDR/atmosphere not judged. Poster intact, four-sheet grid readable, duct tape and drops present, sea port cranes and ships present, cloud present.
- Failures: anatomical errors (phantom leg cut at the knee, missing leg behind Q4), Q4 design deviation, IDF lettering clipped.
- Metadata check: PNG dimensions 1536x1024, text chunk holds only the ComfyUI prompt JSON (model names, prompt text); no user paths, account details or credentials found.
- Retry: none. Original kept as generated.

## Krea 2 Turbo | take 1, Quality preset Standard

- Exact model name displayed: Krea 2 / krea2 turbo int8 convrot
- File: krea-2-turbo-01.png
- Size: 1536x1024
- Seed: 152420649 (workflow value; UI displayed 152428649)
- Displayed settings: Steps 8, CFG scale 1.0, Width 1536, Height 1024, batch 1, Native HiRes off, Quality preset Standard
- Workflow check (from PNG metadata): KSampler euler/beta, denoise 1.0, ConditioningZeroOut as negative (empty negative prompt), no LoRA node used, EmptyLatentImage 1536x1024 batch 1
- Time: started 2026-12-15 18:58:00 local; output file written 18:58:05 local (about 5-7 s). No model loading delay observed.
- Download note: the UI warned about a 436 MB Krea style reference LoRA on first run. No download prompt appeared, and krea2_style_reference.safetensors is still not present in the loras folder. The generated workflow used no LoRA. No download was performed.
- First observation (Nir): the inset in the top right shows only the tip of a finger, and it is unclear what it is meant to be. In the Qwen image the inset showed a rope knot.
- Additional observed deviations:
  - Layout becomes three separate panels (poster panel, box panel, main scene panel) instead of one dominant picture with one small inset.
  - Nir is not tying the knot; both hands are open, no rope action.
  - Inset is a bare fingertip, not a close-up of the thumb holding the knot.
  - Colour and rendering are soft pastel, not the flat Franco-Belgian comic style with even black outlines.
  - Poster is small and partly behind the cabinet; four film motifs hard to read.
  - Rain drops on the plastic not evident.
  - Leaflet box and curled leaflet present.
  - Q4 is built like a laptop robot on short legs, closer to the brief.
  - "IDF" clearly visible on the shirt with the star emblem.
- Lettering check: badge "1" present; title strip present; caption "EARLIER, IN HAIFA." present; poster header present (small); balloon "EXPECTING A TYPHOON?" present near Q4; bottom caption "I THOUGHT OF EVERYTHING. ESPECIALLY THE RAIN." present.
- Metadata check: PNG 1536x1024, text chunk holds only the ComfyUI prompt JSON, no user paths or credentials.
- Retry: none. Original kept as generated.

## Qwen Image 2.1 | take 2, Quality preset High

- Exact model name displayed: Qwen Image 2.1 / Qwen-Image 2.1 (INT8)
- File: qwen-image-2-1-01-high.png
- Size: 1536x1024
- Seed: 887989086 (workflow value; UI displayed 887989886)
- Displayed settings: Steps 38, CFG scale 1.0, Width 1536, Height 1024, batch 1, Native HiRes off, Quality preset High
- Workflow check: KSampler euler/simple, denoise 1.0, empty negative, no LoRA
- Time: started 2026-12-15 19:15:31 local; output file written 19:15:50 local (about 19 s)
- First observation (Nir): no phantom leg and no cut leg this time, but the balloon is spoken by Nir, not by Q4.
- Additional observed deviations:
  - Balloon "EXPECTING A TYPHOON?" points at Nir; Q4 stands by the poster instead of leaning under his elbow.
  - Inset correctly shows the thumb holding the rope knot.
- Lettering check: badge, title strip, "EARLIER, IN HAIFA.", poster header, balloon, "IDF" and the bottom caption are all present.
- Metadata check: PNG 1536x1024, no user paths or credentials in the text chunk.
- Retry: none. Kept as generated.

## Krea 2 Turbo | take 2, Quality preset High

- Exact model name displayed: Krea 2 / krea2 turbo int8 convrot
- File: krea-2-turbo-01-high.png
- Size: 1536x1024
- Seed: 1223897342
- Displayed settings: Steps 12, CFG scale 1.0, Width 1536, Height 1024, batch 1, Native HiRes off, Quality preset High
- Workflow check: KSampler euler/beta, denoise 1.0, empty negative (ConditioningZeroOut), no LoRA
- Time: started 2026-12-15 19:09:03 local; output file written 19:09:15 local (about 12 s)
- First observation (Nir): looks the same as the Standard take.
- Additional observed deviations: same three-panel layout, same fingertip inset instead of the knot, no rope action by Nir, pastel rendering.
- Metadata check: PNG 1536x1024, no user paths or credentials in the text chunk.
- Retry: none. Kept as generated.

## MiniMax H3 Image | take 1, Quality preset Standard

- Exact model name displayed: MiniMax H3 Image / minimax h3 image pruned int8 convrot
- File: minimax-h3-image-01.png
- Size: 1536x1024
- Seed: 1749848033
- Displayed settings: Steps 6, CFG scale 1.0, Width 1536, Height 1024, batch 1, Quality preset Standard
- Workflow check: LU built-in workflow (8 nodes) after the 3.1.8 update: UNETLoader, CLIPLoader
  (qwen3vl_32b_minimax_h3_nvfp4_awq), VAELoader (minimax_h3_image_vae_fp16), MiniMaxH3ImageConditioning
  with the prompt verbatim, ConditioningZeroOut negative, KSampler euler/simple, no LoRA, no prompt
  expander, no reference images
- Time: started 2026-12-15 20:03:05 local; output file written 20:03:16 local. Model loading: unknown
  (no separate loading phase visible to the operator)
- First observation (Nir): the lettering is very small, and the balloon comes from Nir, not from Q4.
- Additional observed deviations:
  - Text in all captions and the poster is very small relative to the frame.
  - Balloon tail points to Nir; Q4 stands small at the left, near the poster.
  - Poster is small and partly behind Nir; the four film motifs are hard to read.
  - Inset shows a hand holding the knot, but less clearly than in Qwen.
  - No phantom leg; anatomy is otherwise plausible.
  - Lettering present: badge "1", title strip, "EARLIER, IN HAIFA.", poster header, balloon, "IDF",
    bottom caption.
- Metadata check: PNG 1536x1024, no user paths or credentials in the text chunk.
- Retry: none. Kept as generated.

## MiniMax H3 Image | take 2, Quality preset High

- Exact model name displayed: MiniMax H3 Image / minimax h3 image pruned int8 convrot
- File: minimax-h3-image-01-high.png
- Size: 1536x1024
- Seed: 473659471
- Displayed settings: Steps 9, CFG scale 1.0, Width 1536, Height 1024, batch 1, Quality preset High
- Workflow check: same LU built-in workflow; KSampler euler/simple; conditioning size 1536x1024
- Time: started 2026-12-15 20:06:59 local; output file written 20:06:54 local (operator reported
  start after the file was already written; exact start time unknown)
- First observation (Nir): the balloon now comes from Q4, but Q4 floats in the air; the hands with the
  knot are even less clear than in the Standard take; the lettering is still very small.
- Additional deviations:
  - Q4 is not standing on the pavement; it floats.
  - The knot close-up is less legible than take 1.
  - Small lettering again.
- Metadata check: PNG 1536x1024, no user paths or credentials in the text chunk.
- Retry: none. Kept as generated.

## Reference-image path (not part of this comparison)

The saved ComfyUI workflow MiniMax_H3_Image_INT8_12GB.json is the reference/edit variant. Its nine
LoadImage nodes all point to 01_Elena.png, which is not present in ComfyUI\input (only example.png is
there). With the 3.1.8 update, LU brings its own MiniMax H3 Image workflow and Edit support, so no
hand-editing of the old file was done. The old file was left untouched.

