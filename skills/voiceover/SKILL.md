---
name: voiceover
description: Produce clean narration for videos — script in spoken language, chunked synthesis or recording, cleanup, transcript verification and loudness — for Cantonese, Mandarin or English voiceover, human or AI.
---

# Voiceover｜旁白製作

## Rules
- Write the script the way people speak, not the way they write. Read it aloud once before recording or synthesizing; if you stumble, rewrite.
- Test any voice route on a real 30-second excerpt of the actual script before committing to a full episode. Short samples lie; never call a voice final on a demo sentence.
- Never publish the creator's real voice if the channel is faceless — use an approved voice-change or AI voice route, and disclose AI narration.
- Keep chunk files. One bad sentence must be replaceable without redoing the episode.

## Workflow
1. **Script:** spoken language, pauses marked, tricky readings noted (names, numbers, homophones). One idea per sentence for narration.
2. **Chunk:** split into 30–50 character pieces at natural breath points. Generate or record chunk by chunk.
3. **Verify readings:** transcribe the finished audio and diff against the script. Fix misread sentences individually; note recurring misreadings and rewrite around them (change the word, not just the take).
4. **Clean:** edit pauses and breaths first, then gentle noise reduction (≤10 dB), high-pass 70–90 Hz, light compression. Full chain: [../../tutorials/voice-cleanup.md](../../tutorials/voice-cleanup.md).
5. **Timing sheet from the transcript,** never estimated proportionally. Image changes, chapters and subtitles all read from this sheet.
6. **Loudness:** about −14 LUFS, true peak ≤ −1 dB, checked on a phone speaker. Music under the voice, every word clear.
7. **Export:** WAV master kept with chunks; AAC in the final MP4.

## Cantonese notes
- Written Chinese ≠ spoken Cantonese. Convert particles and word order （嘅、喺、唔、咗） before synthesis, or the voice reads like a newsreader from another city.
- Tone errors change meaning. Names and place names are the usual casualties — check them in the transcript diff first.
- If a word keeps misreading, substitute a synonym the voice handles. Fighting the model word by word wastes more time than rewriting.

## Delivery
- Report: voice route used, duration, loudness, what was verified (transcript diff result), and any sentences that still sound off.
- Name flaws before strengths. If a chunk could not be fixed, say which second it is at.

---

Free and open-source skill from Akit — use it, adapt it, share it. Most skills should be free; we only charge where a packaged, practical product genuinely saves you work. All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
