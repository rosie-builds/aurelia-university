# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "about"
TITLE_EN = "About Aurelia"
TITLE_AR = "عن أوريليا"
DESC_EN = "History, governance, leadership and how to visit Aurelia University in Aldermere."
DESC_AR = "التاريخ والحكم والقيادة وكيفية زيارة جامعة أوريليا في ألدرمير."

def facts():
    rows = "".join(f'<div class="kv"><span>{T(f["k_en"],f["k_ar"])}</span><b>{T(f["v_en"],f["v_ar"])}</b></div>' for f in C.FACTS)
    return f'<div class="aside-card" data-reveal>{rows}</div>'

def history():
    out = ""
    for i,h in enumerate(C.HISTORY):
        out += f"""<div class="step" data-reveal style="--i:{i%4}">
          <span class="num">{h['y']}</span>
          <div><p style="margin:0;color:var(--ink-2);font-size:.98rem">{T(h['en'],h['ar'])}</p></div>
        </div>"""
    return out

def leadership():
    cards = ""
    for i,p in enumerate(C.LEADERSHIP):
        cards += f"""<article class="card card-pad" data-reveal style="--i:{i%3}">
          <span class="eyebrow" style="margin-block-end:14px">{T(p['role_en'],p['role_ar'])}</span>
          <h3 class="h3" style="font-size:1.16rem;margin-block-end:10px">{T(p['en'],p['ar'])}</h3>
          <p style="margin:0;color:var(--muted);font-size:.9rem">{T(p['bio_en'],p['bio_ar'])}</p>
        </article>"""
    return f'<div class="grid g3">{cards}</div>'

def governance():
    items = [
        ("Council","المجلس","Fifteen members, a majority from outside the university, meeting four times a year. Minutes are published within a month.","خمسة عشر عضوًا، غالبيتهم من خارج الجامعة، يجتمعون أربع مرات سنويًا وتُنشر المحاضر خلال شهر."),
        ("Senate","مجلس الجامعة","The academic authority: admissions standards, programme approval and research integrity. Elected staff and students sit on it.","السلطة الأكاديمية: معايير القبول واعتماد البرامج والنزاهة البحثية، بعضوية منتخبة من الموظفين والطلاب."),
        ("Students' union","اتحاد الطلاب","Independent of the university, funded by a block grant, with a seat on every major committee.","مستقل عن الجامعة، ممول بمنحة إجمالية، وله مقعد في كل لجنة رئيسية."),
    ]
    return f'<div class="grid g3">{"".join(f"""<div class="card-flat" data-reveal style="--i:{i}"><h4 style="margin:0 0 8px">{T(a,b)}</h4><p class="small" style="margin:0">{T(c,d)}</p></div>""" for i,(a,b,c,d) in enumerate(items))}</div>'

