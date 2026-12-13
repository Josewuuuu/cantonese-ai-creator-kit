# Free Creator Tools｜免費工具清單

Everything in this workflow can be done with free tools. Paid tools buy speed and polish, not permission to start. This is the stack, by job.

## Video editing and conversion

- **ffmpeg** — the workhorse: trim, resize, blurred-fill verticals, burn subtitles, mux audio, extract frames for checking. Free, scriptable, runs anywhere. Most "editing" in a slideshow-style video is one ffmpeg command.
- **CapCut / 剪映 (free tier)** — timeline editing, auto-captions, effects when you want a visual editor.
- **OBS Studio** — screen recording and streaming, if your format needs it.

## Audio and voice

- **Audacity** — trim silence, normalise loudness, remove breaths, convert formats.
- **edge-tts / gTTS** — free text-to-speech from the command line for draft narration. Check the voice actually matches the language you asked for; some "Cantonese" voices come out Mandarin.
- Record your own narration on a phone in a quiet room; a clean phone recording beats a bad microphone in an echoing room.

## Images and covers

- **Photopea** (browser) — Photoshop-like editing, layers, text, export PNG. No install.
- **GIMP** — full free image editor for cover templates.
- **Canva free tier** — fast templates; watch export size limits and watermarked elements.

## Subtitles and text

- Any plain text editor for `.srt` files — see [Write SRT Subtitles](write-srt-subtitles.md).
- **faster-whisper** (local, free) — transcribe narration to check timing and catch misheard words. Run it locally so audio never leaves your machine.
- This repo's [`tools/subtitle_timing_checker.py`](../tools/subtitle_timing_checker.py) and [`tools/prompt_compressor.py`](../tools/prompt_compressor.py) — small, standard-library-only helpers.

## Publishing and links

- **GitHub** — host code, prompts, tutorials and a free sample page; GitHub Pages hosts a simple site.
- **Linktree / Beacons (free tier)** — one link page for every profile bio.
- **YouTube Studio** — scheduling, subtitles, analytics; the analytics tab is the free market research most creators ignore.

## Rules for free tools

- Free tiers change. Check export watermarks, resolution caps and commercial-use terms before building a series on one.
- AI tools: read what happens to images you upload. If a free tier trains on uploads, do not upload faces you care about.
- No credit card should be needed to start. If a "free" tool demands one, treat that as a price.
- Keep your source files (script, images, `.srt`, project) in your own folders. Platforms are distribution, not storage.

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
