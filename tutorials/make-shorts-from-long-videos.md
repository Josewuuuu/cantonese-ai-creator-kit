# Make Shorts from Long Videos｜長片剪 Shorts 流程

How to turn one long video into a vertical Short without re-shooting anything. One long video should give you at least one Short — that is free reach from work you already did.

## Pick the hook, not the summary

A Short is not a compressed summary. It is one idea with a strong first two seconds:

- Find the single most surprising sentence in the long video. That is your opening line, not "today we will talk about…".
- Cut 45–55 seconds around it: hook sentence, one supporting point, one closing line that points back to the full video.
- End on a complete sentence. A Short that stops mid-thought feels broken, not intriguing.

## Format: 1080×1920, no cropping

The format that keeps your work intact:

- Canvas **1080×1920** (9:16 vertical).
- Place the full 16:9 frame in the centre, complete and uncropped. Never centre-crop to fill the screen — you lose faces, text and composition.
- Fill the top and bottom with a blurred, darkened copy of the same frame. It looks intentional and keeps all information.
- If the source is a square image slideshow, same rule: whole image centred, blurred fill around it.

With ffmpeg, the filter chain is roughly:

```bash
ffmpeg -i long.mp4 -ss 00:01:20 -t 50 -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.25[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" \
-c:a aac short.mp4
```

## Subtitles: burn them in

Most Shorts are watched muted. Burn English subtitles into the lower third:

- Big enough to read on a phone at arm's length — if in doubt, bigger.
- Two lines maximum, high contrast, dark outline or shadow.
- Keep a separate `.srt` file as the editable source, even when burned in.

## Title and description

- Title = the hook sentence, under 50 characters if you can. Add `#Shorts`.
- Description: one line on what the full video covers, link to the long video, AI disclosure if narration or imagery is AI-generated.
- Publish the Short after the long video is public, so the link in the description works.

## Checklist

- [ ] First 2 seconds contain the hook, no intro logo
- [ ] 1080×1920, full frame visible, blurred fill top/bottom
- [ ] Subtitles burned in and readable on a phone
- [ ] Ends on a complete sentence, under 60 seconds
- [ ] Title has the hook + `#Shorts`, description links the long video

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
