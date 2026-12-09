# Julija Zamullo — personal website

Static site, four languages. Latvian is served from the root.

```
index.html            Latvian (root)
en/index.html         English
ru/index.html         Russian
de/index.html         German
assets/css/styles.css
assets/img/logo.svg   logo and favicon
assets/img/photos/    portrait.jpg, about.jpg, gallery-1.jpg … gallery-6.jpg
tools/content.py      all text, contacts and languages (edit here)
tools/build.py        regenerates the HTML pages
```

Don't edit the HTML pages by hand. Change `tools/content.py`, or add photos, and run:

```
python tools/build.py
```

Hosting: Azure Static Web Apps, deployed automatically from GitHub on every push to `main`. `staticwebapp.config.json` hides `tools/` and README from the live site.

Still to add: reviews.
