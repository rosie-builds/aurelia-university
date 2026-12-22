# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, section_head

SLUG = "home"
TITLE_EN = "A university in Aldermere, Cairo and Kyoto"
TITLE_AR = "جامعة في ألدرمير والقاهرة وكيوتو"
DESC_EN = "Aurelia University: nine faculties, fifty-eight programmes, and one standard of evidence. Admissions open for 2027 entry."
DESC_AR = "جامعة أوريليا: تسع كليات وثمانية وخمسون برنامجًا ومعيار واحد للدليل."

IMG = "/assets/img"

def hero():
    return f"""<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div class="hero-copy">
        <span class="eyebrow">{T("Aldermere · Cairo · Kyoto","ألدرمير · القاهرة · كيوتو")}</span>
        <h1 class="display">
          <span class="line-mask"><span style="--i:0">{T("Knowledge,","معرفةٌ")}</span></span>
          <span class="line-mask"><span style="--i:1">{T("held to account.","تُحاسَب بالدليل.")}</span></span>
        </h1>
        <p class="lede">{T("A university for people who would rather know than assume. Nine faculties, fifty-eight programmes, and one stubborn standard of evidence.","جامعة لمن يفضّلون المعرفة على الافتراض: تسع كليات وثمانية وخمسون برنامجًا ومعيار واحد صارم للدليل.")}</p>
        <div class="hero-actions">
          <a class="btn" href="/admissions/#apply">{T("Start an application","ابدأ التقديم")} {ARROW}</a>
          <a class="btn btn-ghost" href="/academics/#programmes">{T("Browse 58 programmes","تصفّح ٥٨ برنامجًا")}</a>
        </div>
        <div class="hero-meta">
          <div><span class="k">1869</span><span class="v">{T("Founded","التأسيس")}</span></div>
          <div><span class="k">09</span><span class="v">{T("Faculties","كليات")}</span></div>
          <div><span class="k">58</span><span class="v">{T("Programmes","برنامجًا")}</span></div>
          <div><span class="k">03</span><span class="v">{T("Campuses","فروع")}</span></div>
        </div>
      </div>
      <div class="hero-media">
        <div class="hero-arc" aria-hidden="true"></div>
        <img src="{IMG}/hero.jpg" alt="The Aldermere quadrangle at golden hour" data-parallax="0.05" fetchpriority="high">
        <div class="hero-badge">
          <span class="dot" aria-hidden="true"></span>
          <div>
            <b>{T("2027 entry is open","باب القبول ٢٠٢٧ مفتوح")}</b>
            <span>{T("Undergraduate deadline 15 January · no application fee","آخر موعد للبكالوريوس ١٥ يناير · دون رسوم تقديم")}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>"""

def marquee():
    items_en = ["Philosophy","Climate science","Medicine","Architecture","Law","Data & society","Music","Engineering","Public health","History","Economics","Design"]
    items_ar = ["الفلسفة","علوم المناخ","الطب","العمارة","القانون","البيانات والمجتمع","الموسيقى","الهندسة","الصحة العامة","التاريخ","الاقتصاد","التصميم"]
    row = "".join(f'<span>{T(a,b)}</span>' for a,b in zip(items_en,items_ar))
    return f"""<div class="marquee" aria-hidden="true"><div class="marquee-track">{row}{row}</div></div>"""

def stats():
    data = [("9",'data-count="9"',"Faculties","الكليات"),
            ("58",'data-count="58"',"Programmes","برنامجًا"),
            ("4",'data-count="4"',"Libraries & museums","مكتبات ومتاحف"),
            ("3",'data-count="3"',"Campuses","فروع")]
    cells = ""
    for num, attr, lab_en, lab_ar in data:
        cells += f"""<div class="stat" data-reveal><b {attr}>{num}</b><span>{T(lab_en,lab_ar)}</span></div>"""
    return f'<div class="wrap"><div class="stats" style="margin-block:clamp(40px,5vw,64px)">{cells}</div></div>'

