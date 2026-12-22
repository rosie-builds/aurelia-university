# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "library"
TITLE_EN = "Library & museums"
TITLE_AR = "المكتبة والمتاحف"
DESC_EN = "Four libraries, four museums and open digital collections at Aurelia University."
DESC_AR = "أربع مكتبات وأربعة متاحف ومجموعات رقمية مفتوحة في جامعة أوريليا."

def libraries():
    rows = "".join(f"""<div class="row" style="grid-template-columns:1fr auto"><span><h4>{T(l['en'],l['ar'])}</h4><span class="small">{T(l['note_en'],l['note_ar'])}</span></span><span class="row-arrow">{ARROW}</span></div>""" for l in C.LIBRARIES)
    return f'<div class="rows" data-reveal>{rows}</div>'

def museums():
    cards = ""
    imgs = ["museum.jpg","library.jpg","lecture.jpg","courtyard.jpg"]
    for i,m in enumerate(C.MUSEUMS):
        cards += f"""<article class="card" data-reveal style="--i:{i%2}">
          <div class="card-media"><img src="/assets/img/{imgs[i%4]}" alt="" loading="lazy"></div>
          <div class="card-body">
            <h3 class="h3" style="font-size:1.2rem">{T(m['en'],m['ar'])}</h3>
            <p>{T(m['blurb_en'],m['blurb_ar'])}</p>
            <span class="pill-note" style="margin-block-start:auto"><span class="dot-gold"></span>{T(m['hours_en'],m['hours_ar'])}</span>
          </div>
        </article>"""
    return f'<div class="grid g2">{cards}</div>'

def hours():
    rows = [
        ("Term time","وقت الدراسة","Mon–Fri 08:00–23:00 · Sat–Sun 10:00–20:00","الاثنين–الجمعة ٨:٠٠–٢٣:٠٠ · السبت–الأحد ١٠:٠٠–٢٠:٠٠"),
        ("Examination periods","فترات الامتحانات","24 hours, staffed 08:00–22:00","٢٤ ساعة، بطاقم ٨:٠٠–٢٢:٠٠"),
        ("Vacations","العطلات","Mon–Fri 09:00–17:00","الاثنين–الجمعة ٩:٠٠–١٧:٠٠"),
        ("Archives & rare books","الأرشيف والكتب النادرة","By appointment, 48 hours' notice","بموعد، بإشعار ٤٨ ساعة"),
    ]
    body = "".join(f"<tr><td><b>{T(a,b)}</b></td><td>{T(c,d)}</td></tr>" for a,b,c,d in rows)
    return f"""<div class="table-wrap" data-reveal><table class="t"><thead><tr>
      <th>{T("Period","الفترة")}</th><th>{T("Opening hours","ساعات العمل")}</th></tr></thead><tbody>{body}</tbody></table></div>"""

def render():
    return (page_hero(SLUG,"Library & museums","المكتبة والمتاحف","Library & museums","المكتبة والمتاحف",
        "Four libraries, four museums and 240,000 digitised items that need no login to read.",
        "أربع مكتبات وأربعة متاحف و٢٤٠ ألف مادة مرقمنة لا تحتاج تسجيل دخول لقراءتها.")
        + f"""<section class="band-sm"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Libraries","المكتبات")}</span>
              <h2 class="h2" style="font-size:clamp(1.8rem,3vw,2.5rem)">{T("A place to work at 2am","مكان للعمل في الثانية صباحًا")}</h2>
              <p class="lede" style="font-size:1rem">{T("Subject librarians answer in person, not through a form. Every reading-list item is either in stock or requested within a week.","أمناء المكتبات يجيبون شخصيًا لا عبر نموذج، وكل مادة في القوائم متوفرة أو تُطلب خلال أسبوع.")}</p>
            </div>
            <div>{libraries()}</div>
          </div></div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("Museums & collections","المتاحف والمجموعات","Free, open, and honest about provenance","مجانية ومفتوحة وصريحة عن المصدر","Entry is free to everyone, not only to students, and the collections database is public.","الدخول مجاني للجميع لا للطلاب فقط، وقاعدة بيانات المجموعات علنية.")}
            {museums()}
          </div></section>"""
        + f"""<section class="band"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Digital collections","المجموعات الرقمية")}</span>
              <h2 class="h2" style="font-size:clamp(1.8rem,3vw,2.5rem)">{T("240,000 items, no login","٢٤٠ ألف مادة دون تسجيل")}</h2>
              <p class="lede" style="font-size:1rem">{T("Manuscripts, maps, photographs and the municipal archive, downloadable at full resolution with a provenance record for each folder.","مخطوطات وخرائط وصور وأرشيف بلدية، قابلة للتحميل بدقة كاملة مع سجل مصدر لكل ملف.")}</p>
            </div>
            <div>{hours()}</div>
          </div></div></section>"""
        + cta_band("Reading rooms are open to the public","قاعات القراءة مفتوحة للجميع",
                   "Bring photo ID, register at the desk, and you can read anything in the building that day.",
                   "أحضر إثبات هوية وسجّل في المكتب، ويمكنك قراءة أي شيء في المبنى في اليوم نفسه.",
                   ("about/#visit","Plan a visit","خطط للزيارة"), ("campus/","Campus map","خريطة الحرم")))
