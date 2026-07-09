# Content Creator Portfolio

A single-page, no-build-step portfolio site for a content creator. Just plain HTML/CSS/JS — open `index.html` in a browser or deploy as-is.

## Structure

- `index.html` — page content and sections (hero, about, stats, featured work, brands, services, testimonials, contact)
- `styles.css` — all styling, colors defined as CSS variables at the top of the file
- `script.js` — mobile nav toggle, animated stat counters, work filter buttons, contact form handling

## Customizing

1. **Name & bio** — edit the text in `index.html` (hero, about, footer sections all say "Alex Rivera" — find & replace).
2. **Colors** — change the `--accent`, `--accent-2`, `--bg` variables at the top of `styles.css`.
3. **Photos/thumbnails** — replace the placeholder `<div class="thumb">` / `.avatar-placeholder` blocks with `<img>` tags pointing to your real images.
4. **Stats** — update the `data-target` values on `.stat-num` elements in the Stats section.
5. **Social links & email** — update the `href="#"` placeholders and `hello@example.com`.
6. **Contact form** — currently client-side only (shows a confirmation message but doesn't send email). Wire it to a service like [Formspree](https://formspree.io) or [Getform](https://getform.io) by setting the form's `action` attribute, or build a small backend.

## Deploying

No build step required — this is deployable as static files to any of:

- **GitHub Pages** — push this repo, enable Pages in repo settings, pointing at the root.
- **Netlify / Vercel** — drag-and-drop the folder or connect the repo; no build command needed.
- **Any static host** (S3, Cloudflare Pages, Firebase Hosting, etc.)

## Alternatives to a full website

If you want something faster/lighter than a full site, consider:

- **Link-in-bio page** (Linktree, Beacons) — one page of links to all your platforms
- **Notion page** — quick, free, shareable public link, easy to update
- **PDF/deck portfolio** — for pitching brands directly via email
- **Platform "About" pages** — YouTube channel page, Instagram highlights, etc.

This site works well linked *from* any of those, or as your primary destination.
