"""Header controls shared by v1 and v2: language dropdown and burger menu.

Both use native <details>, so they work without JavaScript;
assets/js/header.js only closes them on outside click, Escape or link click.
"""
from html import escape as e

LANG_NAMES = {"lv": "Latviešu", "en": "English", "ru": "Русский", "de": "Deutsch"}
UI = {
    "lv": {"menu": "Izvēlne", "lang": "Valoda"},
    "en": {"menu": "Menu", "lang": "Language"},
    "ru": {"menu": "Меню", "lang": "Язык"},
    "de": {"menu": "Menü", "lang": "Sprache"},
}


def controls(lang, lang_hrefs, sections):
    """lang_hrefs: [(code, href)]; sections: [(id, label)]."""
    ui = UI[lang]
    options = "".join(
        f'<li><a href="{href}" hreflang="{l}" lang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>'
        f'<span class="dd__code">{l.upper()}</span>{e(LANG_NAMES[l])}</a></li>'
        for l, href in lang_hrefs
    )
    links = "".join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in sections)
    return (
        '<div class="hdr">'
        f'<details class="dd dd--lang"><summary aria-label="{e(ui["lang"])}: {e(LANG_NAMES[lang])}">'
        f'{lang.upper()}<span class="dd__chev" aria-hidden="true"></span></summary>'
        f'<ul class="dd__panel">{options}</ul></details>'
        f'<details class="dd dd--menu"><summary aria-label="{e(ui["menu"])}">'
        '<span class="burger" aria-hidden="true"><span></span><span></span><span></span></span></summary>'
        f'<nav class="dd__panel" aria-label="{e(ui["menu"])}"><ul>{links}</ul></nav></details>'
        '</div>'
    )
