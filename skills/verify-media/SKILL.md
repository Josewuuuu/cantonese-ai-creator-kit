---
name: verify-media
description: Verify AI-generated images and videos frame by frame against identity constraints and scripted beats before delivery or publishing.
---

# Verify Media｜出圖出片前逐格驗證

## Rules
- State the tool ceiling before generating: duration, resolution, aspect ratio, whether it can see a reference clip, and that separate segments join with pose jumps. Imitation is not frame-accurate recreation.
- Verify against actual pixels, never against the prompt. A prompt saying "long straight hair" proves nothing.
- Confirm the exact versioned filename before sending. Never resend from memory of file size.
- Keep superseded versions. A redo starts from the version the owner chose, not a fresh generation.
- Name flaws before strengths in the delivery note.

## Identity check (every frame)
1. Face matches the reference: eyes, brows (light, not dark), nose, lips, face shape.
2. Hair colour and length match the locked standard; watch blue/neon light washing colour out.
3. No unwanted props: no microphone unless scripted, no hair tie on wrist, no deformed jewellery text.
4. Hands and feet complete, correct count, no fused fingers.

## Script check (every beat)
1. Inside/outside, day/night, camera position match the script — especially "from inside looking out" shots.
2. Figure count, positions, floor numbers, clock times, nameplates and phone orientation match.
3. Text printed on images (times, titles) matches the narration transcript exactly, not proportional estimates.
4. For video: check the first frame, last frame, and every join between segments for pose jumps.

## Delivery
- One original-size file unless a smaller version is requested.
- Report: filename, dimensions, duration, what was verified, and every flaw found — including ones you could not fix.
- If a generation fails an integrity check, do not reword and retry the same combination.

---

Free skill from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
