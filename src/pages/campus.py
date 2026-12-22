# -*- coding: utf-8 -*-
import content as C
from helpers import T, ARROW, cta_band, page_hero, section_head

SLUG = "campus"
TITLE_EN = "Campus & student life"
TITLE_AR = "الحرم الجامعي والحياة الطلابية"
DESC_EN = "Three campuses, guaranteed first-year housing, twelve societies and four museums at Aurelia University."
DESC_AR = "ثلاثة فروع وسكن مضمون للسنة الأولى واثنتا عشرة جمعية وأربعة متاحف في جامعة أوريليا."

def campuses():
    items = [
        ("Aldermere","ألدرمير","The founding campus on the river Alde: faculties of arts, science, engineering, law and medicine, plus the museums and the memorial library.","الحرم المؤسس على نهر ألدي: كليات الآداب والعلوم والهندسة والقانون والطب، مع المتاحف والمكتبة التذكارية.","hero.jpg"),
        ("Cairo","القاهرة","Three graduate schools and the Institute of Global Health, in a building shared with a teaching hospital.","ثلاث كليات للدراسات العليا ومعهد الصحة العالمية في مبنى مشترك مع مستشفى تعليمي.","courtyard.jpg"),
        ("Kyoto","كيوتو","Design, materials and heritage conservation, with studios in a converted textile works.","التصميم والمواد وصون التراث، باستوديوهات في مصنع نسيج مُعاد توظيفه.","museum.jpg"),
    ]
    cards = ""
    for i,(en,ar,d_en,d_ar,img) in enumerate(items):
        cards += f"""<article class="card" data-reveal style="--i:{i}">
          <div class="card-media"><img src="/assets/img/{img}" alt="" loading="lazy"></div>
          <div class="card-body"><h3 class="h3">{T(en,ar)}</h3><p>{T(d_en,d_ar)}</p></div>
        </article>"""
    return f'<div class="grid g3">{cards}</div>'

def housing():
    items = [
        ("Halls of residence","سكن الجامعة","Single rooms in six halls, each with a shared kitchen and a resident tutor. First-year undergraduates are guaranteed a room.","غرف فردية في ستة مبانٍ، لكل منها مطبخ مشترك ومشرف مقيم. السكن مضمون لطلاب السنة الأولى.","£142 / week","١٤٢ جنيهًا / أسبوع"),
        ("Shared houses","بيوت مشتركة","University-managed houses for second and third years, five to seven people, bills included.","بيوت تديرها الجامعة لطلاب السنة الثانية والثالثة، لخمسة إلى سبعة أشخاص، شاملة الفواتير.","£118 / week","١١٨ جنيهًا / أسبوع"),
        ("Graduate flats","شقق الدراسات العليا","Studio and one-bed flats on the Cairo and Kyoto campuses, offered for the first year of study.","شقق استوديو وغرفة نوم في حرمي القاهرة وكيوتو، تُعرض للسنة الأولى.","£176 / week","١٧٦ جنيهًا / أسبوع"),
    ]
    cards = "".join(f"""<div class="card-flat" data-reveal style="--i:{i}">
        <h4 style="margin:0 0 8px">{T(a,b)}</h4>
        <p class="small" style="margin:0 0 14px">{T(c,d)}</p>
        <span class="pill-note"><span class="dot-gold"></span>{T(e,f)}</span></div>""" for i,(a,b,c,d,e,f) in enumerate(items))
    return f'<div class="grid g3">{cards}</div>'

def clubs():
    cards = "".join(f"""<div class="prog" data-reveal style="--i:{i%4}"><h4>{T(c['en'],c['ar'])}</h4><p style="margin:0;font-size:.86rem;color:var(--muted)">{T(c['note_en'],c['note_ar'])}</p></div>""" for i,c in enumerate(C.CLUBS))
    return f'<div class="prog-grid" style="grid-template-columns:repeat(4,1fr)">{cards}</div>'