def gateways():
    items = [
        ("Undergraduate","البكالوريوس","Four-year degrees built on a broad first year, then depth.","درجات أربع سنوات تبدأ بسنة عريضة ثم تتعمق.", "38 programmes","٣٨ برنامجًا", "graduation.jpg"),
        ("Graduate","الدراسات العليا","Taught masters and professional degrees, most with part-time routes.","ماجستير بالدراسة وتخصصات مهنية، وأغلبها بنظام الدوام الجزئي.", "12 programmes","١٢ برنامجًا", "lecture.jpg"),
        ("Doctoral","الدكتوراه","Funded research degrees with a supervisor chosen before you apply.","درجات بحثية ممولة بإشراف يُختار قبل التقديم.", "8 programmes","٨ برامج", "lab.jpg"),
        ("Online & part-time","عن بُعد وبدوام جزئي","Selected graduate degrees taught hybrid, with the same assessment standard.","برامج مختارة بنظام مختلط وبمعيار تقييم واحد.", "5 routes","٥ مسارات", "library.jpg"),
    ]
    cards = ""
    for i,(en,ar,d_en,d_ar,n_en,n_ar,img) in enumerate(items):
        cards += f"""<a class="card" href="/academics/#programmes" data-reveal style="--i:{i}">
          <div class="card-media"><img src="{IMG}/{img}" alt="" loading="lazy"><span class="card-arrow">{ARROW}</span></div>
          <div class="card-body"><span class="tag">{T(n_en,n_ar)}</span><h3 class="h3">{T(en,ar)}</h3><p>{T(d_en,d_ar)}</p></div>
        </a>"""
    return f"""<section class="band"><div class="wrap">
      {section_head("Study here","ادرس هنا","Four ways in","أربعة مداخل","Whichever route you take, the first term is deliberately broad and the last year is deliberately yours.","أي طريق تختار، سيكون الفصل الأول عريضًا عن قصد والسنة الأخيرة لك عن قصد.")}
      <div class="grid g4">{cards}</div>
    </div></section>"""

