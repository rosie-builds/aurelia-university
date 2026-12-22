# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "calendar"
TITLE_EN = "Academic calendar"
TITLE_AR = "التقويم الأكاديمي"
DESC_EN = "Term dates, examination periods, results and deadlines for the 2026–27 academic year."
DESC_AR = "مواعيد الفصول وفترات الامتحانات والنتائج والمواعيد النهائية للعام ٢٠٢٦–٢٧."

def terms():
    out = ""
    for t in C.CALENDAR:
        rows = "".join(f"<tr><td><b>{T(a,b)}</b></td><td>{T(c,d)}</td></tr>" for a,b,c,d in t['rows'])
        out += f"""<div style="margin-block-end:clamp(24px,3vw,38px)" data-reveal>
          <h3 class="h3" style="margin-block-end:14px">{T(t['term_en'],t['term_ar'])}</h3>
          <div class="table-wrap"><table class="t"><thead><tr>
            <th style="width:34%">{T("Date","التاريخ")}</th><th>{T("Milestone","المحطة")}</th></tr></thead>
            <tbody>{rows}</tbody></table></div>
        </div>"""
    return out

def deadlines():
    rows = [
        ("15 Jan 2027","١٥ يناير ٢٠٢٧","Undergraduate applications close","إغلاق طلبات البكالوريوس"),
        ("05 Feb 2027","٥ فبراير ٢٠٢٧","Graduate applications close","إغلاق طلبات الدراسات العليا"),
        ("12 Mar 2027","١٢ مارس ٢٠٢٧","Decisions published","نشر القرارات"),
        ("30 Apr 2027","٣٠ أبريل ٢٠٢٧","Accommodation guarantee deadline","آخر موعد لضمان السكن"),
        ("21 Sep 2027","٢١ سبتمبر ٢٠٢٧","Registration and orientation week","أسبوع التسجيل والتعريف"),
        ("27 Sep 2027","٢٧ سبتمبر ٢٠٢٧","Teaching begins, 2027–28","بدء الدراسة ٢٠٢٧–٢٨"),
    ]
    body = "".join(f"<tr><td><b>{T(a,b)}</b></td><td>{T(c,d)}</td></tr>" for a,b,c,d in rows)
    return f'<div class="table-wrap" data-reveal><table class="t"><thead><tr><th style="width:34%">{T("Date","التاريخ")}</th><th>{T("Deadline","الموعد")}</th></tr></thead><tbody>{body}</tbody></table></div>'

def render():
    return (page_hero(SLUG,"Academic calendar","التقويم الأكاديمي","Academic calendar","التقويم الأكاديمي",
        "The 2026–27 year, published in full, including the dates people plan weddings and flights around.",
        "العام ٢٠٢٦–٢٧ كاملًا، بما في ذلك المواعيد التي يخطط الناس حولها للأعراس والسفر.")
        + f"""<section class="band-sm"><div class="wrap"><div class="two-col" style="align-items:start">
            <div>{terms()}</div>
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Key deadlines","المواعيد الحاسمة")}</span>
              <h2 class="h2" style="font-size:clamp(1.6rem,2.6vw,2.1rem)">{T("The dates that matter","المواعيد المهمة")}</h2>
              <p class="lede" style="font-size:.98rem">{T("Teaching weeks, examination periods and results dates are fixed two years ahead so that you can plan around them.","أسابيع الدراسة وفترات الامتحانات ومواعيد النتائج تُحدد قبل عامين لتخطط حولها.")}</p>
              {deadlines()}
            </div>
          </div></div></section>"""
        + cta_band("Planning around a date?","تخطط حول موعد؟",
                   "The registry publishes confirmed dates two years ahead. If a date is not here yet, it is not fixed yet — ask and we will tell you when it will be.",
                   "تنشر السجلات المواعيد المؤكدة قبل عامين. وإن لم يكن الموعد هنا فلم يُثبّت بعد، اسأل وسنخبرك متى سيُثبّت.",
                   ("about/#visit","Contact the registry","تواصل مع السجلات"), ("admissions/","Admissions","القبول")))
