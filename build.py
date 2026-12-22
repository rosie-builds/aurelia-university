# -*- coding: utf-8 -*-
"""Static site generator for Aurelia University."""
import os, shutil, sys, html
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
import content as C
import pages as PG

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")

from helpers import esc, T, CREST, ARROW, cta_band, page_hero, section_head, head, header, footer

def page(slug, title_en, title_ar, desc_en, desc_ar, body):
    return head(title_en, title_ar, desc_en, desc_ar, slug) + header(slug) + '<main id="main">' + body + "</main>" + footer()

def write(slug, html_text):
    d = OUT if slug == "home" else os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_text)

def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets", "img"), exist_ok=True)
    for f in ("styles.css", "app.js"):
        shutil.copy(os.path.join(ROOT, "src", "static", f), os.path.join(OUT, "assets", f))
    for f in os.listdir(os.path.join(ROOT, "src", "static", "img")):
        shutil.copy(os.path.join(ROOT, "src", "static", "img", f), os.path.join(OUT, "assets", "img", f))
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#0F5F50"/><path d="M20 6.5 32 12v9.6c0 7-5 12.2-12 14.4-7-2.2-12-7.4-12-14.4V12L20 6.5Z" fill="none" stroke="#F7F2E8" stroke-width="1.4"/><path d="M15.4 26.6 20 14.2l4.6 12.4M17.2 22.6h5.6" fill="none" stroke="#F7F2E8" stroke-width="1.4" stroke-linecap="round"/></svg>')
    for mod in PG.PAGES:
        slug = mod.SLUG
        write(slug, page(slug, mod.TITLE_EN, mod.TITLE_AR, mod.DESC_EN, mod.DESC_AR, mod.render()))
        print("built", slug)

if __name__ == "__main__":
    build()