def faculties():
    cards = ""
    for i,f in enumerate(C.FACULTIES):
        cards += f"""<a class="faculty-card" href="/academics/#{f['slug']}" data-reveal style="--i:{i%3}">
          <span class="n">{i+1:02d}</span>
          <h3 class="h3">{T(f['en'],f['ar'])}</h3>
          <p class="small" style="margin:0">{T(f['blurb_en'],f['blurb_ar'])}</p>
          <p class="depts">{T(' · '.join(f['depts_en']), ' · '.join(f['depts_ar']))}</p>
        </a>"""
    return f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
      {section_head("Nine faculties","تسع كليات","One university, nine arguments","جامعة واحدة وتسعة جدالات","Each faculty runs its own admissions, its own seminar culture and its own idea of what counts as proof.","كل كلية تدير قبولها وثقافتها المعرفية وفكرتها عن الدليل.")}
      <div class="grid g3">{cards}</div>
    </div></section>"""

def programmes_preview():
    picks = [p for p in C.PROGRAMMES if p['level']=='ug'][:4] + [p for p in C.PROGRAMMES if p['level']=='pg'][:2]
    rows = ""
    for p in picks:
        fac = next(f for f in C.FACULTIES if f['slug']==p['fac'])
        rows += f"""<a class="row" href="/academics/#programmes">
          <span class="date">{T(C.LEVELS[p['level']]['en'], C.LEVELS[p['level']]['ar'])}</span>
          <span><h4>{T(p['en'],p['ar'])}</h4><span class="small">{T(fac['en'],fac['ar'])} · {T(p['d_en'],p['d_ar'])}</span></span>
          <span class="row-arrow">{ARROW}</span>
        </a>"""
    return f"""<section class="band"><div class="wrap"><div class="split">
      <div class="stack" data-reveal>
        <span class="eyebrow">{T("The catalogue","الدليل")}</span>
        <h2 class="h2">{T("Fifty-eight programmes, one catalogue","ثمانية وخمسون برنامجًا في دليل واحد")}</h2>
        <p class="lede">{T("Filter by faculty, level or mode. Every entry lists entry requirements, deadlines and the modules you will actually take — not a brochure version of them.","صفّ حسب الكلية أو المرحلة أو النمط. كل برنامج يعرض شروط القبول والمواعيد والمقررات التي ستدرسها فعليًا، لا نسخة إعلانية منها.")}</p>
        <div style="margin-block-start:10px"><a class="btn" href="/academics/#programmes">{T("Open the catalogue","افتح الدليل")} {ARROW}</a></div>
      </div>
      <div class="rows" data-reveal>{rows}</div>
    </div></div></section>"""

def research():
    inst = ""
    for i, ins in enumerate(C.INSTITUTES[:3]):
        inst += f"""<div class="card-flat" data-reveal style="--i:{i}">
          <span class="tag">{T(ins['tag_en'],ins['tag_ar'])}</span>
          <h4 style="margin-block:12px 8px;font-size:1.02rem">{T(ins['en'],ins['ar'])}</h4>
          <p class="small" style="margin:0">{T(ins['blurb_en'],ins['blurb_ar'])}</p>
        </div>"""
    return f"""<section class="band" id="research" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="split">
      <div style="position:relative;border-radius:calc(var(--r-lg) + 6px);overflow:hidden;aspect-ratio:4/3;box-shadow:var(--shadow)" data-reveal>
        <img src="{IMG}/lab.jpg" alt="Researchers at work in a university laboratory" loading="lazy" style="width:100%;height:100%;object-fit:cover">
      </div>
      <div class="stack" data-reveal>
        <span class="eyebrow">{T("Research","البحث العلمي")}</span>
        <h2 class="h2">{T("Work that has to survive contact with the world","بحثٌ يصمد أمام الواقع")}</h2>
        <p class="lede">{T("Six institutes, one open-access rule: if it is published, it is readable by anyone, with the data and the methods attached.","ستة معاهد وقاعدة واحدة للوصول المفتوح: كل ما يُنشر متاح للقراءة للجميع، مع البيانات والمنهجية.")}</p>
        <div class="stack" style="gap:12px;margin-block-start:8px">{inst}</div>
        <a class="link" href="/research/">{T("Research & institutes","البحث والمعاهد")} {ARROW}</a>
      </div>
    </div></div></section>"""

def campus():
    return f"""<section class="band" id="campus"><div class="wrap">
      {section_head("Campus life","الحياة الجامعية","A campus that is a place, not a brand","حرمٌ مكانٌ حقيقي لا علامة تجارية","Twelve societies, a boathouse, four museums and a library that stays open when you need it to.","اثنتا عشرة جمعية ومرسى تجديف وأربعة متاحف ومكتبة تبقى مفتوحة حين تحتاجها.", ("campus/","Explore campus","استكشف الحرم"))}
      <div class="gallery" data-reveal>
        <figure class="w3"><img src="{IMG}/courtyard.jpg" alt="Students on the lawn in the main courtyard" loading="lazy"><figcaption>{T("The quadrangle, October","الساحة، أكتوبر")}</figcaption></figure>
        <figure class="w3"><img src="{IMG}/museum.jpg" alt="A gallery in the university museum" loading="lazy"><figcaption>{T("Museum of Art, free entry","متحف الفن، دخول مجاني")}</figcaption></figure>
        <figure class="w2"><img src="{IMG}/athletics.jpg" alt="The rowing crew at dawn" loading="lazy"><figcaption>{T("Rowing on the Alde","التجديف على نهر ألدي")}</figcaption></figure>
        <figure class="w2"><img src="{IMG}/library.jpg" alt="The reading room of the memorial library" loading="lazy"><figcaption>{T("Memorial Library","المكتبة التذكارية")}</figcaption></figure>
        <figure class="w2"><img src="{IMG}/graduation.jpg" alt="Graduates at commencement" loading="lazy"><figcaption>{T("Commencement, July","التخرج، يوليو")}</figcaption></figure>
      </div>
    </div></section>"""

def quote():
    q = C.TESTIMONIALS[0]
    return f"""<section class="band-sm"><div class="wrap-narrow">
      <div class="quote" data-reveal>
        <p>{T(q['en'],q['ar'])}</p>
        <footer>{T(q['who_en'],q['who_ar'])}</footer>
      </div>
    </div></section>"""

def news():
    cards = ""
    for i,n in enumerate(C.NEWS[:3]):
        cards += f"""<a class="card" href="/news/" data-reveal style="--i:{i}">
          <div class="card-body">
            <span class="tag tag-plain">{T(n['cat_en'],n['cat_ar'])}</span>
            <h3 class="h3" style="font-size:1.22rem">{T(n['en'],n['ar'])}</h3>
            <p>{T(n['excerpt_en'],n['excerpt_ar'])}</p>
            <span class="small" style="margin-block-start:auto;padding-block-start:12px">{n['date']}</span>
          </div>
        </a>"""
    ev = ""
    for e in C.EVENTS[:4]:
        ev += f"""<div class="row" style="grid-template-columns:96px 1fr auto">
          <span class="date">{e['date']}</span>
          <span><h4>{T(e['en'],e['ar'])}</h4><span class="small">{T(e['place_en'],e['place_ar'])} · {e['time']}</span></span>
          <span class="row-arrow">{ARROW}</span>
        </div>"""
    return f"""<section class="band" id="news" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
      {section_head("News & events","الأخبار والفعاليات","What is happening this term","ما يحدث هذا الفصل","", "", ("news/","All news & events","كل الأخبار والفعاليات"))}
      <div class="grid g3">{cards}</div>
      <div style="margin-block-start:clamp(30px,4vw,48px)" data-reveal>
        <h3 class="h4" style="margin-block-end:8px">{T("Upcoming","قريبًا")}</h3>
        <div class="rows">{ev}</div>
      </div>
    </div></section>"""

def render():
    return (hero() + marquee() + stats() + gateways() + faculties() + programmes_preview()
            + research() + campus() + quote() + news()
            + cta_band("Applications for 2027 entry are open","باب القبول لعام ٢٠٢٧ مفتوح",
                       "One form, no fee, about twenty-five minutes. Decisions are published on a date we commit to in advance.",
                       "نموذج واحد دون رسوم، نحو خمس وعشرين دقيقة. وتُعلن القرارات في موعد نلتزم به مسبقًا."))
