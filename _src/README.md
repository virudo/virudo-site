# How the site is built

Plain HTML at the repo root is what Cloudflare serves. It is generated; do not hand-edit it.

- `articles.py`: articles as `(channel, slug, title, description, image alt, body HTML)`, plus `DATES` and `VIDEO`.
- `rules.py`: the rule book (`R`), site videos (`VIDS`), AI prompts and work answers. Check each rule against its source, then update `CHECKED` in `build.py`.
- `../app.js`: rule search, video play, copy buttons, debt race. Hand-written, not generated.
- `../video/`: `<slug>.mp4` (720x1280, under 5 MB) and its `.webp` poster.
- `../img/scene/`: paper-world art. Fox ears: gold on the home page, purple for AI, green for Money, blue for Work. No purple in Money or Work.
- `../film/l` and `../film/p`: the home page scroll film, 120 frames each (wide and tall), rendered from the paper world. `app.js` draws them on a canvas as the visitor scrolls. With reduced motion, only the last frame shows.
- `build.py`: templates, links, the Kit form URLs (`KIT`, one Kit account per channel; the sign-up band is hidden until its URL is set). Run `python3 _src/build.py` from the repo root.
- Images: `img/<slug>.webp`, 960x640, from Pexels.
- A push to `main` publishes to virudo.com and tells Bing (IndexNow).

## Getting a Pexels photo

1. Find a landscape photo on pexels.com and note its ID (the number at the end of the URL).
2. In the cloud browser, set the window to 960x640 and open
   `https://images.pexels.com/photos/<ID>/pexels-photo-<ID>.jpeg?auto=compress&cs=srgb&w=960&h=640&fit=crop`
3. Save the screenshot and convert it to `img/<slug>.webp`.
4. Add the ID below. Never use the same photo twice.

Used IDs: 955405 (nano-banana-3), 7680748 (401k-limit-2027), 34972191 (gift-card-rules)
