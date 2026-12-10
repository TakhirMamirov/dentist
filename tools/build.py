"""Builds the static pages from tools/content.py.

Run from anywhere:  python tools/build.py
Output: index.html (first language, site root) and <lang>/index.html for the others.

Photos: put JPG files in assets/img/photos/ with these names and rebuild:
  portrait.jpg  (hero, 4:5)     about.jpg  (about section, 4:5)
  gallery-1.jpg ... gallery-6.jpg  (square)
Any missing photo shows a neutral placeholder.
"""
from html import escape as e
from pathlib import Path

from content import CONTACT, LANGS, T
from content_v2 import EQUIPMENT, QUOTE, V2
from header import analytics, clinic_row, controls, social_row

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ROOT / "assets" / "img" / "photos"
SITE_URL = "https://zamullo.com"
GALLERY_COUNT = 12  # 7-9: equipment; 10: microscope (b/w); 11-12: Zucchelli course, Bologna 2023


def page_dir(lang):
    return "" if lang == LANGS[0] else f"{lang}/"


def photo(prefix, name, shape, label, alt):
    file = PHOTOS / f"{name}.jpg"
    if file.exists():
        load = 'fetchpriority="high"' if name == "portrait" else 'loading="lazy"'
        inner = f'<img src="{prefix}assets/img/photos/{name}.jpg" alt="{e(alt)}" {load}>'
    else:
        inner = f'<span class="photo__ph">{e(label)}</span>'
    return f'<figure class="photo photo--{shape}">{inner}</figure>'


def render(lang):
    t, v, q, m = T[lang], V2[lang], EQUIPMENT[lang], QUOTE[lang]
    quote = "".join(
        f'<p class="quote__lead">{e(p)}</p>' if k == 0 else f"<p>{e(p)}</p>"
        for k, p in enumerate(m["paras"])
    )
    prefix = "" if lang == LANGS[0] else "../"
    ids = ["about", "services", "approach", "contact"]

    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{SITE_URL}/{page_dir(l)}">' for l in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{SITE_URL}/">'

    lang_links = "".join(
        f'<a href="{(prefix + page_dir(l)) or './'}" hreflang="{l}" lang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>'
        for l in LANGS
    )
    nav_items = list(zip(ids, t["nav"]))
    nav_items.insert(2, ("equipment", q["nav"]))
    nav_items.insert(4, ("gallery", t["gallery_eyebrow"]))
    header_ctl = controls(lang, [(l, (prefix + page_dir(l)) or "./") for l in LANGS], nav_items)
    equipment = "".join(
        f'<article class="device"><div class="device__type">{e(kind)}</div>'
        f'<h3>{e(name)}</h3><p>{e(text)}</p></article>'
        for name, kind, text in q["items"]
    )
    about_p = "".join(f"<p>{e(p)}</p>" for p in t["about_p"])
    about_list = "".join(f"<li>{e(x)}</li>" for x in t["about_list"])
    creds = "".join(
        f'<div class="cred"><dt>{e(k)}</dt><dd>{e(val)}</dd></div>' for k, val in v["facts"]
    )
    chips = "".join(f"<li>{e(x)}</li>" for x in v["expertise"])
    services = "".join(
        f'<article class="service"><div class="service__num">0{n}</div><h3>{e(h)}</h3><p>{e(p)}</p></article>'
        for n, (h, p) in enumerate(t["services"], 1)
    )
    steps = "".join(
        f'<div class="step"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h, p in t["steps"]
    )
    gallery = "".join(
        photo(prefix, f"gallery-{i}", "square", t["ph_photo"], f"Dr. Jūlija Zamullo — {t['role']}")
        for i in range(1, GALLERY_COUNT + 1)
    )
    c = CONTACT
    labels = t["contact_labels"]
    contact_rows = [
        (labels[0], f'<a href="{e(c["phone_href"])}">{e(c["phone"])}</a>'),
        (labels[1], f'<a href="{e(c["email_href"])}">{e(c["email"])}</a>'),
        social_row(lang),
        clinic_row(lang),
    ]
    contact_list = "".join(
        f'<li><span class="contact__label">{e(k)}</span><span class="contact__value">{v}</span></li>'
        for k, v in contact_rows
    )
    alt_main = f"Dr. Jūlija Zamullo — {t['role']}"

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(t["title"])}</title>
  <meta name="description" content="{e(t["description"])}">
  <link rel="canonical" href="{SITE_URL}/{page_dir(lang)}">
{alternates}
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(t["description"])}">
  <link rel="icon" href="{prefix}assets/img/logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}assets/css/styles.css">
