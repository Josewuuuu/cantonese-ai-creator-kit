# Build a Webpage with AI｜用 AI 整網頁

You do not need to learn HTML first. You need to brief the AI like a
client, then check the result like an editor. Start from
[Build a Simple Webpage](build-a-simple-webpage.md) if you want the
hand-written version; this page is the AI-assisted workflow.

## Step 1 — Write the brief before the prompt

One short paragraph, five answers:

1. **Who is it for?** "People who saw my Short and want the free sample."
2. **One job.** A page with one job converts. Link list, product page,
   or portfolio — pick one.
3. **Sections in order.** Hero, what you get, proof, links, footer.
4. **Real content.** Your actual title, bio, link text and URLs. Never
   let the AI invent your links, prices or claims.
5. **Constraints.** One HTML file, no framework, works on phones,
   light and dark mode, no external fonts or images unless you supply
   them.

## Step 2 — The prompt that works

```text
Build one self-contained index.html. No framework, no build step,
CSS inside a <style> block, no JavaScript unless needed.

Page job: link-in-bio for a Cantonese AI creator.
Sections: avatar circle, name "Akit", one-line bio, then link buttons
in this exact order: [paste your real links here].
Style: dark purple-black background, light purple accents, rounded
buttons, max-width 420px centered column.
Must: viewport meta tag, UTF-8 charset, readable in light and dark
mode, no horizontal scrolling on a 360px phone.
Do not invent links, prices, testimonials or statistics.
```

Constraints beat adjectives. "Beautiful modern design" gives you a
random template; "420px column, dark purple, no external assets"
gives you your page.

## Step 3 — Check it like an editor

Open the file in a browser, then check, in order:

- **Phone width first.** Shrink the window to ~360px. Any sideways
  scrolling, tiny text or overlapping buttons is a fail.
- **Every link.** Click each one. AI-written `href`s drift — a wrong
  URL looks identical to a right one.
- **Text you did not write.** Search the page for claims, numbers and
  names. Delete anything you cannot stand behind.
- **Dark and light.** Toggle your system theme. Hard-coded white
  backgrounds break one of them.
- **Images.** AI pages love hotlinking stock URLs that die later.
  Use your own files or a plain CSS avatar circle.

## Step 4 — Iterate in small edits

Change one thing per request: "make the buttons taller", "move the
free sample above the product", "add an Open Graph title". Small
edits keep the parts that already work. If an edit breaks the layout,
go back to the previous file version instead of stacking fixes —
keep `index-v1.html`, `index-v2.html` and never overwrite the last
good one.

## Step 5 — Publish free

GitHub Pages, Netlify Drop or any static host — see
[GitHub Pages Free Site](github-pages-free-site.md). After publishing,
open the public URL on your phone, on mobile data, and click every
link once. The page you checked locally is not proof the published
page works.

## Common failures

- Asking for "a website" with no job → five sections you do not need.
- Letting the AI write your prices and links → wrong numbers, live.
- Desktop-only checking → most visitors arrive on phones.
- One giant prompt with twenty changes → you cannot tell which change
  broke it.
- Framework output (React, Tailwind CDN) for a link page → slower,
  fragile, and harder to edit later. One file is enough.

## Next steps

Turn this workflow into a repeatable playbook with the
[make-webpage skill](../skills/make-webpage/SKILL.md), then read
[Link in Bio That Sells](link-in-bio-that-sells.md) for link order.

---

Free tutorial from Akit — no paywall on the basics. More free tutorials, prompts and open-source skills: [linktr.ee/akitreads](https://linktr.ee/akitreads)
