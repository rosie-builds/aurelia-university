# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "academics"
TITLE_EN = "Faculties & programmes"
TITLE_AR = "الكليات والبرامج"
DESC_EN = "Nine faculties, fifty-eight undergraduate, graduate and doctoral programmes at Aurelia University."
DESC_AR = "تسع كليات وثمانية وخمسون برنامجًا للبكالوريوس والدراسات العليا والدكتوراه في جامعة أوريليا."

def intro():
    return f"""<section class="band-sm"><div class="wrap">
      <div class="stats" data-reveal>
        <div class="stat"><b data-count="9">9</b><span>{T("Faculties","كليات")}</span></div>
        <div class="stat"><b data-count="58">58</b><span>{T("Programmes","برنامجًا")}</span></div>
        <div class="stat"><b data-count="42">42</b><span>{T("Departments","قسمًا")}</span></div>
        <div class="stat"><b>6:1</b><span>{T("Students per tutor","طالب لكل مشرف")}</span></div>
      </div>
    </div></section>"""

def faculty_blocks():
    out = ""
    for i, f in enumerate(C.FACULTIES):
        progs = [p for p in C.PROGRAMMES if p['fac'] == f['slug']]
        depts = "".join(f'<li>{T(d_en,d_ar)}</li>' for d_en,d_ar in zip(f['depts_en'], f['depts_ar']))
        out += f"""<article id="{f['slug']}" style="padding-block:clamp(28px,3.5vw,46px);border-block-start:1px solid var(--line)" data-reveal>
          <div class="two-col" style="align-items:start">
            <div class="stack" style="gap:12px">
              <span class="eyebrow">{i+1:02d} · {T(f"{len(progs)} programmes", f"{len(progs)} برامج")}</span>
              <h3 class="h2" style="font-size:clamp(1.6rem,2.6vw,2.2rem)">{T(f['en'],f['ar'])}</h3>
              <p class="lede" style="font-size:1.02rem">{T(f['blurb_en'],f['blurb_ar'])}</p>
            </div>
            <div>
              <h4 class="h4" style="margin-block-end:12px">{T("Departments","الأقسام")}</h4>
              <ul style="list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px">
                {depts.replace('<li>','<li class="chip" style="font-size:.8rem">')}
              </ul>
              <a class="link" style="margin-block-start:22px" href="#programmes">{T("See programmes","عرض البرامج")} {ARROW}</a>
            </div>
          </div>
        </article>"""
    return out

