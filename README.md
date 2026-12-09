# Dr. Jūlija Zamullo — personal website

Static site, four languages. Latvian is served from the root. Live at https://zamullo.com.

Two designs share the same text and photos:

- **v1** (main site): `/`, `/en/`, `/ru/`, `/de/`
- **v2** (alternative design for review): `/v2/`, `/v2/en/`, `/v2/ru/`, `/v2/de/`. Its pages are marked `noindex`, so search engines only list v1.

```
index.html, en/, ru/, de/     v1 pages (generated)
v2/                           v2 pages (generated)
assets/css/styles.css         v1 styles
assets/css/v2.css             v2 styles
assets/img/logo.svg           logo and favicon
assets/img/photos/            portrait.jpg, about.jpg, gallery-1.jpg … gallery-6.jpg
tools/content.py              all shared text, contacts and languages (edit here)
tools/content_v2.py           extra v2 text: education, training, further expertise
tools/build.py                regenerates v1
tools/build_v2.py             regenerates v2
```

Don't edit the HTML pages by hand. Change the text in `tools/`, or replace photos, and run both builds:

```
python tools/build.py
python tools/build_v2.py
```

Hosting: Azure Static Web Apps, deployed automatically from GitHub on every push to `main`. `staticwebapp.config.json` hides `tools/`, `.github/` and README from the live site.

Still to add: reviews.
