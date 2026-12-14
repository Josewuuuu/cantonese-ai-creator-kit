# Shorts Captions That Stay Readable｜直片字幕點先睇得清

Free tutorial. Most Shorts are watched muted, on a phone, in daylight.
Captions are not decoration — they are the script the viewer actually
reads. 免費教學：大部份直片係靜音、用手機、喺光猛地方睇，字幕就係觀眾
真正讀到嘅劇本。

## Size and placement

- Font size: large enough to read at arm's length on a phone — roughly
  5–7% of frame height for the main line.
- Position: lower third, but above the platform UI. Keep clear of the
  bottom ~15% (title/description area) and the right edge (buttons).
- One or two lines maximum. Three lines means the cue is too long —
  split it, don't shrink the font.

## Contrast

- White text needs a dark outline or a semi-transparent dark box.
  Plain white on a bright scene disappears.
- Test on the brightest frame of the clip, not the average frame.
- Highlighting the current word (karaoke style) helps pace, but keep
  the highlight colour readable on both dark and bright scenes.

## Timing

- One idea per cue; break lines at phrase boundaries, not mid-phrase.
- Keep each cue on screen at least ~0.8 seconds; faster than that and
  viewers stop reading and start skimming past.
- Captions should appear with the word, not a beat after it. A small
  constant offset is fixable in bulk — shift the whole track instead of
  nudging cues one by one (see `tools/srt_shift.py`).

## Words

- Caption what is said, cleaned of filler only if meaning is unchanged.
- Numbers and names: write them the way viewers would search them.
- Cantonese captions: use written characters your audience reads
  comfortably, and be consistent across the whole series.

字幕唔好遮住塊面同手勢；如果畫面重點喺下面，字幕就搬上去，唔好死跟
一個位置。

## Quick check before publishing

1. Watch muted, phone in hand, brightness at half.
2. Can you follow the whole clip from captions alone?
3. Any cue hidden behind UI, face or bright background?
4. Fix, re-export, and re-check the changed seconds only.
