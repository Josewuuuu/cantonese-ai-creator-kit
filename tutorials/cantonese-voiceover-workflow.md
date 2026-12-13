# Cantonese Voiceover Workflow｜廣東話旁白流程

How to produce a Cantonese narration track that sounds natural, stays in sync
with your images, and does not fall apart on a long script. Written for
faceless channels: one consistent voice, no on-camera recording required.

## 1. Write for the ear, not the page

- Short sentences. One idea per sentence, one breath per line.
- Colloquial Cantonese reads better aloud than formal written Chinese.
  Write the script the way you would actually say it, then check it in
  Traditional Chinese characters.
- Mark pauses in the script itself: a line break for a short pause, a blank
  line for a longer one. Do not rely on the TTS engine guessing.
- Numbers, dates and English names: spell out how they should be read
  (e.g. write the reading next to the term the first time), because engines
  guess wrong on mixed-language text.
- Never repeat the same catchphrase or structural beat in every episode.
  Vary openings, transitions and closings, or the channel sounds templated.

## 2. Pick a voice route and lock it

Three common routes, in order of control:

1. **Your own recording + voice conversion** — record in Cantonese, convert
   female-to-female (or same-register) so your real voice never goes public.
   Best pronunciation, most work.
2. **Cloned voice model** — train or clone from a clean 40–90 second sample.
   Short samples (under ~10 seconds) usually sound wrong; longer, clean,
   single-speaker samples clone far better.
3. **Stock Cantonese TTS** — fastest, but check it is really Cantonese.
   Many engines labelled "yue" or "zh-HK" quietly fall back to Mandarin.
   Test with a sentence full of Cantonese-only words before committing.

Whichever route: generate a 30-second test with your real script first and
listen to the whole thing. A clean short sample proves nothing about a
seven-minute track.

## 3. Synthesise in chunks, verify every chunk

- Split the script into chunks of roughly 30–50 characters (one or two
  sentences). Long single-pass synthesis drifts in pace and pitch.
- Generate chunk by chunk, then join with short, capped pauses
  (around 0.1–0.2 seconds) so the rhythm stays even.
- Verify by transcription: run the finished audio through a speech-to-text
  pass and diff it against the script. Misread characters (similar-sounding
  words are the usual suspects) show up immediately in the transcript.
- Keep a list of words your engine always misreads. Fix them by respelling,
  swapping in a synonym, or re-generating that chunk — do not ship a known
  misreading hoping nobody notices.
- If one chunk sounds off, regenerate that chunk only. Random bad chunks
  happen even with a good model; a fresh take usually fixes it.

## 4. Sync narration to images

- Build the timing sheet from the actual narration transcript, sentence by
  sentence. Never estimate image times proportionally from total duration —
  printed times on images will end up wrong.
- One image per story beat. If a beat has no image, the narration is carrying
  dead air; if an image has no beat, cut it or write the beat.
- Check the first and last seconds: cover image holds a few seconds, end
  card holds long enough to read.

## 5. Audio finishing

- Normalise loudness to about −14 LUFS for YouTube; check peaks do not clip.
- Gentle de-breath / noise reduction, but do not over-process — artefacts
  sound worse than a little room tone.
- Music only under narration, low enough that every word is clear on a phone
  speaker. Generated short clips: music only, no extra human voice, unless
  the voice is the point of the clip.
- Export WAV for editing, AAC in the final MP4. Keep the chunk files so a
  single bad sentence can be replaced later without redoing the episode.

## Checklist

- [ ] Script written in spoken Cantonese, pauses marked, readings noted
- [ ] Voice route tested on a real 30-second script excerpt
- [ ] Chunks of 30–50 characters, pauses capped, joins inaudible
- [ ] Transcript diffed against script; misreadings fixed
- [ ] Timing sheet from the transcript, not estimated
- [ ] −14 LUFS, no clipping, music under the voice
- [ ] AI narration disclosed on the video and in the description

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
