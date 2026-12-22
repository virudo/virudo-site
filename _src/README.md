# How the site is built

Plain HTML at the repo root is what Cloudflare serves. It is generated; do not hand-edit it.

- `articles.py`: articles as `(channel, slug, title, description, image alt, body HTML)`, plus `DATES` and `VIDEO`.
- `build.py`: templates, links, Kit form URLs (`KIT`). Run `python3 _src/build.py` from the repo root.
- Images: `img/<slug>.webp`, 960x640, from Pexels.
- `_preview/`: one-page preview of the whole site (not committed). Needs copies of `fonts/` and `img/` next to it.
- A push to `main` publishes to virudo.com and tells Bing (IndexNow).
