# FFmpeg Cheatsheet for Creators — 創作者 FFmpeg 速查

The ten commands that cover most creator editing: probe, trim, resize,
pad, join, subtitles, loudness, thumbnails. Copy, change the filenames,
run. No GUI editor needed for repeatable jobs.

## 0. Look before you touch

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 input.mp4
```

Duration, size, codecs, dimensions, frame rate. Half of all "ffmpeg broke
my video" is really "the input was not what I thought".

## 1. Trim without re-encoding (fast, keyframe-accurate)

```bash
ffmpeg -ss 00:01:20 -to 00:02:10 -i input.mp4 -c copy clip.mp4
```

`-ss` before `-i` seeks fast. With `-c copy` the cut lands on the nearest
keyframe; for frame-exact cuts, drop `-c copy` and re-encode.

## 2. Resize to 1080p, keep aspect

```bash
ffmpeg -i input.mp4 -vf "scale=1920:-2" -c:a copy out.mp4
```

`-2` keeps the height even (H.264 requires even dimensions).

## 3. Square image into 16:9 with blurred sides (no crop)

```bash
ffmpeg -loop 1 -i image.png -i voice.mp3 -filter_complex \
"[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=40,eq=brightness=-0.25[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]" \
-map "[v]" -map 1:a -r 30 -shortest out.mp4
```

This is the book-summary layout: full square kept, sides filled with a
darkened blur of itself. Never centre-crop artwork that has text near
the edges.

## 4. Vertical 9:16 from horizontal, blurred top/bottom

```bash
ffmpeg -i input.mp4 -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.25[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2[v]" \
-map "[v]" -map 0:a -c:a copy short.mp4
```

Full 16:9 frame preserved in the middle. Cropping to vertical throws
away two thirds of the picture.

## 5. Join clips (same codec/size)

```bash
printf "file 'a.mp4'\nfile 'b.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
```

Different sizes or codecs? Re-encode each to a common format first, then
concat. Independently generated AI clips reset pose at every join —
check each seam frame by frame; a join is never seamless by default.

## 6. Burn subtitles in

```bash
ffmpeg -i input.mp4 -vf "subtitles=captions.srt:force_style='FontSize=22,Outline=2,MarginV=40'" -c:a copy captioned.mp4
```

For uploads, prefer a separate `.srt` track (searchable, translatable);
burn in only for Shorts/Reels where captions must survive reposting.

## 7. Loudness normalise (YouTube target ≈ -14 LUFS)

```bash
ffmpeg -i input.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy loud.mp4
```

Quiet narration is the fastest way to lose a viewer. One pass is fine
for speech.

## 8. Extract audio / swap audio

```bash
ffmpeg -i input.mp4 -vn -c:a libmp3lame -q:a 2 audio.mp3          # extract
ffmpeg -i video.mp4 -i music.mp3 -map 0:v -map 1:a -c:v copy -shortest muxed.mp4  # replace
```

## 9. Thumbnail frame grab

```bash
ffmpeg -ss 00:00:12 -i input.mp4 -frames:v 1 -q:v 2 thumb.jpg
```

Grab three candidate frames, pick with eyes, not hope.

## 10. Small preview copy

```bash
ffmpeg -i input.mp4 -vf scale=854:-2 -crf 28 -preset veryfast -c:a aac -b:a 96k preview.mp4
```

Deliver one original-size master; make a small copy only when asked.

## Rules

- `-c copy` is fast but cuts on keyframes and cannot filter. Filtering
  means re-encoding; that is normal, not a failure.
- Check the first frame, the last frame, and every join before sending.
- Keep the command you used in a text file next to the output. Future
  you will want to rerun it with one number changed.
- State duration, resolution and file size from `ffprobe`, never from
  memory.

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
