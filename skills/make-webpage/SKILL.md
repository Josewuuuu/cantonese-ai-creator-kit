---
name: make-webpage
description: Build a simple webpage (link-in-bio, product page, portfolio) as one self-contained HTML file, brief first, verified on phone width before publishing. Use when making or editing a static page; not for web apps with login, database or checkout logic.
---

# Make Webpage｜整網頁

## Hard rules

1. Brief before code: audience, one job, sections in order, real
   content, constraints. If links, prices or claims are missing, ask —
   never invent them.
2. One self-contained `index.html`: CSS in a `<style>` block, no
   framework, no build step, no external assets unless supplied.
3. Viewport meta and UTF-8 charset always. Phone width (~360px) is
   the primary check, desktop second.
4. Every link clicked and verified before delivery; a wrong `href`
   looks identical to a right one.
5. Light and dark mode both readable. No horizontal scrolling.
6. Version files (`index-v2.html`), never overwrite the last good
   version. Small edits, one change at a time.

## Steps

1. **Brief.** Five answers: who it is for, the one job, sections in
   order, the real text and URLs, constraints (one file, phone-first,
   theme). Restate the brief in one paragraph before building.
2. **Build.** Semantic HTML (`main`, `h1`, real links), centered
   column (`max-width` ~420px for link pages), tappable buttons
   (full-width rows, generous padding), avatar as image or CSS
   circle. AI disclosure line if imagery is AI-generated.
3. **Check.** 360px width, no sideways scroll; click every link;
   search the page for claims or numbers nobody supplied; toggle
   light/dark; check title and Open Graph tags for sharing.
4. **Iterate.** One change per edit. If layout breaks, return to the
   previous version instead of stacking fixes.
5. **Publish.** Static host (GitHub Pages, Netlify Drop). Open the
   public URL on a phone over mobile data and click every link once
   before calling it done.
6. **Report.** Exact filename/version delivered, what was verified,
   and any flaw found — flaws before strengths.

## Failure modes

- Invented links, prices or testimonials that go live unchecked.
- Desktop-only checking; page unusable where most visitors arrive.
- Framework or CDN dependencies for a page that needs one file.
- Hotlinked images that die later; use own files or CSS shapes.
- Twenty changes in one prompt, so breakage has no known cause.
- Overwriting the only working version during an edit.

---

Free and open-source skill from Akit — use it, adapt it, share it. Most skills should be free; we only charge where a packaged, practical product genuinely saves you work.
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
