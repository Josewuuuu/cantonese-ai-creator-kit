# Cut a Video Step by Step｜一步一步剪片

Cutting is not effects. Cutting is removing everything that does not earn
its seconds, then making what remains land in the right order. This is the
exact order to work in, with free tools (CapCut desktop, DaVinci Resolve
free, or ffmpeg for the mechanical parts).

## 0. Before you open the editor

- One sentence: what should the viewer know or feel at the end?
- Gather everything in one folder: clips, voice, music, images, subtitles.
  Name files in playing order (`01-`, `02-`, …) so the bin sorts itself.
- Decide the shape first: 16:9 long video, 9:16 Short, or 1:1. Cutting
  for the wrong shape wastes the whole session.

## 1. Rough cut — story only

1. Lay the voice or main clip on the timeline first. Everything else
   serves it.
2. Cut on sentence boundaries. Start at the hook, not at "hello".
3. Delete whole sections that repeat a point. If two clips say the same
   thing, keep the shorter one.
4. Do not touch transitions, colour, or music yet. If it is boring as
   plain cuts, effects will not save it.

## 2. Tighten — remove dead air

- Trim pauses longer than about 0.4 seconds inside speech.
- Cut "um", false starts, and breaths that add nothing — but keep one
  natural breath before a big point; total silence removal sounds robotic.
- Watch at 1.25× speed. Every moment you want to skip is a cut candidate.

## 3. Picture over voice

- B-roll and images go where the words mention them, not where they look
  pretty. Show the thing when it is named.
- Static images: 3–7 seconds each, slow zoom (scale 100% → 105%) so the
  frame is not dead. Square image in a 16:9 video: centre it, fill the
  sides with a blurred darkened copy — never crop the image.
- Check every image against the script beat: right person, right place,
  right time of day, correct numbers on signs and clocks.

## 4. Sound

- Voice first: normalise to about -14 LUFS for YouTube, no clipping.
- Music under voice at -25 to -30 dB. If you can hum the music while
  listening to the voice, it is too loud.
- No music with lyrics under speech.
- Generated short clips: music only, no added human voice, unless the
  voice is the point of the clip.

## 5. Subtitles

- Keep an `.srt` file as the editable source, even if you burn subtitles
  in. Fix spelling in the `.srt`, re-export, done.
- Two lines maximum, high contrast, dark outline. Check them on a phone
  at arm's length.
- Time subtitles to the actual voice, sentence by sentence. Never spread
  them evenly by proportion — drift is obvious within a minute.

## 6. Export

- 1920×1080 (or 1080×1920), H.264 + AAC, 25/30 fps to match the source.
- Keep the project file and the `.srt`. A re-export next month should be
  one click, not a rebuild.
- Name the export with version and date: `topic-1080p-v2.mp4`. Never
  overwrite the version you already sent out.

## 7. Verify before you publish

- Watch the whole export once, start to finish, no skipping.
- Extract frames at every join and check: face consistent, hair colour
  not washed out by blue light, hands and fingers normal, text readable.
- Confirm the exact filename you are about to upload is the version you
  just watched.

## Checklist

- [ ] Hook in the first seconds, no logo intro
- [ ] No pause longer than ~0.4s inside speech
- [ ] Every image matches its script beat
- [ ] Voice clear over music, no clipping
- [ ] Subtitles timed to voice, readable on a phone
- [ ] Export watched fully, joins frame-checked
- [ ] Project + `.srt` saved, export version-named

---

Free tutorial from Akit — no paywall on the basics. More free tutorials, prompts and open-source skills: [linktr.ee/akitreads](https://linktr.ee/akitreads)
