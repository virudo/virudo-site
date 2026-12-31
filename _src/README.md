# Virudo now (since Dec 31, 2026)

Home, `/inside/`, `/build/` and every free guide come from `python3 _src/site.py`. To add a guide:

1. `_src/guides/<slug>.html`: copy an existing one. JSON on top (section, short link, name, PDF, `video` = YouTube ID), then `=====HERO` and `=====BODY`.
2. `/<section>/<slug>/`: its images, plus `door.webp` (square, transparent) and `og.jpg` (1200x630).
3. `/pdf/<name>.pdf`.
4. Run the script. The libraries, home, "More free guides", short link and sitemap update themselves. Search appears from 8 guides.

The older AI, Money and Work pages below still work and stay indexed. Do not run `build.py` any more: it would overwrite the home page.

# How the site is built

Plain HTML at the repo root is what Cloudflare serves. It is generated; do not hand-edit it.

- `articles.py`: articles as `(channel, slug, title, description, image alt, body HTML)`, plus `DATES` and `VIDEO`.
- `rules.py`: the rule book (`R`), site videos (`VIDS`), AI prompts and work answers. Check each rule against its source, then update `CHECKED` in `build.py`.
- `../app.js`: rule search, video play, copy buttons, debt race. Hand-written, not generated.
- `../video/`: `<slug>.mp4` (720x1280, under 5 MB) and its `.webp` poster.
- `../img/scene/bay9-*`: the opening scene on the home page, lit and dark, for phone (m) and computer (d).
- The cases (`CASES`, `EPS`): one story per channel. `/evidence/<channel>/` is the sign-up page, `/case/<slug>/` is where the Kit email button goes.
- Free tools live under their channel (`/money/letters/`). `/tools/kit-or-systeme/` is the only partner page. Old tool addresses are in `_redirects`.
- `build.py`: templates, links, the Kit form URLs (`KIT`, one Kit account per channel; the sign-up band is hidden until its URL is set). Run `python3 _src/build.py` from the repo root.
- `faq.py`: extra questions under each rule, extra sources, and the letters for `/tools/letters/`.
- The three cases (Work, Money, AI): `SERIES=1` turns them on across the site. `CASES` holds each story, `/evidence/<channel>/` is the sign-up (the link for that channel's bio), `/case/<slug>/` is the download page that Kit opens after the reader confirms. Add each episode to `EPS` the day it is posted. Never commit the answer codes.
- `../img/crew/`: the cartoon cast.
- `/tools/kit-or-systeme/` must keep its address.
- Images: `img/<slug>.webp`, 960x640, from Pexels.
- A push to `main` publishes to virudo.com and tells Bing (IndexNow).

## Getting a Pexels photo

1. Find a landscape photo on pexels.com and note its ID (the number at the end of the URL).
2. In the cloud browser, set the window to 960x640 and open
   `https://images.pexels.com/photos/<ID>/pexels-photo-<ID>.jpeg?auto=compress&cs=srgb&w=960&h=640&fit=crop`
3. Save the screenshot and convert it to `img/<slug>.webp`.
4. Add the ID below. Never use the same photo twice.

Used IDs: 955405 (nano-banana-3), 7680748 (401k-limit-2027), 34972191 (gift-card-rules), and stills from Pexels videos 38410501 (gemini-live-camera), 7688135 (miss-klarna-payment), 17634301 (unused-vacation-days)
