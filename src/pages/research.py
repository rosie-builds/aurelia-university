# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "research"
TITLE_EN = "Research & institutes"
TITLE_AR = "البحث العلمي والمعاهد"
DESC_EN = "Six institutes, open-access publishing and doctoral funding at Aurelia University."
DESC_AR = "ستة معاهد ونشر مفتوح وتمويل للدكتوراه في جامعة أوريليا."

def institutes():
    cards = ""
    for i, ins in enumerate(C.INSTITUTES):
        cards += f"""<article class="card card-pad" data-reveal style="--i:{i%3}">
          <span class="tag">{T(ins['tag_en'],ins['tag_ar'])}</span>
          <h3 class="h3" style="margin-block:14px 10px;font-size:1.24rem">{T(ins['en'],ins['ar'])}</h3>
          <p style="margin:0;color:var(--muted);font-size:.92rem">{T(ins['blurb_en'],ins['blurb_ar'])}</p>
        </article>"""
    return f'<div class="grid g3">{cards}</div>'

def projects():
    cards = ""
    for i,p in enumerate(C.RESEARCH_PROJECTS):
        cards += f"""<article class="prog" data-reveal style="--i:{i%3}">
          <span class="fac">{T(p['tag_en'],p['tag_ar'])}</span>
          <h4>{T(p['en'],p['ar'])}</h4>
          <p style="margin:0;font-size:.88rem;color:var(--muted)">{T(p['blurb_en'],p['blurb_ar'])}</p>
        </article>"""
    return f'<div class="prog-grid">{cards}</div>'

def render():
    return (page_hero(SLUG,"Research","البحث","Research & institutes","البحث العلمي والمعاهد",
        "Six institutes, one rule: if it is published, it is open, with the data and the methods attached.",
        "ستة معاهد وقاعدة واحدة: كل ما يُنشر متاح، مع البيانات والمنهجية.")
        + f"""<section class="band-sm"><div class="wrap"><div class="stats" data-reveal>
            <div class="stat"><b data-count="6">6</b><span>{T("Institutes & centres","معاهد ومراكز")}</span></div>
            <div class="stat"><b>100%</b><span>{T("Open-access outputs","مخرجات مفتوحة")}</span></div>
            <div class="stat"><b data-count="9">9</b><span>{T("Partner countries","دول شريكة")}</span></div>
            <div class="stat"><b data-count="3">3</b><span>{T("Field stations","محطات ميدانية")}</span></div>
          </div></div></section>"""
        + f"""<section class="band"><div class="wrap">
            {section_head("Institutes","المعاهد","Where the work happens","حيث يجري العمل","Each institute runs its own budget, its own partnerships and its own publication record.","كل معهد يدير ميزانيته وشراكاته وسجل نشره.")}
            {institutes()}
          </div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("Selected projects","مشاريع مختارة","Six things we are working on now","ستة أعمال جارية الآن","", "", ("news/","Research news","أخبار البحث"))}
            {projects()}
          </div></section>"""
        + f"""<section class="band"><div class="wrap"><div class="split">
            <div style="border-radius:calc(var(--r-lg) + 6px);overflow:hidden;aspect-ratio:4/3;box-shadow:var(--shadow)" data-reveal>
              <img src="/assets/img/lab.jpg" alt="A research laboratory at Aurelia" loading="lazy" style="width:100%;height:100%;object-fit:cover">
            </div>
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("For researchers","للباحثين")}</span>
              <h2 class="h2">{T("Funded places, named supervisors, no ghost authorship","مقاعد ممولة ومشرفون محددون ودون تأليف وهمي")}</h2>
              <div class="rows">
                <div class="row" style="grid-template-columns:1fr auto"><span><h4>{T("Doctoral funding","تمويل الدكتوراه")}</h4><span class="small">{T("Stipend, fees and a research budget for every funded place","راتب ورسوم وميزانية بحث لكل مقعد ممول")}</span></span><span class="row-arrow">{ARROW}</span></div>
                <div class="row" style="grid-template-columns:1fr auto"><span><h4>{T("Fellowships","الزمالات")}</h4><span class="small">{T("Residential fellowships at the Institute for Advanced Study","زمالات إقامة في معهد الدراسات المتقدمة")}</span></span><span class="row-arrow">{ARROW}</span></div>
                <div class="row" style="grid-template-columns:1fr auto"><span><h4>{T("Ethics & integrity","الأخلاقيات والنزاهة")}</h4><span class="small">{T("Published protocols, registered trials, corrections in the open","بروتوكولات منشورة وتجارب مسجلة وتصحيحات علنية")}</span></span><span class="row-arrow">{ARROW}</span></div>
              </div>
              <a class="link" href="/admissions/">{T("Doctoral admissions","قبول الدكتوراه")} {ARROW}</a>
            </div>
          </div></div></section>"""
        + cta_band("Work with us","اعمل معنا",
                   "We co-design projects with public bodies, clinics and city governments, and publish what does not work as readily as what does.",
                   "نصمم المشاريع مع الجهات العامة والعيادات وحكومات المدن، وننشر ما لا ينجح كما ننشر ما ينجح."))
