# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "news"
TITLE_EN = "News & events"
TITLE_AR = "الأخبار والفعاليات"
DESC_EN = "Research findings, campus news, open days and public lectures at Aurelia University."
DESC_AR = "نتائج البحث وأخبار الحرم والأيام المفتوحة والمحاضرات العامة في جامعة أوريليا."

def filters():
    cats = []
    seen = set()
    for n in C.NEWS:
        if n['cat_en'] not in seen:
            seen.add(n['cat_en']); cats.append((n['cat_en'], n['cat_ar']))
    chips = f'<button class="chip" data-cat-filter="all" aria-pressed="true">{T("All","الكل")}</button>'
    chips += "".join(f'<button class="chip" data-cat-filter="{a}" aria-pressed="false">{T(a,b)}</button>' for a,b in cats)
    return f'<div class="chips" style="margin-block-end:26px" data-reveal>{chips}</div>'

def grid():
    cards = ""
    for i,n in enumerate(C.NEWS):
        cards += f"""<article class="card" data-cat="{n['cat_en']}" data-reveal style="--i:{i%3}">
          <div class="card-body">
            <span class="tag tag-plain">{T(n['cat_en'],n['cat_ar'])}</span>
            <h3 class="h3" style="font-size:1.2rem">{T(n['en'],n['ar'])}</h3>
            <p>{T(n['excerpt_en'],n['excerpt_ar'])}</p>
            <span class="small" style="margin-block-start:auto;padding-block-start:14px">{n['date']}</span>
          </div>
        </article>"""
    return f'<div class="grid g3" data-news-grid>{cards}</div>'

def events():
    rows = ""
    for e in C.EVENTS:
        rows += f"""<div class="row" style="grid-template-columns:110px 1fr auto">
          <span class="date">{e['date']}<br>{e['time']}</span>
          <span><h4>{T(e['en'],e['ar'])}</h4><span class="small">{T(e['place_en'],e['place_ar'])}</span></span>
          <span class="row-arrow">{ARROW}</span>
        </div>"""
    return f'<div class="rows">{rows}</div>'

def render():
    return (page_hero(SLUG,"News","الأخبار","News & events","الأخبار والفعاليات",
        "What changed this term: research results, campus works, and the dates worth putting in a calendar.",
        "ما تغيّر هذا الفصل: نتائج بحث وأعمال في الحرم ومواعيد تستحق أن تُسجّل في التقويم.")
        + f"""<section class="band-sm"><div class="wrap">
            {filters()}
            {grid()}
          </div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Events","الفعاليات")}</span>
              <h2 class="h2" style="font-size:clamp(1.8rem,3vw,2.6rem)">{T("Open days, lectures and deadlines","أيام مفتوحة ومحاضرات ومواعيد")}</h2>
              <p class="lede" style="font-size:1rem">{T("Public lectures are free and need no ticket. Open days are bookable a month ahead; the admissions office answers questions on the day without an appointment.","المحاضرات العامة مجانية دون تذاكر. والأيام المفتوحة تُحجز قبل شهر، وتجيب إدارة القبول على الأسئلة في اليوم نفسه دون موعد.")}</p>
              <p class="small">{T("Events office: events@aurelia.edu","مكتب الفعاليات: events@aurelia.edu")}</p>
            </div>
            <div data-reveal>{events()}</div>
          </div></div></section>"""
        + cta_band("Never miss a deadline","لا تفوّت موعدًا",
                   "The academic calendar lists every teaching week, examination period and results date for the year ahead.",
                   "التقويم الأكاديمي يعرض كل أسبوع دراسة وفترة امتحانات وموعد نتائج للسنة القادمة.",
                   ("calendar/","Open the calendar","افتح التقويم"), ("admissions/","Admissions","القبول")))
