# Build a Simple Webpage｜點樣做一個簡單網頁

A link-in-bio page with plain HTML and CSS. No framework, no build step, no JavaScript needed. Working example: [`example-webpage/index.html`](example-webpage/index.html) — open it in any browser.

## What you are building

One page, centered column, avatar circle, name, one-line bio, and a stack of link buttons. This is the same shape as Linktree/Beacons pages, but you own the code.

## Step 1 — The skeleton

Every HTML page starts the same way:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Akit — Links</title>
</head>
<body>
  <main>
    <h1>Akit</h1>
    <p>Cantonese AI creator. Same face, every post.</p>
    <a href="https://example.com">My link</a>
  </main>
</body>
</html>
```

- `<!DOCTYPE html>` tells the browser this is modern HTML.
- `<meta charset>` makes Chinese characters display correctly.
- `<meta viewport>` makes the page fit phone screens. Never skip this one.
- `<title>` is the browser tab text and the search-result headline.

Save it as `index.html` and double-click it. That is already a webpage.

## Step 2 — Style it with CSS

CSS lives in a `<style>` block inside `<head>`. Three ideas cover most of a link page:

**Layout — center a narrow column:**

```css
body {
  display: flex;
  justify-content: center;
  padding: 40px 16px;
}
main { width: 100%; max-width: 420px; text-align: center; }
```

`max-width: 420px` keeps the column phone-shaped even on a wide monitor.

**Buttons — links that look tappable:**

```css
a.link {
  display: block;          /* full-width row, not inline text */
  padding: 14px 18px;
  margin-bottom: 12px;
  border: 1px solid rgba(183,156,237,0.5);
  border-radius: 14px;
  text-decoration: none;   /* remove the underline */
}
a.link:hover { background: rgba(183,156,237,0.25); }
```

**Avatar — a circle without an image file:**

```css
.avatar {
  width: 96px; height: 96px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
}
```

`border-radius: 50%` turns any square into a circle. Put a letter inside, or swap in an `<img>` later.

## Step 3 — Add your links

Each button is one line. Copy, paste, change the text and `href`:

```html
<a class="link" href="https://github.com/Josewuuuu/cantonese-ai-creator-kit">Free Sample Prompts</a>
```

Order matters: free thing first, paid thing second, socials last. People click the top link most.

## Step 4 — Publish it for free

- **GitHub Pages:** put `index.html` in a public repo, then Settings → Pages → deploy from `main`. You get a `username.github.io/repo` URL.
- **Netlify Drop / Vercel:** drag the folder onto their dashboard.
- Any static host works — the file has no dependencies.

## Common mistakes

- Forgetting the viewport meta → page renders tiny on phones.
- Using `<br>` for spacing → use `margin` instead, it survives screen-size changes.
- Hard-coding white background + black text only → check it in dark mode too.
- One giant image as the whole page → slow, unclickable, invisible to search.

## Next steps

Add a real avatar image, a favicon, and Open Graph tags so the link previews nicely when shared. Then read [Write Your First Skill](write-your-first-skill.md).

---

Free tutorial from Akit. Want the full prompt pack and templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
