# How the site is built

Plain HTML at the repo root is what Cloudflare serves. It is generated; do not hand-edit it.

- `articles.py`: articles as `(channel, slug, title, description, image alt, body HTML)`, plus `DATES` and `VIDEO`.
- `build.py`: templates, links, the Kit form URLs (`KIT`, one Kit account per channel; a channel stays "Opens soon" until its URL is set). Run `python3 _src/build.py` from the repo root.
- Images: `img/<slug>.webp`, 960x640, from Pexels.
- `_preview/`: one-page preview of the whole site (not committed). Needs copies of `fonts/` and `img/` next to it.
- A push to `main` publishes to virudo.com and tells Bing (IndexNow).

## Getting a Pexels photo

1. Find a landscape photo on pexels.com and note its ID (the number at the end of the URL).
2. In the cloud browser, set the window to 960x640 and open
   `https://images.pexels.com/photos/<ID>/pexels-photo-<ID>.jpeg?auto=compress&cs=srgb&w=960&h=640&fit=crop`
3. Save the screenshot and convert it to `img/<slug>.webp`.
4. Add the ID below. Never use the same photo twice.

Used IDs: 955405 (nano-banana-3), 7680748 (401k-limit-2027), 34972191 (gift-card-rules)
