# Color and Skin｜調色同皮膚細節

AI portraits fail in two predictable places: colour that drifts away
from the locked identity, and skin that turns to plastic. Both are
fixable if you know where they come from.

## Lock colour before you grade

- **Hair colour is identity.** Vivid purple under blue or neon light
  washes out to pale lavender — that is a different character. In the
  prompt, state the hair colour in every scene, and add "hair colour
  unchanged by lighting" for night and club scenes.
- **Brows stay light.** Generators darken brows against bright
  backgrounds. Write "light brows" explicitly; check the actual
  pixels, not the prompt.
- **White balance first.** Fix the overall cast (too blue, too orange)
  before touching saturation. Most "wrong skin tone" is wrong white
  balance.
- **One reference frame.** Grade one frame until face, hair and skin
  match the reference, then apply the same settings to the series.
  Grading each image separately guarantees drift across a set.

## Keep skin looking like skin

- **Generate at 720p or higher.** Upscaling a soft 480p face smooths
  skin into wax. Resolution first, upscale second.
- **Prompt for texture:** "natural skin texture, visible pores, fine
  facial hair, no beauty filter, no airbrushing". Without this, most
  models default to magazine-retouched plastic.
- **Avoid over-smoothing in post.** Denoise and "enhance" tools eat
  pores first. If you upscale (e.g. Topaz), run a detail-preserving
  model and a texture model and blend them — a single aggressive pass
  makes blush look like mesh and eyelashes go soft.
- **Blush and lip gloss** read as identity on many characters. Keep
  them consistent across scenes; losing the blush changes the face
  more than changing the outfit.
- **Check at 100% zoom:** pores present, eyelashes separate strands,
  no waxy forehead, no smeared jewellery text, fingers correct.

## Scene colour traps

| Scene | Trap | Fix |
|---|---|---|
| Neon / club blue light | Purple hair → pale lavender | State hair colour unchanged; warm the hair region back in post |
| Bright beach / snow | Brows darken, face blows out | "Light brows", expose for the face, sky can clip |
| Golden hour | Skin goes orange, identity drifts | White-balance on skin, keep saturation moderate |
| Office fluorescent | Green cast, tired look | Correct green first; never prompt "minimal makeup, flat light" unless you want exhausted |
| Night street | Face underexposed, noise | Add a practical light source in prompt (shop window, street lamp) |

## The Before/After rule

Never manufacture contrast by making the Before ugly. Same face, same
closed-lip smile, same makeup level on both sides — differ only in
hairstyle, outfit and light. A tired, bare-faced Before with a
toothy-grinning After changes the face shape and reads as fake.

## Checklist

- [ ] Hair colour and length match the locked standard in every frame
- [ ] Brows light, blush and lip gloss consistent with reference
- [ ] White balance fixed before saturation; one reference frame graded
- [ ] Skin texture visible at 100%: pores, lashes, no plastic smoothing
- [ ] Generated ≥720p before any upscale; upscale blended, not single-pass
- [ ] Before/After: same face both sides, no uglified Before

---

Free tutorial from Akit — no paywall on the basics. More free tutorials, prompts and open-source skills: [linktr.ee/akitreads](https://linktr.ee/akitreads)