def visit():
    return f"""<section class="band" id="visit" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="two-col">
      <div class="stack" data-reveal>
        <span class="eyebrow">{T("Visit & contact","الزيارة والتواصل")}</span>
        <h2 class="h2" style="font-size:clamp(1.8rem,3vw,2.6rem)">{T("Find us in Aldermere","تجدنا في ألدرمير")}</h2>
        <p class="lede" style="font-size:1rem">{T("The main campus is a fifteen-minute walk from Aldermere station, on the north bank of the Alde. Visitors sign in at the Great Hall lodge.","الحرم الرئيسي على خمس عشرة دقيقة سيرًا من محطة ألدرمير، على الضفة الشمالية لنهر ألدي. يسجّل الزوار في بوابة القاعة الكبرى.")}</p>
        <div class="rows">
          <div class="row" style="grid-template-columns:1fr auto"><span><h4>{T("Postal address","العنوان البريدي")}</h4><span class="small">{T(C.CONTACT['addr_en'],C.CONTACT['addr_ar'])}</span></span><span class="row-arrow">{ARROW}</span></div>
          <div class="row" style="grid-template-columns:1fr auto"><span><h4>{T("Admissions","القبول")}</h4><span class="small">admissions@aurelia.edu · {C.CONTACT['phone']}</span></span><span class="row-arrow">{ARROW}</span></div>
          <div class="row" style="grid-template-columns:1fr auto"><span><h4>{T("Getting here","الوصول")}</h4><span class="small">{T("Rail to Aldermere, then bus 4 or a 15-minute walk along Mill Lane.","بالقطار إلى ألدرمير، ثم الحافلة ٤ أو ١٥ دقيقة سيرًا في ميل لين.")}</span></span><span class="row-arrow">{ARROW}</span></div>
        </div>
      </div>
      <div data-reveal>
        <div style="border-radius:var(--r-lg);overflow:hidden;border:1px solid var(--line);background:var(--surface);padding:22px">
          <svg viewBox="0 0 400 300" role="img" aria-label="Illustrative map of the Aldermere campus" style="width:100%;height:auto;border-radius:14px;background:var(--surface-2)">
            <rect width="400" height="300" fill="none"/>
            <path d="M0 214 C70 196 120 232 190 220 C260 208 320 236 400 222 L400 300 L0 300 Z" fill="#0F5F50" opacity=".14"/>
            <path d="M0 214 C70 196 120 232 190 220 C260 208 320 236 400 222" stroke="#0F5F50" stroke-width="1.4" fill="none" opacity=".55"/>
            <g stroke="currentColor" stroke-width="1" opacity=".22">
              <path d="M40 0v300M120 0v300M200 0v300M280 0v300M360 0v300"/>
              <path d="M0 60h400M0 120h400M0 180h400"/>
            </g>
            <rect x="60" y="70" width="86" height="58" rx="8" fill="currentColor" opacity=".1"/>
            <rect x="170" y="52" width="120" height="46" rx="8" fill="currentColor" opacity=".1"/>
            <rect x="170" y="118" width="66" height="66" rx="8" fill="currentColor" opacity=".1"/>
            <rect x="256" y="118" width="94" height="42" rx="8" fill="currentColor" opacity=".1"/>
            <rect x="60" y="146" width="86" height="42" rx="8" fill="currentColor" opacity=".1"/>
            <circle cx="200" cy="200" r="4.5" fill="#A97C36"/>
            <text x="200" y="196" font-family="Inter, sans-serif" font-size="9" fill="currentColor" opacity=".6" text-anchor="middle">Great Hall</text>
            <text x="103" y="104" font-family="Inter, sans-serif" font-size="8" fill="currentColor" opacity=".55" text-anchor="middle">Memorial Library</text>
            <text x="230" y="80" font-family="Inter, sans-serif" font-size="8" fill="currentColor" opacity=".55" text-anchor="middle">Engineering quad</text>
            <text x="203" y="156" font-family="Inter, sans-serif" font-size="8" fill="currentColor" opacity=".55" text-anchor="middle">Museums</text>
          </svg>
          <p class="small" style="margin:14px 0 0">{T("Illustrative campus plan — not to scale.","مخطط توضيحي للحرم — ليس بمقياس رسم.")}</p>
        </div>
      </div>
    </div></div></section>"""

def render():
    return (page_hero(SLUG,"About","عن الجامعة","About Aurelia","عن أوريليا",
        "Founded in 1869 as a college with four chairs and sixty-one students. Still arguing about what counts as proof.",
        "تأسست عام ١٨٦٩ بكلية وأربعة كراسي وواحد وستين طالبًا. وما زالت تجادل في معنى الدليل.")
        + f"""<section class="band-sm"><div class="wrap"><div class="two-col" style="align-items:start">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Mission","الرسالة")}</span>
              <h2 class="h2" style="font-size:clamp(1.8rem,3vw,2.6rem)">{T("Teach people to check","علّم الناس أن يتحققوا")}</h2>
              <p class="lede" style="font-size:1.02rem">{T("Aurelia exists to make careful thinking ordinary: to teach people to read a claim, find its evidence, and say plainly when the evidence is not there. Everything else — the faculties, the institutes, the museums — is machinery for that habit.","وُجدت أوريليا لتجعل التفكير الحذر أمرًا عاديًا: أن يتعلم الناس قراءة الادعاء والوصول إلى دليله والقول بصراحة حين لا يوجد دليل. وكل ما عدا ذلك من كليات ومعاهد ومتاحف هو آلات لهذه العادة.")}</p>
              <p class="lede" style="font-size:1.02rem">{T("We are not the oldest university in the world, and we are not trying to be the most quoted. We are trying to be the one whose graduates you would trust with a decision.","لسنا أقدم جامعة في العالم ولا نسعى لنكون الأكثر اقتباسًا، بل الجامعة التي تثق بتخريجيها في اتخاذ قرار.")}</p>
            </div>
            {facts()}
          </div></div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("History","التاريخ","One hundred and fifty-seven years","مئة وسبعة وخمسون عامًا")}
            <div class="steps">{history()}</div>
          </div></section>"""
        + f"""<section class="band"><div class="wrap">
            {section_head("Leadership","القيادة","Who is accountable","من يتحمل المسؤولية","Five people, published portfolios, and office hours that anyone can book.","خمسة أشخاص وحقائب معلنة وساعات مكتبية يمكن لأي أحد حجزها.")}
            {leadership()}
          </div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("Governance","الحكم","Three bodies, published minutes","ثلاثة مجالس ومحاضر منشورة")}
            {governance()}
          </div></section>"""
        + visit()
        + cta_band("Questions before you apply?","أسئلة قبل التقديم؟",
                   "An adviser will answer within two working days, and will tell you when a programme is not right for you.",
                   "يجيب المرشد خلال يومي عمل، وسيخبرك حين لا يناسبك البرنامج.",
                   ("admissions/","Admissions & aid","القبول والمنح"), ("campus/","Campus life","الحياة الجامعية")))
