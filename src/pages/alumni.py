# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "alumni"
TITLE_EN = "Alumni & giving"
TITLE_AR = "الخريجون والدعم"
DESC_EN = "The Aurelia alumni network and how giving funds scholarships, research and the museums."
DESC_AR = "شبكة خريجي أوريليا وكيف يمول الدعم المنح والبحث والمتاحف."

ALUMNI = [
    ("Sara El-Masry","سارة المصري","Class of 2004 · Architect, Cairo","دفعة ٢٠٠٤ · معمارية، القاهرة",
     "Designed the flood-resilient housing standard now used in three delta governorates.","صممت معيار الإسكان المقاوم للفيضانات المستخدم في ثلاث محافظات بالدلتا."),
    ("Daniel Okoro","دانيال أوكورو","Class of 1998 · Physician & researcher","دفعة ١٩٩٨ · طبيب وباحث",
     "Led the primary-care trial that cut unnecessary antibiotic prescribing by a fifth.","قاد تجربة الرعاية الأولية التي خفّضت وصف المضادات غير الضرورية بالخُمس."),
    ("Hana Ito","هانا إيتو","Class of 2012 · Materials engineer","دفعة ٢٠١٢ · مهندسة مواد",
     "Works on sodium-ion storage; holds four patents on electrode coatings.","تعمل على تخزين الصوديوم، ولها أربع براءات في تغليف الأقطاب."),
    ("Yusuf Karim","يوسف كريم","Class of 2009 · Public lawyer","دفعة ٢٠٠٩ · محامٍ عام",
     "Wrote the freedom-of-information guidance adopted by two national regulators.","كتب إرشادات حرية المعلومات التي تبنّتها جهتان تنظيميتان وطنيتان."),
]

def people():
    cards = ""
    for i,(n_en,n_ar,role_en,role_ar,b_en,b_ar) in enumerate(ALUMNI):
        cards += f"""<article class="card card-pad" data-reveal style="--i:{i%2}">
          <span class="eyebrow" style="margin-block-end:12px">{T(role_en,role_ar)}</span>
          <h3 class="h3" style="font-size:1.2rem;margin-block-end:10px">{T(n_en,n_ar)}</h3>
          <p style="margin:0;color:var(--muted);font-size:.9rem">{T(b_en,b_ar)}</p>
        </article>"""
    return f'<div class="grid g2">{cards}</div>'

def giving():
    cards = ""
    for i,g in enumerate(C.GIVING):
        cards += f"""<div class="card-flat" data-reveal style="--i:{i}">
          <div style="display:flex;justify-content:space-between;align-items:start;gap:12px">
            <h4 style="margin:0">{T(g['en'],g['ar'])}</h4>
            <span class="tag">{T(g['amt_en'],g['amt_ar'])}</span>
          </div>
          <p class="small" style="margin:12px 0 0">{T(g['d_en'],g['d_ar'])}</p>
        </div>"""
    return f'<div class="grid g2">{cards}</div>'

def render():
    return (page_hero(SLUG,"Alumni & giving","الخريجون والدعم","Alumni & giving","الخريجون والدعم",
        "Eighty thousand alumni, one useful question: what would make the next student's four years possible?",
        "ثمانون ألف خريج وسؤال واحد مفيد: ما الذي يجعل أربع سنوات الطالب القادم ممكنة؟")
        + f"""<section class="band-sm"><div class="wrap"><div class="stats" data-reveal>
            <div class="stat"><b data-count="80">80</b><span>{T("Thousand alumni","ألف خريج")}</span></div>
            <div class="stat"><b data-count="240">240</b><span>{T("Awards funded each year","منحة سنويًا")}</span></div>
            <div class="stat"><b data-count="62">62</b><span>{T("Countries","دولة")}</span></div>
            <div class="stat"><b data-count="100">100</b><span>{T("Percent to the fund","٪ للصندوق")}</span></div>
          </div></div></section>"""
        + f"""<section class="band"><div class="wrap">
            {section_head("Where the money goes","إلى أين يذهب المال","Four funds, no endowment theatre","أربعة صناديق دون استعراض","Every gift is allocated to one of four funds, and each fund publishes what it spent and on whom.","كل تبرع يُخصص لأحد أربعة صناديق، وكل صندوق ينشر ما أنفقه وعلى من.")}
            {giving()}
          </div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("Alumni","الخريجون","Four people who kept the habit","أربعة حافظوا على العادة")}
            {people()}
          </div></section>"""
        + f"""<section class="band"><div class="wrap"><div class="two-col">
            <div class="stack" data-reveal>
              <span class="eyebrow">{T("Ways to give","طرق الدعم")}</span>
              <h2 class="h2" style="font-size:clamp(1.8rem,3vw,2.5rem)">{T("Small, regular, and boringly reliable","صغير ومنتظم وموثوق بلا ضجيج")}</h2>
              <p class="lede" style="font-size:1rem">{T("Monthly giving is worth more than a one-off gift of the same total, because it lets the funds commit to a student for a whole degree.","التبرع الشهري أنفع من تبرع واحد بالمبلغ نفسه، لأنه يتيح للصناديق الالتزام بطالب طوال درجته.")}</p>
            </div>
            <div class="aside-card" data-reveal>
              <div class="kv"><span>{T("Monthly gift","تبرع شهري")}</span><b>{T("from £10","من ١٠ جنيهات")}</b></div>
              <div class="kv"><span>{T("One-off gift","تبرع لمرة واحدة")}</span><b>{T("any amount","أي مبلغ")}</b></div>
              <div class="kv"><span>{T("Legacy pledge","وصية")}</span><b>{T("by arrangement","بالاتفاق")}</b></div>
              <div class="kv"><span>{T("Contact","التواصل")}</span><b>{T("giving@aurelia.edu","giving@aurelia.edu")}</b></div>
            </div>
          </div></div></section>"""
        + cta_band("Alumni events run all year","فعاليات الخريجين على مدار العام",
                   "Reunions, lectures and the annual dinner. If you have moved, update your details and we will find you.",
                   "لقاءات ومحاضرات وعشاء سنوي. إن انتقلت، حدّث بياناتك وسنجدك.",
                   ("news/","See events","شاهد الفعاليات"), ("about/#visit","Visit","زيارة")))