def support():
    items = [
        ("Wellbeing","الرفاه","Counselling, a 24-hour line and a same-week appointment guarantee during term.","إرشاد نفسي وخط على مدار الساعة وضمان موعد خلال الأسبوع في الفصل."),
        ("Disability support","دعم الإعاقة","A named adviser, exam adjustments and accessible housing, arranged before you arrive.","مرشد مخصص وتعديلات اختبارات وسكن ميسّر، تُرتّب قبل وصولك."),
        ("Careers","المسار المهني","Placements, alumni introductions and a fund that pays for unpaid internships.","تدريب ميداني وتعريف بالخريجين وصندوق يدفع مقابل التدريب غير المدفوع."),
    ]
    return f'<div class="grid g3">{"".join(f"""<div class="card-flat" data-reveal style="--i:{i}"><h4 style="margin:0 0 8px">{T(a,b)}</h4><p class="small" style="margin:0">{T(c,d)}</p></div>""" for i,(a,b,c,d) in enumerate(items))}</div>'

def render():
    return (page_hero(SLUG,"Campus life","الحياة الجامعية","Campus & student life","الحرم الجامعي والحياة الطلابية",
        "Three campuses, twelve societies, a boathouse and four museums. Most of what you learn here happens outside a lecture room.",
        "ثلاثة فروع واثنتا عشرة جمعية ومرسى تجديف وأربعة متاحف. معظم ما تتعلمه هنا يحدث خارج قاعة المحاضرات.")
        + f'<section class="band-sm"><div class="wrap">{campuses()}</div></section>'
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("Housing","السكن","A room, guaranteed in year one","غرفة مضمونة في السنة الأولى","Rent is charged weekly and includes bills, wifi and a bus pass.","الإيجار أسبوعي ويشمل الفواتير والإنترنت وتذكرة الحافلات.")}
            {housing()}
          </div></section>"""
        + f"""<section class="band" id="clubs"><div class="wrap">
            {section_head("Societies","الجمعيات","Twelve ways to spend a Tuesday","اثنتا عشرة طريقة لقضاء الثلاثاء","Societies are funded by the students' union, not by sponsors, and every one of them is open to any student.","تُموّل الجمعيات من اتحاد الطلاب لا من الرعاة، وكلها مفتوحة لأي طالب.")}
            {clubs()}
          </div></section>"""
        + f"""<section class="band" style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap">
            {section_head("Support","الدعم","Help that exists before you need it","دعمٌ موجود قبل أن تحتاجه")}
            {support()}
          </div></section>"""
        + f"""<section class="band"><div class="wrap">
            {section_head("Gallery","الصور","The campus in ordinary light","الحرم في ضوء عادي")}
            <div class="gallery" data-reveal>
              <figure class="w3"><img src="/assets/img/courtyard.jpg" alt="Students on the lawn" loading="lazy"><figcaption>{T("The quadrangle","الساحة")}</figcaption></figure>
              <figure class="w3"><img src="/assets/img/lecture.jpg" alt="A lecture theatre" loading="lazy"><figcaption>{T("Lecture theatre 3","قاعة المحاضرات ٣")}</figcaption></figure>
              <figure class="w2"><img src="/assets/img/athletics.jpg" alt="Rowing at dawn" loading="lazy"><figcaption>{T("The boathouse","المرسى")}</figcaption></figure>
              <figure class="w2"><img src="/assets/img/library.jpg" alt="Library reading room" loading="lazy"><figcaption>{T("Reading room","قاعة القراءة")}</figcaption></figure>
              <figure class="w2"><img src="/assets/img/graduation.jpg" alt="Commencement" loading="lazy"><figcaption>{T("Commencement","التخرج")}</figcaption></figure>
            </div>
          </div></section>"""
        + cta_band("Come and see it","تعال وشاهد بنفسك",
                   "Open days run once a month through the autumn and spring, with current students showing you the parts the brochure leaves out.",
                   "أيام مفتوحة شهريًا في الخريف والربيع، مع طلاب حاليين يعرضون ما لا يذكره الدليل."))
