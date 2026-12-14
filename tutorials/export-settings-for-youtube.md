# Export Settings for YouTube｜上載前點輸出條片

Free tutorial. Export settings do not make a video good, but wrong
settings quietly undo good work: soft skin, washed colour, audio that
pumps. 免費教學：輸出設定唔會令條片變好，但錯設定會靜靜雞整爛你啲功夫。

## The safe default (long-form 16:9)

- Container: MP4 (H.264), progressive, no interlacing.
- Resolution: export at the resolution you edited in — 1920×1080 for
  most creators. Upscaling a 720p edit to 4K does not add detail; it
  only makes a bigger file. (Uploading a genuine higher-resolution
  master can get a better codec on some platforms, but never fake it
  by upscaling a soft source and calling it 4K.)
- Frame rate: same as your timeline (25/30 fps for talking content).
  Do not convert 25 → 30 "for smoothness"; it adds judder.
- Bitrate: variable bitrate, target ~16 Mbps for 1080p30, ~24 Mbps
  for 1080p60. Below ~8 Mbps, gradients (night skies, purple fog)
  start to band.
- Audio: AAC, 48 kHz, stereo, 320 kbps. Loudness around −14 LUFS
  integrated with true peak at or below −1 dBTP, so the platform does
  not turn you down unevenly.

## Shorts / vertical

- 1080×1920, same codec and audio rules, bitrate ~12–16 Mbps.
- Keep the full frame: if your source is 16:9, centre it on a blurred,
  darkened copy of itself rather than centre-cropping the sides away.
  Cropping loses hands, text and context.
- Burn captions inside the safe area — away from the bottom UI strip
  and the right-hand buttons.

## Colour: the two settings that bite

1. **Colour space tags.** Export Rec.709 and make sure the file is
   tagged Rec.709. An untagged or Rec.601-tagged file can look washed
   out or over-saturated after upload.
2. **Full vs limited range.** Most editors and platforms expect
   limited range for video. Exporting full range without tagging it
   correctly lifts blacks and dulls contrast. If your blacks look grey
   after upload but fine in the editor, check this first.

皮膚細節：寧願用足夠碼率嘅 720p/1080p 原生輸出，都唔好用低碼率再超分；
超分救唔返已經磨平嘅皮膚。

## Before you upload: 60-second check

1. Play the exported file (not the timeline) start, middle, end.
2. Check the first frame is the frame you want as a poster.
3. Listen on phone speaker once — most viewers are on a phone.
4. Confirm duration, resolution and file size match your intention.
5. Keep the master file; upload a copy, never your only copy.

## File naming that saves future you

`series-episode-title-1080p-v1.mp4` — version number in the name, so a
re-export never silently overwrites the file you already verified.
