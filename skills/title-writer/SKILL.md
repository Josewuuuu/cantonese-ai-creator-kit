---
name: title-writer
description: Draft and choose a video title — promise-first, searchable words early, honest curiosity the video pays off, paired with the cover — then lint it before publishing.
---

# Title Writer (free, open source)

Use this skill when naming a video or repairing a title that is not
earning clicks. Skills here are free — use, adapt and share.
免費開源，隨便用。

## Inputs

- The video's one-sentence promise (who it is for, what changes).
- The searchable phrase a viewer would type.
- The cover/thumbnail text, if any, so title and cover do not repeat.

## Workflow

1. **Draft ten.** Vary the angle: number, named mistake, contrast,
   named audience, stopped/started. Write them before filming when
   possible — the best title often improves the shoot.
2. **Promise check.** Each candidate must promise something the video
   actually delivers, early. Cut any title the video cannot pay off.
3. **Front-load.** Searchable words and the promise inside the first
   ~50 characters; mobile truncates the rest.
4. **Pair with cover.** Cover shows, title says. No repeated words
   across the two.
5. **Lint.** `python3 tools/title_lint.py "candidate"`; fix warnings
   or state why they stay.
6. **Pick one, keep the runners-up.** Note them for the next video in
   the series instead of starting from zero.

## Failure handling

- No honest promise yet: the problem is the video plan, not the
  title. Fix the opening payoff first, then name it.
- Never stack punctuation or caps to manufacture urgency; it reads as
  spam and ages badly.
