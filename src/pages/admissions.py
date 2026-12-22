# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "admissions"
TITLE_EN = "Admissions & financial aid"
TITLE_AR = "القبول والمساعدات المالية"
DESC_EN = "How to apply to Aurelia University: deadlines, requirements, tuition and need-based scholarships."
DESC_AR = "كيف تتقدم إلى جامعة أوريليا: المواعيد والشروط والرسوم والمنح حسب الحاجة."

def steps():
    out = ""
    for i,(s) in enumerate(C.ADMISSION_STEPS):
        out += f"""<div class="step" data-reveal style="--i:{i}">
          <span class="num">{i+1:02d}</span>
          <div><h4>{T(s['en'],s['ar'])}</h4><p>{T(s['d_en'],s['d_ar'])}</p></div>
        </div>"""
    return out

def deadlines():
    rows = [
        ("15 Jan 2027","١٥ يناير ٢٠٢٧","Undergraduate, all faculties","البكالوريوس، كل الكليات","Equal consideration","نظر متساوٍ"),
        ("05 Feb 2027","٥ فبراير ٢٠٢٧","Graduate taught programmes","برامج الدراسات العليا","Most programmes","معظم البرامج"),
        ("26 Feb 2027","٢٦ فبراير ٢٠٢٧","Doctoral applications","طلبات الدكتوراه","For funded places","للمقاعد الممولة"),
        ("30 Apr 2027","٣٠ أبريل ٢٠٢٧","Accommodation guarantee","ضمان السكن","First-year undergraduates","طلاب البكالوريوس الجدد"),
        ("31 May 2027","٣١ مايو ٢٠٢٧","Late undergraduate round","الجولة المتأخرة للبكالوريوس","Where places remain","حيث تتوفر مقاعد"),
    ]
    body = "".join(f"<tr><td><b>{T(a,b)}</b></td><td>{T(c,d)}</td><td>{T(e,f)}</td></tr>" for a,b,c,d,e,f in rows)
    return f"""<div class="table-wrap" data-reveal><table class="t">
      <thead><tr><th>{T("Date","التاريخ")}</th><th>{T("What closes","ما يُغلق")}</th><th>{T("Notes","ملاحظات")}</th></tr></thead>
      <tbody>{body}</tbody></table></div>"""

def fees():
    rows = "".join(f"<tr><td>{T(a,b)}</td><td style='text-align:end'><b>{T(c,d)}</b></td></tr>" for a,b,c,d in [(x['en'],x['ar'],x['fee_en'],x['fee_ar']) for x in C.TUITION])
    return f"""<div class="table-wrap" data-reveal><table class="t">
      <thead><tr><th>{T("Category","الفئة")}</th><th style="text-align:end">{T("2027–28","٢٠٢٧–٢٨")}</th></tr></thead>
      <tbody>{rows}</tbody></table></div>
      <p class="small" style="margin-block-start:14px">{T("Illustrative figures for this concept site. Real fees, bursaries and loan arrangements would be published by the finance office each year.","أرقام توضيحية لهذا الموقع التصوري. الرسوم والمنح وترتيبات القروض الحقيقية تنشرها الإدارة المالية سنويًا.")}</p>"""

def faq():
    out = ""
    for i,q in enumerate(C.FAQ):
        out += f"""<div class="acc-item">
          <button class="acc-btn" aria-expanded="false"><span>{T(q['en'],q['ar'])}</span><i aria-hidden="true"></i></button>
          <div class="acc-panel"><div>{T(q['a_en'],q['a_ar'])}</div></div>
        </div>"""
    return f'<div class="acc" data-single="true" data-reveal>{out}</div>'