def catalogue():
    opts = "".join(f'<option value="{f["slug"]}" data-en="{f["en"]}" data-ar="{f["ar"]}">{f["en"]}</option>' for f in C.FACULTIES)
    cards = ""
    for p in C.PROGRAMMES:
        fac = next(f for f in C.FACULTIES if f['slug'] == p['fac'])
        title_attr = f"{p['en']} {p['ar']} {fac['en']} {fac['ar']}".lower()
        mode_en = "Hybrid" if p['mode'] == 'hybrid' else "On campus"
        mode_ar = "مختلط" if p['mode'] == 'hybrid' else "في الحرم"
        cards += f"""<article class="prog" data-level="{p['level']}" data-fac="{p['fac']}" data-title="{title_attr}">
          <span class="fac">{T(fac['en'],fac['ar'])}</span>
          <h4>{T(p['en'],p['ar'])}</h4>
          <div class="meta">
            <span>{T(C.LEVELS[p['level']]['en'],C.LEVELS[p['level']]['ar'])}</span><span>·</span>
            <span>{T(p['d_en'],p['d_ar'])}</span><span>·</span>
            <span>{T(mode_en,mode_ar)}</span>
          </div>
        </article>"""
    return f"""<section class="band" id="programmes" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
      {section_head("Programme catalogue","دليل البرامج","Every degree we teach","كل درجة ندرّسها","Filter by level, faculty or keyword. Each card shows the award length and whether it runs on campus or hybrid.","صفّ حسب المرحلة أو الكلية أو كلمة مفتاحية. كل بطاقة تعرض مدة الدرجة ونمط الدراسة.")}
      <div class="filters" data-reveal>
        <div class="chips" role="group" aria-label="Level">
          <button class="chip" data-level="all" aria-pressed="true">{T("All levels","كل المراحل")}</button>
          <button class="chip" data-level="ug" aria-pressed="false">{T("Undergraduate","بكالوريوس")}</button>
          <button class="chip" data-level="pg" aria-pressed="false">{T("Graduate","دراسات عليا")}</button>
          <button class="chip" data-level="phd" aria-pressed="false">{T("Doctoral","دكتوراه")}</button>
        </div>
        <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center">
          <label class="field" aria-label="Search programmes">
            <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="7" cy="7" r="4.4" stroke="currentColor" stroke-width="1.3"/><path d="M10.4 10.4 14 14" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>
            <input type="search" placeholder="Search programmes" data-ph-en="Search programmes" data-ph-ar="ابحث في البرامج" data-prog-search>
          </label>
          <select class="select" data-fac-select aria-label="Faculty">
            <option value="all" data-en="All faculties" data-ar="كل الكليات">All faculties</option>
            {opts}
          </select>
        </div>
      </div>
      <p class="count" style="margin-block-end:18px"><span data-prog-count>58</span> {T("programmes","برنامجًا")}</p>
      <div class="prog-grid" data-prog-grid>{cards}</div>
      <p class="empty" data-prog-empty>{T("No programmes match those filters. Try a broader search.","لا توجد برامج تطابق هذه المرشحات. جرّب بحثًا أوسع.")}</p>
    </div></section>"""

def teaching():
    items = [
        ("Seminars, not lectures","حلقات نقاش لا محاضرات","Most modules meet in groups of twelve to sixteen. You are expected to speak, and assessed on whether you did.","معظم المقررات في مجموعات من ١٢ إلى ١٦ طالبًا، والمشاركة متوقعة ويُقيّم بها أداؤك."),
        ("Assessment you can see","تقييم واضح","Every module publishes its assessment pattern before you choose it: coursework, exam, portfolio or oral.","كل مقرر ينشر نمط تقييمه قبل اختيارك: أعمال، امتحان، ملف، أو شفهي."),
        ("One supervisor, named early","مشرف مسمّى مبكرًا","Doctoral students are admitted only to a named supervisor, with funding attached to that place.","لا يُقبل طالب دكتوراه إلا لمشرف محدد، والتمويل مرتبط بهذا المقعد."),
    ]
    cards = "".join(f"""<div class="card-flat" data-reveal style="--i:{i}"><h4 style="margin:0 0 8px">{T(a,b)}</h4><p class="small" style="margin:0">{T(c,d)}</p></div>""" for i,(a,b,c,d) in enumerate(items))
    return f"""<section class="band"><div class="wrap">
      {section_head("How we teach","كيف ندرّس","Small rooms, published rules","غرف صغيرة وقواعد معلنة")}
      <div class="grid g3">{cards}</div>
    </div></section>"""

def render():
    return (page_hero(SLUG,"Academics","الكليات","Faculties & programmes","الكليات والبرامج",
                      "Nine faculties, forty-two departments, and a catalogue that tells you what you will actually study.",
                      "تسع كليات واثنان وأربعون قسمًا ودليل يوضح ما ستدرسه فعليًا.")
            + intro()
            + f'<section class="band-sm"><div class="wrap">{faculty_blocks()}</div></section>'
            + catalogue() + teaching()
            + cta_band("Not sure which programme fits?","لا تعرف أي برنامج يناسبك؟",
                       "Tell us what you want to be able to do in four years, and an adviser will answer with two or three honest options.",
                       "أخبرنا بما تريد أن تكون قادرًا عليه بعد أربع سنوات، وسيجيبك مرشد بخيارين أو ثلاثة صادقة."))
