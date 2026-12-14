# Voice Cleanup｜錄音去噪同修聲

A clean voice track is mostly good recording habits, not magic plugins.
Cleanup can rescue a decent take; it cannot invent a good one. Work in
this order: record well, cut the obvious problems, then process lightly.

## Record to need less cleanup

- Quiet room, soft surfaces. A wardrobe full of clothes beats a tiled
  bathroom every time.
- Mic 15–20 cm from the mouth, slightly off-axis so plosives (p, b, t)
  miss the capsule. Headphones on, always — you hear problems while you
  can still re-take.
- Record 10 seconds of room tone before you speak. You will use it for
  noise reduction and for filling edits.
- Watch levels while recording: peaks around −12 to −6 dB. Clipping
  cannot be cleaned up afterwards.

## The cleanup chain (in order)

1. **Edit first.** Cut long pauses, breaths that distract, mouth clicks
   and mistakes before any processing. Processing an unedited take
   bakes the problems in.
2. **Noise reduction, gently.** Sample the room tone, reduce by 6–10 dB.
   More than that and the voice turns watery and robotic — a little
   room tone sounds more natural than silence with artefacts.
3. **High-pass filter at 70–90 Hz.** Removes rumble, desk thumps and
   air-con hum without touching the voice itself.
4. **De-ess if needed.** Harsh sibilance (s, sh, ts) is common with
   phone mics and AI voices. Reduce only the harsh band, only when it
   actually hurts on phone speakers.
5. **EQ: subtract, don't boost.** Cut mud around 200–400 Hz if the
   voice sounds boxy. Boosting treble to fake clarity adds hiss.
6. **Compression, light.** 2:1 to 3:1, slow attack, just to even out
   loud and quiet sentences. Heavy compression pumps the room noise up
   between words.
7. **Loudness last.** Normalize to about −14 LUFS for YouTube, true
   peak at or below −1 dB. Check on a phone speaker at half volume —
   every word should survive.

## AI narration cleanup

Generated voices have their own failure modes:

- **Breaths and gasps** between chunks: trim or fade them; a gasp every
  sentence sounds like the narrator is drowning.
- **Chunk joins:** generate in 30–50 character pieces, then check every
  join for level jumps and cut-off syllables. Crossfade 10–30 ms.
- **Misreadings:** transcribe the finished audio and diff it against
  the script. Fix the sentence, not the whole episode — keep chunk
  files so one sentence can be regenerated alone.
- **Pace:** if it sounds rushed, slow the whole track 5–10% rather
  than inserting artificial pauses everywhere.
- Disclose AI narration on the video and in the description.

## Free tools that do this

- **Audacity** — noise reduction, EQ, compression, loudness; enough
  for the whole chain above.
- **ffmpeg** — batch loudness (`loudnorm`), high-pass, silence
  trimming; good for repeatable episode pipelines.
- **Descript / CapCut** — text-based editing for cutting pauses fast.

## Checklist

- [ ] Room tone recorded, levels peaked −12 to −6 dB, no clipping
- [ ] Edited before processing; distracting breaths and clicks cut
- [ ] Noise reduction ≤10 dB, no watery artefacts
- [ ] High-pass 70–90 Hz, mud cut, no treble boosting for fake clarity
- [ ] Light compression, room noise not pumping between words
- [ ] −14 LUFS, true peak ≤ −1 dB, checked on a phone speaker
- [ ] AI voice: joins checked, transcript diffed, narration disclosed

---

Free tutorial from Akit — no paywall on the basics. More free tutorials, prompts and open-source skills: [linktr.ee/akitreads](https://linktr.ee/akitreads)
