# Verify Before You Publish｜發布前逐格檢查

Most publishing mistakes are not creative failures. They are a wrong
file, a wrong channel, a stale price, or a face that drifted — all
visible before you pressed publish, if you looked. This is the
checklist that catches them, in the order that saves the most pain.

## 1. Identity: is it still the same person?

For AI portraits and video, compare against the reference image, not
against your memory of it:

- Face: eyes, nose, lips, face shape — one by one, side by side.
- Hair: colour and length. Blue or neon light washes vivid purple
  to lavender; that is a redo, not a filter.
- Brows: light, not darkened by contrast.
- Hands and feet: finger count, wrist items that should not be
  there, shoes that appear before the outfit change.
- Text in frame: signs, necklaces and book covers deform first.
  Crop them out or regenerate; never enlarge them.

For video, extract frames and look at them as stills:

```bash
ffmpeg -i clip.mp4 -vf fps=1 frame-%03d.png
```

Check the first frame, the last frame, and every join between
segments. Independently generated segments reset pose at the join —
flag it, do not call it seamless.

## 2. File: is this the exact version?

- Confirm the filename and version out loud before sending or
  uploading. "The 5 MB one" is how the wrong cut gets published.
- Keep superseded versions; never overwrite the only copy. A redo
  starts from the version that was approved, not from scratch.
- Check dimensions, duration and frame rate with ffprobe, not by
  eyeballing a player:

```bash
ffprobe -v error -show_entries stream=width,height,r_frame_rate \
  -show_entries format=duration clip.mp4
```

- Aspect ratio follows the source. A vertical original recreated as
  a square is a different video, however good it looks.

## 3. Destination: right channel, right account?

- Verify the channel or account ID on the upload screen itself, not
  from the login name. One login can hold several channels; an
  English book video on a Cantonese horror channel is a real
  mistake that has really happened.
- Public, unlisted or private — set it deliberately, then read it
  back on the published page.
- Language, audience (made for kids or not), and AI-use disclosure:
  set all three before publishing, not after a warning.

## 4. Text: title, description, subtitles

- Title matches the actual content and episode number. Check the
  number against your list, not against the previous upload.
- Description: no placeholder, no copied hashtags from another
  episode, price and links current. Search the text for the old
  price before publishing a price change.
- Subtitles: one language track you verified beats two you did not.
  Run the timing checker in this repo
  ([`tools/subtitle_timing_checker.py`](../tools/subtitle_timing_checker.py))
  for overlaps and reading speed.
- AI disclosure line in the description as well as the platform
  toggle, so it survives reposting.

## 5. After publishing, read it back

Open the public page like a stranger: title, thumbnail, first ten
seconds, description links, subtitle track present. Click every
link. If something is wrong, fix the listing — do not delete and
re-upload unless the file itself is wrong, because the URL and any
early views are worth keeping.

## The two-minute version

Same face? Exact file? Right channel? Price and links current?
Disclosure on? Public page read back? If any answer is "probably",
it is not verified yet.

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
