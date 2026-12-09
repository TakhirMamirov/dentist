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

Still to fill in: contact details in `tools/content.py`, `SITE_URL` in `tools/build.py`, photos, reviews.
