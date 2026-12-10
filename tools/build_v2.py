"""Builds the v2 design under v2/ from tools/content.py + tools/content_v2.py.

Run:  python tools/build_v2.py
Output: v2/index.html (first language) and v2/<lang>/index.html for the others.
v2 is a design for review: its pages carry noindex so search engines keep using v1.
"""
from html import escape as e
from pathlib import Path

from content import CONTACT, LANGS, T
from content_v2 import EQUIPMENT, QUOTE, V2
from header import analytics, clinic_row, controls, social_row

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "v2"
# Work-focused photos, two rows of five.
STRIP = ["gallery-8", "gallery-2", "gallery-3", "gallery-10", "gallery-4",
         "gallery-11", "gallery-7", "gallery-9", "gallery-12", "gallery-6"]


def sub(lang):
    return "" if lang == LANGS[0] else f"{lang}/"


def render(lang):
    t, v, q, m = T[lang], V2[lang], EQUIPMENT[lang], QUOTE[lang]
    quote = "".join(
        f'<p class="quote__lead">{e(p)}</p>' if k == 0 else f"<p>{e(p)}</p>"
        for k, p in enumerate(m["paras"])
    )
    up = "../" if lang == LANGS[0] else "../../"   # to site root (assets)
    home = "" if lang == LANGS[0] else "../"       # to v2 root
    ids = ["profile", "services", "approach", "contact"]
    alt = f"Dr. Jūlija Zamullo — {t['role']}"

    langs = "".join(
        f'<a href="{(home + sub(l)) or './'}" hreflang="{l}" lang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>'
        for l in LANGS
    )
    menu_items = list(zip(ids, t["nav"]))
    menu_items.insert(2, ("equipment", q["nav"]))
    header_ctl = controls(lang, [(l, (home + sub(l)) or "./") for l in LANGS], menu_items)
    gear = "".join(
        f'<li><div class="label">{e(kind)}</div><h3>{e(name)}</h3><p>{e(text)}</p></li>'
        for name, kind, text in q["items"]
    )
    facts = "".join(
        f'<div class="fact"><div class="label">{e(k)}</div><div class="fact__value">{e(val)}</div></div>'
        for k, val in v["facts"]
    )
    about = "".join(f'<p class="muted">{e(p)}</p>' for p in t["about_p"])
    chips = "".join(f"<li>{e(x)}</li>" for x in v["expertise"])
    rows = "".join(
        f'<li><span class="rows__n">0{n}</span><h3>{e(h)}</h3><p>{e(p)}</p></li>'
        for n, (h, p) in enumerate(t["services"], 1)
    )
    steps = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in t["steps"])
    strip = "".join(
        f'<figure class="shot"><img src="{up}assets/img/photos/{n}.jpg" alt="{e(alt)}" loading="lazy"></figure>'
        for n in STRIP
    )
    c, lab = CONTACT, t["contact_labels"]
    contact = "".join(
        f"<li><span>{e(k)}</span><span>{val}</span></li>"
        for k, val in [
            (lab[0], f'<a href="{e(c["phone_href"])}">{e(c["phone"])}</a>'),
            (lab[1], f'<a href="{e(c["email_href"])}">{e(c["email"])}</a>'),
            social_row(lang),
            clinic_row(lang),
        ]
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(t["title"])}</title>
  <meta name="description" content="{e(t["description"])}">
  <meta name="robots" content="noindex">
  <link rel="icon" href="{up}assets/img/logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{up}assets/css/v2.css">
</head>
<body>
  <a class="skip" href="#main">{e(t["skip"])}</a>

  <header class="top">
    <div class="wrap top__row">
      <a class="mark" href="{(home + sub(lang)) or './'}"><img src="{up}assets/img/logo.svg" alt="" width="28" height="28">Dr. Jūlija Zamullo</a>
      {header_ctl}
    </div>
  </header>

  <main id="main">
    <section class="hero">
      <div class="wrap hero__grid">
        <div>
          <div class="label hero__role">{e(t["hero_eyebrow"])}</div>
          <h1>Dr. Jūlija Zamullo</h1>
          <p class="hero__lead">{e(t["hero_title"])}</p>
          <div class="hero__cta">
            <a class="btn" href="#contact">{e(t["cta_book"])}</a>
            <a class="link" href="#services">{e(t["cta_services"])}</a>
          </div>
        </div>
        <figure class="hero__photo"><img src="{up}assets/img/photos/portrait.jpg" alt="{e(alt)}" fetchpriority="high"></figure>
      </div>
    </section>

    <div class="facts"><div class="wrap facts__row">{facts}</div></div>

    <section class="section" id="profile">
      <div class="wrap split">
        <div class="split__side"><div class="label">{e(v["profile_label"])}</div><h2>{e(v["profile_title"])}</h2></div>
        <div class="profile">
          <div>
            <h3>{e(t["about_title"])}</h3>
            <div class="subhead">{about}</div>
            <div class="label subhead">{e(v["expertise_title"])}</div>
            <ul class="chips">{chips}</ul>
          </div>
          <figure class="shot"><img src="{up}assets/img/photos/about.jpg" alt="{e(alt)}" loading="lazy"></figure>
        </div>
      </div>
    </section>

    <section class="section quote" id="message">
      <div class="wrap split">
        <div class="split__side"><div class="label">{e(m["label"])}</div><p class="quote__sign">Dr. Jūlija Zamullo</p></div>
        <blockquote class="quote__text">{quote}</blockquote>
      </div>
    </section>

    <section class="section section--tint" id="services">
      <div class="wrap split">
        <div class="split__side"><div class="label">{e(t["services_eyebrow"])}</div><h2>{e(t["services_title"])}</h2></div>
        <ul class="rows">{rows}</ul>
      </div>
    </section>

    <section class="section" id="equipment">
      <div class="wrap split">
        <div class="split__side"><div class="label">{e(q["label"])}</div><h2>{e(q["title"])}</h2><p class="muted gear__lead">{e(q["lead"])}</p></div>
        <ul class="gear">{gear}</ul>
      </div>
    </section>

    <section class="section section--tint" id="approach">
      <div class="wrap">
        <div class="split">
          <div class="split__side"><div class="label">{e(t["approach_eyebrow"])}</div><h2>{e(t["approach_title"])}</h2></div>
          <div class="steps">{steps}</div>
        </div>
        <div class="strip">{strip}</div>
      </div>
    </section>
  </main>

  <section class="contact" id="contact">
    <div class="wrap split">
      <div>
        <div class="label">{e(t["contact_eyebrow"])}</div>
        <h2>{e(t["contact_title"])}</h2>
        <p class="contact__lead">{e(t["contact_lead"])}</p>
      </div>
      <ul class="contact__list">{contact}</ul>
    </div>
  </section>

  <footer class="footer">
    <div class="wrap footer__row"><span>{e(t["footer"])}</span><div class="langs">{langs}</div></div>
  </footer>
  <script src="{up}assets/js/header.js" defer></script>{analytics()}
</body>
</html>
"""


def main():
    for lang in LANGS:
        out = OUT / sub(lang) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