</head>
<body>
  <a class="skip" href="#main">{e(t["skip"])}</a>

  <header class="header">
    <div class="wrap header__row">
      <a class="brand" href="{(prefix + page_dir(lang)) or './'}">
        <img src="{prefix}assets/img/logo.svg" alt="" width="40" height="40">
        <span class="brand__name">Dr. Jūlija Zamullo<span class="brand__role">{e(t["role"])}</span></span>
      </a>
      {header_ctl}
    </div>
  </header>

  <main id="main">
    <section class="hero">
      <div class="wrap hero__grid">
        <div>
          <div class="eyebrow">{e(t["hero_eyebrow"])}</div>
          <h1>{e(t["hero_title"])}</h1>
          <p class="lead">{e(t["hero_lead"])}</p>
          <div class="hero__actions">
            <a class="btn btn--solid" href="#contact">{e(t["cta_book"])}</a>
            <a class="btn btn--ghost" href="#services">{e(t["cta_services"])}</a>
          </div>
          <div class="hero__facts">
            <div><div class="fact__num">10+</div><div class="fact__label">{e(t["fact_label"])}</div></div>
          </div>
        </div>
        <div class="hero__media">{photo(prefix, "portrait", "portrait", t["ph_portrait"], alt_main)}</div>
      </div>
    </section>

    <section class="section section--alt" id="about">
      <div class="wrap about__grid">
        {photo(prefix, "about", "portrait", t["ph_photo"], alt_main)}
        <div>
          <div class="eyebrow">{e(t["about_eyebrow"])}</div>
          <h2>{e(t["about_title"])}</h2>
          {about_p}
          <ul class="about__list">{about_list}</ul>
        </div>
      </div>
      <div class="wrap"><dl class="creds">{creds}</dl></div>
    </section>

    <section class="section quote" id="message">
      <div class="wrap quote__inner">
        <div class="eyebrow">{e(m["label"])}</div>
        <blockquote class="quote__text">{quote}</blockquote>
        <p class="quote__sign">Dr. Jūlija Zamullo</p>
      </div>
    </section>

    <section class="section" id="services">
      <div class="wrap">
        <div class="section__head">
          <div class="eyebrow">{e(t["services_eyebrow"])}</div>
          <h2>{e(t["services_title"])}</h2>
          <p class="lead">{e(t["services_lead"])}</p>
        </div>
        <div class="services">{services}</div>
        <div class="expertise">
          <div class="eyebrow">{e(v["expertise_title"])}</div>
          <ul class="chips">{chips}</ul>
        </div>
      </div>
    </section>

    <section class="section section--alt" id="equipment">
      <div class="wrap">
        <div class="section__head">
          <div class="eyebrow">{e(q["label"])}</div>
          <h2>{e(q["title"])}</h2>
          <p class="lead">{e(q["lead"])}</p>
        </div>
        <div class="devices">{equipment}</div>
      </div>
    </section>

    <section class="section" id="approach">
      <div class="wrap">
        <div class="section__head">
          <div class="eyebrow">{e(t["approach_eyebrow"])}</div>
          <h2>{e(t["approach_title"])}</h2>
        </div>
        <div class="steps">{steps}</div>
      </div>
    </section>

    <section class="section section--alt" id="gallery">
      <div class="wrap">
        <div class="section__head">
          <div class="eyebrow">{e(t["gallery_eyebrow"])}</div>
          <h2>{e(t["gallery_title"])}</h2>
        </div>
        <div class="gallery">{gallery}</div>
      </div>
    </section>

    <section class="section" id="contact">
      <div class="wrap contact">
        <div>
          <div class="eyebrow">{e(t["contact_eyebrow"])}</div>
          <h2>{e(t["contact_title"])}</h2>
          <p class="lead">{e(t["contact_lead"])}</p>
        </div>
        <ul class="contact__list">{contact_list}</ul>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap footer__row">
      <span>{e(t["footer"])}</span>
      <div class="lang">{lang_links}</div>
    </div>
  </footer>
  <script src="{prefix}assets/js/header.js" defer></script>{analytics()}
</body>
</html>
"""


def main():
    for lang in LANGS:
        out = ROOT / page_dir(lang) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
