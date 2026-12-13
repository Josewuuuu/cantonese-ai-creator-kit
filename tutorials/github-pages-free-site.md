# Free Website with GitHub Pages｜用 GitHub Pages 免費開網站

You do not need hosting, a domain or a credit card to put a simple
creator page online. GitHub Pages turns a repository into a website for
free. This is the fastest way to host a link-in-bio page, a sample
gallery or a product landing page you fully control.

## What you need

- A free GitHub account
- One HTML file — start from
  [`example-webpage/index.html`](example-webpage/index.html) in this repo
  (see [Build a Simple Webpage](build-a-simple-webpage.md))

## Step by step

1. **Create a repository.** Name it anything, e.g. `my-links`.
   Keep it **Public** — Pages on the free plan needs a public repo.
2. **Add your page.** Upload `index.html` to the repo root
   (Add file → Upload files). The file must be named `index.html`;
   that is the page visitors land on.
3. **Turn Pages on.** Repo → Settings → Pages → under
   "Build and deployment", choose **Deploy from a branch**,
   branch `main`, folder `/ (root)`, then Save.
4. **Wait a minute, then visit your URL.** It looks like
   `https://YOUR-USERNAME.github.io/my-links/`.
   GitHub shows the exact address at the top of the Pages settings.
5. **Update by committing.** Edit `index.html`, commit, and the live
   site refreshes within a minute or two. No upload step, no FTP.

## Make it a creator page, not a blank page

- **One job per page.** A link page links; a sample page shows work;
  a product page sells one thing. Do not mix all three.
- **Put the free thing first.** Free sample, then paid product, then
  socials. Visitors decide in seconds.
- **Every button is a full-width tap target.** Most traffic is phones.
- **Keep it one file.** Inline CSS, no build step, nothing to break.
  A page that loads instantly beats a pretty page that loads slowly.
- **Label AI imagery** if the page shows AI-generated pictures, the
  same as you would on any platform.

## Custom domain (optional, later)

You can point your own domain at Pages in Settings → Pages → Custom
domain. You do not need one to start: the `github.io` address works,
and link-in-bio tools happily link to it. Buy a domain only when the
page is earning.

## Common mistakes

- **404 after enabling Pages** — `index.html` is not in the repo root,
  or the branch/folder setting points somewhere else.
- **Old version showing** — hard-refresh (Ctrl/Cmd + Shift + R);
  Pages caches for a few minutes.
- **Private repo** — free-plan Pages will not publish from a private
  repository. Keep the site repo public and put nothing private in it.
- **Secrets in the page** — anything committed is public forever,
  including in git history. No API keys, no passwords, no client files.

## Where this fits

GitHub Pages is your owned shelf; Linktree/Beacons are rented shelves
that are faster to set up. Use the rented ones for speed, and keep one
Pages site as the address that can never be taken away.

---

Free tutorial from Akit. Want the full prompt set and identity-lock templates?
[Cantonese AI Creator Kit — US$2.99](https://www.creem.io/product/prod_e0ngzsENacv6OwUjf5PyW) ·
[AI Portrait Consistency Skill — US$2.99](https://www.creem.io/product/prod_7cSm36tGRDNhXA7YKy9IWr) ·
All links: [linktr.ee/akitreads](https://linktr.ee/akitreads)
