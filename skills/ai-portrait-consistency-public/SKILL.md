---
name: ai-portrait-consistency-public
description: Generate AI portrait images and short clips that keep the same face, hair colour and hair length across scenes. Use when a creator needs one consistent AI persona for posts, covers or product demos. 同一張臉唔走樣。
---

# AI Portrait Consistency (Public Edition) — 同臉唔走樣

Keep one AI persona recognisable across every image and clip. The method
is identity-first: lock the face before styling the scene.

## Inputs to lock first

- One reference image the creator chose. Work from that exact base;
  never swap in a "similar" one.
- Hair: colour, length, straight or wavy — write it down, it drifts first.
- Brows: light or dark. Say it explicitly; generators default darker.
- Signature details: earrings, necklace, blush, lip finish. Note which
  ones must survive and which are scene dressing.
- Removals: hair ties on wrists, microphones, logos — list what must
  NOT appear unless the scene asks for it.

## Hard rules

1. Same face, same hair colour, same hair length in every output.
   Everything else — outfit, pose, scene, lighting — may change.
2. State the tool ceiling before generating: clip length (often ~10s),
   resolution, whether it can see a reference clip (usually it cannot;
   it imitates from a still plus text), and that joins can jump pose.
3. Verify frame by frame against the reference: face shape, brows,
   hair colour under the scene light, hands, feet, outfit details,
   text on props. "Looks like the same person" is not verification.
4. A failed combination is not retried with rewording. Change the
   approach or stop and ask.
5. Keep superseded versions. A redo starts from the version the creator
   chose, never from a fresh generation.
6. Label AI-generated imagery wherever the platform requires it.

## Prompt structure

Write every prompt in five layers, in this order:

1. **Identity** — "the exact same woman as the reference photo, same
   face, same features, do not change her identity"
2. **Hair** — colour + length + texture, repeated every time
3. **Wardrobe** — outfit, conservative/elegant/cute as the brief says
4. **Scene and pose** — place, half-body or full-body, pose, expression
5. **Light and style** — photoreal, lighting direction, colour mood

Example skeleton:

```text
Photoreal portrait of the exact same woman as the reference image,
same face and features, long straight vivid purple hair, light brows,
no hair tie on wrist, no microphone. [Wardrobe]. [Scene, pose,
expression]. [Lighting]. Natural skin texture, sharp focus.
```

## Known failure modes

- "No makeup / plain" prompts make the face look tired and older.
  For before/after boards, keep the same beautiful face both sides and
  change only hair, outfit and light.
- A wide teeth grin rounds the face. Closed-lip smile holds identity.
- Blue or neon light washes purple hair to lavender. Check hair colour
  in the actual pixels, and correct in the prompt ("hair stays vivid
  purple under blue light").
- Text on necklaces, signs and book covers deforms. Avoid enlarging
  those areas in crops; keep text large and simple or leave it out.
- Square output when the brief was vertical. State the aspect ratio in
  the prompt and crop the reference to that ratio first.

## Set rules for a batch

- Mix half-body and full-body, vary pose, expression, outfit and place.
  Four identical poses is a failed set even if the face holds.
- If a set needs redoing, redo the whole set so the series matches.
- Deliver original-size files, one version per piece, named clearly.

## Checklist before sending

- [ ] Face matches reference feature by feature
- [ ] Hair colour and length unchanged, texture as briefed
- [ ] Brows the right shade
- [ ] No hair tie, no microphone, no stray logos
- [ ] Hands and feet complete, outfit details correct
- [ ] Aspect ratio and composition as briefed
- [ ] AI labelling noted for the platform

---

Free skill from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