def requirements():
    items = [
        ("Undergraduate","البكالوريوس",["Three A-levels or equivalent, grades published per programme","One 500-word statement","Two academic references","Portfolio for studio and art programmes"],
         ["ثلاثة مقررات A-level أو ما يعادلها بدرجات معلنة لكل برنامج","بيان من ٥٠٠ كلمة","خطابا توصية أكاديميان","ملف أعمال لبرامج الاستوديو والفنون"]),
        ("Graduate","الدراسات العليا",["A good honours degree in a relevant field","Statement of purpose and CV","Two references, one academic","Research proposal for doctoral entry"],
         ["درجة جيدة في تخصص ذي صلة","بيان هدف وسيرة ذاتية","خطابا توصية، أحدهما أكاديمي","مقترح بحثي للدكتوراه"]),
        ("English language","اللغة الإنجليزية",["IELTS 7.0 overall, 6.5 in each band, or equivalent","Waived if your degree was taught in English","Pre-sessional courses for conditional offers"],
         ["آيلتس ٧٫٠ إجمالًا و٦٫٥ في كل مهارة أو ما يعادله","يُعفى إذا كانت درجتك بالإنجليزية","دورات تحضيرية للقبول المشروط"]),
    ]
    cards = ""
    for i,(a,b,en,ar) in enumerate(items):
        lis = "".join(f"<li>{T(x,y)}</li>" for x,y in zip(en,ar))
        cards += f"""<div class="card-flat" data-reveal style="--i:{i}">
          <h4 style="margin:0 0 14px">{T(a,b)}</h4>
          <ul style="margin:0;padding-inline-start:18px;display:grid;gap:8px;font-size:.9rem;color:var(--ink-2)">{lis}</ul>
        </div>"""
    return f'<div class="grid g3">{cards}</div>'

def render():
    return (page_hero(SLUG,"Admissions","القبول","Admissions & financial aid","القبول والمساعدات المالية",
        "One form, no fee, and a published decision date. Aid is assessed on household income alone.",
        "نموذج واحد دون رسوم وموعد قرار منشور. وتُقيّم المساعدات على دخل الأسرة فقط.")
        + f"""<section class="band-sm"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Key dates","المواعيد")}</span>
              <h2 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.4rem)">{T("Deadlines for 2027 entry","مواعيد القبول ٢٠٢٧")}</h2>
              <p class="lede" style="font-size:1rem">{T("Applications are considered in the order they are complete, not the order they are started.","تُنظر الطلبات حسب اكتمالها لا حسب وقت بدئها.")}</p>
            </div>
            <div class="aside-card" data-reveal>
              <div class="kv"><span>{T("Application fee","رسوم التقديم")}</span><b>{T("None","لا توجد")}</b></div>
              <div class="kv"><span>{T("Decision date","موعد القرار")}</span><b>12 Mar 2027</b></div>
              <div class="kv"><span>{T("Interviews","المقابلات")}</span><b>{T("Shortlisted only","للمرشحين فقط")}</b></div>
              <div class="kv"><span>{T("Deferred entry","تأجيل الدخول")}</span><b>{T("One year","سنة واحدة")}</b></div>
            </div>
          </div>
          <div style="margin-block-start:clamp(30px,4vw,48px)">{deadlines()}</div>
        </div></section>"""
        + f"""<section class="band" id="apply" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("How to apply","كيف تتقدم","Six steps, no surprises","ست خطوات دون مفاجآت")}
            <div class="steps">{steps()}</div>
          </div></section>"""
        + f"""<section class="band"><div class="wrap">
            {section_head("Requirements","الشروط","What you need to send","ما تحتاج إرساله")}
            {requirements()}
          </div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Fees & funding","الرسوم والتمويل")}</span>
              <h2 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.4rem)">{T("What it costs, and who pays","كم يكلّف، ومن يدفع")}</h2>
              <p class="lede" style="font-size:1rem">{T("Two hundred and forty need-based awards a year, assessed once, confirmed with your offer. No separate scholarship essay and no fee to apply for aid.","٢٤٠ منحة حسب الحاجة سنويًا، تُقيّم مرة واحدة وتُثبّت مع القبول، دون مقال منفصل ودون رسوم لطلب المساعدة.")}</p>
              <a class="link" href="/alumni/">{T("How giving funds these places","كيف يمول الدعم هذه المقاعد")} {ARROW}</a>
            </div>
            <div>{fees()}</div>
          </div></div></section>"""
        + f"""<section class="band"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Questions","أسئلة")}</span>
              <h2 class="h2" style="font-size:clamp(1.7rem,2.8vw,2.4rem)">{T("Answered plainly","إجابات صريحة")}</h2>
              <p class="lede" style="font-size:1rem">{T("If your question is not here, the admissions office answers email within two working days.","إن لم يكن سؤالك هنا، تجيب إدارة القبول على البريد خلال يومي عمل.")}</p>
              <p class="small">{T("admissions@aurelia.edu","admissions@aurelia.edu")}</p>
            </div>
            <div>{faq()}</div>
          </div></div></section>"""
        + cta_band("Ready when you are","جاهز حين تكون جاهزًا",
                   "The form saves as you go. You can start tonight and finish next week.",
                   "يُحفظ النموذج أثناء العمل. يمكنك البدء الليلة والإكمال الأسبوع القادم."))
