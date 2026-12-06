"""Visual identity only; no recommendation or persistence rules."""

import base64
from html import escape
from pathlib import Path

import streamlit as st

from .catalog import photo_path


def hero_html(credits: dict) -> str:
    """Build an accessible, locally sourced hero with a photo-free fallback."""
    path = photo_path("poon-hill", credits)
    picture = attribution = ""
    if path is not None:
        try:
            data = base64.b64encode(path.read_bytes()).decode("ascii")
        except OSError:
            data = None
        if data:
            credit = credits["poon-hill"]
            picture = (f'<img class="hero-photo" src="data:image/jpeg;base64,{data}" '
                       f'alt="{escape(credit["caption"], quote=True)}">')
            attribution = (f'<div class="hero-credit">Poon Hill · Photo: {escape(credit["author"])} · '
                           f'<a href="{escape(credit["source_url"], quote=True)}">Wikimedia Commons</a> · '
                           f'<a href="{escape(credit["license_url"], quote=True)}">'
                           f'{escape(credit["license"])}</a> · display crop</div>')
    return f"""<section class="hero" aria-label="Welcome to HimalayaIQ">
    {picture}<div class="hero-shade"></div>
    <div class="hero-copy"><div class="eyebrow">NEPAL / TRAILS WITH A SENSE OF PLACE</div>
    <h1>HimalayaIQ<span class="nepali" lang="ne">हिमालयको यात्रा</span></h1>
    <p class="hero-tagline">Your journey through the Himalayas.</p>
    <p>From forest paths to mountain villages, find a trek that fits your time,
    interests and sense of adventure.</p>
    <div class="hero-tags"><span>Six researched journeys</span><span>Clear comparisons</span>
    <span>Explained recommendations</span></div></div>{attribution}</section>"""


def render_branding(credits: dict) -> None:
    stylesheet = Path(__file__).with_name("styles.css").read_text(encoding="utf-8")
    st.html(f"<style>{stylesheet}</style>" + hero_html(credits))
