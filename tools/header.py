"""Header controls shared by v1 and v2: language dropdown and burger menu.

Both use native <details>, so they work without JavaScript;
assets/js/header.js only closes them on outside click, Escape or link click.
"""
from html import escape as e
from urllib.parse import quote

from content import CONTACT

LANG_NAMES = {"lv": "Latviešu", "en": "English", "ru": "Русский", "de": "Deutsch"}
UI = {
    "lv": {"menu": "Izvēlne", "lang": "Valoda", "wa_cta": "Rakstīt ziņu", "social_label": "Rakstiet man",
           "wa_text": "Labdien! Vēlos pieteikties konsultācijai."},
    "en": {"menu": "Menu", "lang": "Language", "wa_cta": "Send a message", "social_label": "Message me",
           "wa_text": "Hello! I would like to book a consultation."},
    "ru": {"menu": "Меню", "lang": "Язык", "wa_cta": "Написать", "social_label": "Напишите мне",
           "wa_text": "Здравствуйте! Хочу записаться на консультацию."},
    "de": {"menu": "Menü", "lang": "Sprache", "wa_cta": "Nachricht schreiben", "social_label": "Schreiben Sie mir",
           "wa_text": "Guten Tag! Ich möchte einen Beratungstermin vereinbaren."},
}


ICON_INSTAGRAM = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="1.6">'
    '<rect x="3.2" y="3.2" width="17.6" height="17.6" rx="5"/><circle cx="12" cy="12" r="4.1"/></g>'
    '<circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg>'
)
ICON_WHATSAPP = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path d="M3.6 20.4l1.25-4.15A8.4 8.4 0 1 1 8 19.3z" fill="none" stroke="currentColor" '
    'stroke-width="1.6" stroke-linejoin="round"/>'
    '<path fill="currentColor" d="M8.9 8.1c.2-.45.45-.5.75-.5h.5c.2 0 .4.1.5.35l.7 1.65c.1.25 0 .5-.1.65l-.5.6'
    'c-.12.13-.13.33-.03.48.62 1.02 1.45 1.85 2.47 2.47.15.1.35.09.48-.03l.6-.5c.15-.12.4-.2.65-.1l1.65.7'
    'c.25.1.35.3.35.5v.5c0 .3-.05.55-.5.75-.65.3-1.45.45-2.25.15-2.2-.8-3.95-2.55-4.75-4.75-.3-.8-.15-1.6.15-2.25z"/></svg>'
)


def whatsapp_href(lang):
    return f'{CONTACT["whatsapp_href"]}?text={quote(UI[lang]["wa_text"])}'


def social(lang, cls="social"):
    """Instagram + WhatsApp icon links."""
    return (
        f'<div class="{cls}">'
        f'<a class="social__link social__link--ig" href="{e(CONTACT["instagram_href"])}" target="_blank" rel="noopener" '
        f'aria-label="Instagram {e(CONTACT["instagram"])}" title="Instagram">{ICON_INSTAGRAM}</a>'
        f'<a class="social__link social__link--wa" href="{e(whatsapp_href(lang))}" target="_blank" rel="noopener" '
        f'aria-label="WhatsApp" title="WhatsApp">{ICON_WHATSAPP}</a>'
        '</div>'
    )


CLINIC_UI = {
    "lv": {"label": "Kur pieņemu pacientus", "kind": "Klīnika"},
    "en": {"label": "Where I see patients", "kind": "Clinic"},
    "ru": {"label": "Где я принимаю", "kind": "Клиника"},
    "de": {"label": "Wo ich behandle", "kind": "Klinik"},
}


def clinic_row(lang):
    """(label, value html) for the contact list: the clinic where she sees patients."""
    ui, c = CLINIC_UI[lang], CONTACT
    value = (
        f'<span class="clinic"><span class="clinic__name">{e(ui["kind"])} {e(c["clinic"])}</span>'
        f'<span class="clinic__addr">{e(c["clinic_address"])}</span>'
        f'<span class="clinic__links"><a href="{e(c["clinic_href"])}" target="_blank" rel="noopener">{e(c["clinic_site"])}</a></span></span>'
    )
    return (ui["label"], value)


# Cloudflare Web Analytics (cookie-free, no IPs stored). Paste the site
# token from dash.cloudflare.com > Web Analytics; empty = no script.
CF_BEACON_TOKEN = "e5565602a4ca450eadf79d3f6272f5ab"


def analytics():
    if not CF_BEACON_TOKEN:
        return ""
    return (
        '\n  <script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" '
        f"data-cf-beacon='{{\"token\": \"{CF_BEACON_TOKEN}\"}}'></script>"
    )


def social_row(lang):
    """(label, value html) for the contact list: Instagram and WhatsApp icons."""
    return (UI[lang]["social_label"], social(lang, "social social--contact"))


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
        + social(lang, "social social--hdr") +
        f'<details class="dd dd--lang"><summary aria-label="{e(ui["lang"])}: {e(LANG_NAMES[lang])}">'
        f'{lang.upper()}<span class="dd__chev" aria-hidden="true"></span></summary>'
        f'<ul class="dd__panel">{options}</ul></details>'
        f'<details class="dd dd--menu"><summary aria-label="{e(ui["menu"])}">'
        '<span class="burger" aria-hidden="true"><span></span><span></span><span></span></span></summary>'
        f'<nav class="dd__panel" aria-label="{e(ui["menu"])}"><ul>{links}</ul>'
        + social(lang, "social social--menu") + '</nav></details>'
        '</div>'
    )
