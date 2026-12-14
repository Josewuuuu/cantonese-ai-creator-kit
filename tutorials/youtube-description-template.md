# YouTube Description Template｜影片描述點寫先有用

Free tutorial. A description has three jobs: tell a new viewer what
this video gives them, help search understand the topic, and give a
returning viewer the links and chapters they came back for. Everything
else is decoration. 免費教學：描述得三個用途——講明條片俾到乜、
幫搜尋理解主題、俾返嚟嘅觀眾搵到連結同章節。

## The first two lines do the work

Only the first ~100 characters show before "…more". Put the promise
there, in the viewer's words, not yours:

- Weak: "In this video we will talk about some things about habits."
- Strong: "Three small habits that make mornings calmer — no 5am
  alarm, no expensive gear, each one under five minutes."

Say who it is for and what changes. Do not repeat the title verbatim;
the title and the first line should complete each other.

## A structure you can reuse

1. **Promise (2 lines).** What the viewer gets, who it is for.
2. **Chapters.** `00:00` first, at least three, gaps of 10 seconds or
   more, titles that name the payoff ("The mistake", not "Part 2").
   Generate a draft from your SRT with `tools/srt_to_chapters.py`,
   then rename by hand.
3. **Links mentioned in the video.** Only links you actually mention.
   One primary link beats five competing ones.
4. **About / series line.** One sentence: what this channel/series is,
   and where the playlist lives.
5. **Disclosure.** If imagery, voice or music is AI-generated, say so
   plainly here as well as using the platform's own AI label.
6. **Hashtags (max 3).** Specific beats broad: `#cantonese` tells a
   viewer more than `#video`.

## Length: enough, not maximum

The platform allows thousands of characters; that is not a target.
A tight 600–1,000 characters with real chapters and real links serves
viewers better than 4,000 characters of keyword soup, which reads as
spam to humans and helps nobody. 唔好為塞滿而塞：觀眾睇唔明嘅關鍵字
牆，唔會幫到搜尋，只會趕走真人。

## Check before publish

Run `tools/description_lint.py description.txt` — it flags a missing
or late first chapter, too many hashtags, bare URLs with no label,
lines over a readable length, and a first line that just repeats
itself. Then read the first two lines aloud: if you would not click,
rewrite those two lines, not the whole page.
