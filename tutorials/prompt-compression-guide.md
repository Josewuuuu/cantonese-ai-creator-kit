# Prompt Compression Guide｜點樣壓縮提示詞唔走樣

Long prompts get truncated, ignored, or diluted. Compress to the limit your tool actually reads — and protect the parts that must not change.

## What to keep, in order

1. **Identity** — same person, same face, hair colour and length, light brows. This sentence goes first and never gets cut.
2. **Pose and framing** — half-body or full-body, camera angle, where the subject looks.
3. **Wardrobe** — one outfit, named plainly. Two outfits in one prompt means a blended outfit in the image.
4. **Scene** — place, time of day, one or two props maximum.
5. **Lighting and style** — photoreal, soft window light, colour palette.
6. **Negatives** — no microphone, no hair tie on wrist, no text, no watermark.

Cut adjectives before facts. "Beautiful, stunning, gorgeous, elegant" is four words doing one word's job; spend them on the face instead.

## The 1,000-character workflow

- Draft long, then compress to under 1,000 characters including any hashtags you must ship with the post.
- Count characters, not words — tools count characters. State the final count in your notes so the next edit starts from a known size.
- One subject, one action, one scene per prompt. If you need a second scene, that is a second prompt.
- Repeat the identity sentence verbatim across a set; paraphrasing it is how faces drift between posts.

## Before / after example

Before (bloated): a paragraph of mood words, three outfits, two locations, camera specs, film stock names.

After (~450 characters): "Same woman as reference, identical face, long straight vivid purple hair, light brows, closed-lip smile. Half-body, seated at a cafe table, cream knit top, holding a cup with both hands. Warm afternoon window light, photoreal, shallow depth of field. No microphone, no hair tie, no text."

Same image intent, half the length, and the identity lock survives truncation.

## Common failures

- **Face drift** — identity sentence was cut or paraphrased. Restore it word for word.
- **Tired "before" look** — words like "plain, no makeup, flat light" get exaggerated by generators. Describe the same face; change only hair, outfit and light.
- **Teeth grin rounding the face** — ask for a closed-lip smile when face shape matters.
- **Hair colour washed out** — blue or neon light desaturates purple hair. Name the hair colour again in the lighting sentence.

## Checklist

- [ ] Identity sentence first, verbatim across the set
- [ ] Under the tool's character limit, count recorded
- [ ] One outfit, one scene, one action
- [ ] Negatives listed (mic, hair tie, text)
- [ ] Generate one test frame and check the face before batching

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
