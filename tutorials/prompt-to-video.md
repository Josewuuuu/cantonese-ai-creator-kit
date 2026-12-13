# Prompt to Video｜由 Prompt 生短片嘅流程

How to go from a text prompt to a short AI video with the same face in every clip. The workflow matters more than the tool.

## Know the ceiling first

Before generating anything, be honest about what current tools do:

- About **10 seconds per generation**. Longer videos are segments joined together, and joins can jump pose.
- The tool **cannot see your reference clip** — it imitates from your image plus text. It is not frame-accurate video-to-video recreation.
- Faces drift. The fix is process, not luck: lock a still first, verify it, then animate.

Saying this up front saves the most common disappointment: expecting a perfect copy.

## Step 1 — Lock the identity still

Generate or choose **one** clean reference image and treat it as the identity standard:

- Same face, same hair colour and length in every later prompt. Describe them identically each time — copy-paste the identity sentence, do not retype it from memory.
- Light brows if that is the look; state it, because tools default darker.
- No microphone, no hair tie on the wrist, unless the scene needs them.
- Match the aspect ratio to the final video (9:16 vertical, 16:9 horizontal) by cropping the reference first — asking a tool to change ratio mid-generation distorts framing.

Verify the still against the reference feature by feature before animating. A wrong still makes a wrong video, expensively.

## Step 2 — Write the video prompt in layers

One prompt, five layers, always in this order:

1. **Identity** — "the exact same woman as the reference image, same face, long straight vivid purple hair, light brows"
2. **Action** — one action only: "walks slowly toward camera, then smiles". Two actions in 10 seconds reads as chaos.
3. **Scene** — place, props, background behaviour ("background stays still" if the camera must not drift).
4. **Camera** — "static camera", "slow push-in", "handheld". If you do not say it, the tool chooses, and it loves pushing in.
5. **Sound and limits** — "music only, no voice, no speech" for silent clips; state duration and ratio.

Example (vertical, café):

> The exact same woman as the reference image, same face, long straight vivid purple hair, light brows, no microphone. She sits at a café table, lifts a cup, smiles at camera. Warm afternoon light, background stays still. Static camera, vertical 9:16, 10 seconds, music only, no voice.

## Step 3 — Generate one segment, check frames

Generate a single 10-second segment. Then actually look:

- Extract frames at start, middle, end. Compare face, hair colour/length, brows, hands, outfit against the reference still.
- Check the things prompts get wrong quietly: extra fingers, text on signs melting, background moving when it should be still, camera pushing in uninvited.
- If the face drifted, fix the still or the identity sentence — do not just re-roll hoping.

## Step 4 — Join segments (only if you need longer)

- End segment 1 on a neutral pose; start segment 2 from that exact frame as its reference image. This reduces the pose jump at the join, but does not erase it — check the seam frame by frame and say so honestly.
- Keep one original-size master file. Make smaller copies only when asked.

## Step 5 — Sound and finish

- Music only, no narration, unless a voice line is specifically wanted — then record/generate the voice separately and mux it in, so you control timing.
- Burn subtitles in only when the platform needs them; keep a separate `.srt` as the editable source.
- Label AI-generated content where the platform asks. It protects the account and costs nothing.

## Checklist before publishing

- [ ] Face matches reference in first, middle, last frames
- [ ] Hair colour and length unchanged, brows light
- [ ] No microphone / hair tie sneaking in
- [ ] Ratio correct, background behaviour as intended
- [ ] Joins checked, jumps flagged honestly
- [ ] Music only (or voice exactly as ordered), AI disclosure set

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
