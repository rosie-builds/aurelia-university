# -*- coding: utf-8 -*-
import html, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C

def esc(s):
    return html.escape(str(s), quote=False)

def T(en, ar, tag="span", cls=""):
    ce = ("t-en " + cls).strip()
    ca = ("t-ar " + cls).strip()
    return (f'<{tag} class="{ce}" lang="en">{esc(en)}</{tag}>'
            f'<{tag} class="{ca}" lang="ar" dir="rtl">{esc(ar)}</{tag}>')

CREST = """<svg viewBox="0 0 40 40" aria-hidden="true" fill="none">
<path d="M20 2.6 34.4 9.4v11.2c0 8.2-5.9 14.3-14.4 16.8C11.5 34.9 5.6 28.8 5.6 20.6V9.4L20 2.6Z" stroke="currentColor" stroke-width="1.3"/>
<path d="M14.6 27.4 20 12.4l5.4 15" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>
<path d="M16.7 22.6h6.6" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>
</svg>"""

ARROW = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h9M8.5 3.6 12.9 8l-4.4 4.4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def head(title_en, title_ar, desc_en, desc_ar, slug):
    return f"""<!doctype html>
<html lang="en" data-lang="en" dir="ltr" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title_en)} — Aurelia University</title>
<meta name="description" content="{esc(desc_en)}">
<meta property="og:title" content="{esc(title_en)} — Aurelia University">
<meta property="og:description" content="{esc(desc_en)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#F7F2E8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..600&family=Inter:wght@300;400;500;600;700&family=El+Messiri:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<script>
(function(){{try{{var t=localStorage.getItem('aurelia-theme');var l=localStorage.getItem('aurelia-lang');
if(!t)t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
document.documentElement.setAttribute('data-theme',t);
if(l){{document.documentElement.setAttribute('data-lang',l);document.documentElement.setAttribute('lang',l);document.documentElement.setAttribute('dir',l==='ar'?'rtl':'ltr');}}}}catch(e){{}}}})();
</script>
</head>
<body class="page-fade" data-page="{slug}">
<a class="skip" href="#main">{T("Skip to content","تخطَّ إلى المحتوى")}</a>
<div class="progress" aria-hidden="true"></div>
"""

def header(slug):
    links = ""
    for n in C.NAV:
        cur = ' aria-current="page"' if n["href"].strip("/") == slug else ""
        links += f'<a href="/{n["href"]}"{cur}>{T(n["en"], n["ar"])}</a>'
    more = "".join(f'<a href="/{m["href"]}">{T(m["en"], m["ar"])}</a>' for m in C.NAV_MORE)
    return f"""<header class="header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Aurelia University home">
      <span style="color:var(--accent)">{CREST}</span>
      <span class="wordmark">{T("Aurelia","أوريليا")}<small>{T("University · est. 1869","جامعة · تأسست ١٨٦٩")}</small></span>
    </a>
    <nav class="nav" aria-label="Primary">
      {links}
      <div class="dropdown">
        <button aria-expanded="false" aria-haspopup="true">{T("More","المزيد")}
          <svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <div class="dropdown-panel">{more}</div>
      </div>
    </nav>
    <div class="tools">
      <button class="icon-btn lang-btn" data-lang-toggle aria-label="التبديل إلى العربية">ع</button>
      <button class="icon-btn theme-btn" data-theme-toggle aria-label="Switch to dark mode" data-label-light="Switch to light mode" data-label-dark="Switch to dark mode">
        <svg class="sun" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="3.6" stroke="currentColor" stroke-width="1.3"/><path d="M10 1.6v2M10 16.4v2M1.6 10h2M16.4 10h2M3.9 3.9l1.4 1.4M14.7 14.7l1.4 1.4M16.1 3.9l-1.4 1.4M5.3 14.7l-1.4 1.4" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>
        <svg class="moon" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M16.5 12.4A7 7 0 0 1 7.6 3.5a7 7 0 1 0 8.9 8.9Z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>
      </button>
      <a class="btn btn-sm" href="/admissions/#apply" style="margin-inline-start:6px">{T("Apply","قدّم")}</a>
      <button class="icon-btn menu-btn" data-menu-open aria-label="Open menu">
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 6h14M3 10h14M3 14h14" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
      </button>
    </div>
  </div>
</header>
<div class="drawer" id="drawer">
  <div class="drawer-top">
    <a class="brand" href="/"><span style="color:var(--accent)">{CREST}</span><span class="wordmark">{T("Aurelia","أوريليا")}</span></a>
    <button class="icon-btn" data-menu-close aria-label="Close menu">
      <svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 5l10 10M15 5 5 15" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
    </button>
  </div>
  <nav aria-label="Mobile">
    {"".join(f'<a href="/{n["href"]}">{T(n["en"], n["ar"])}</a>' for n in C.NAV)}
    {"".join(f'<a href="/{m["href"]}">{T(m["en"], m["ar"])}</a>' for m in C.NAV_MORE)}
  </nav>
  <a class="btn" href="/admissions/#apply">{T("Start an application","ابدأ التقديم")}</a>
</div>
"""

def footer():
    study = [("academics/","Faculties","الكليات"),("academics/#programmes","Programme catalogue","دليل البرامج"),
             ("admissions/","Admissions & aid","القبول والمنح"),("calendar/","Academic calendar","التقويم الأكاديمي")]
    life = [("campus/","Campus & housing","الحرم والسكن"),("campus/#clubs","Clubs & societies","الأندية والجمعيات"),
            ("news/","News & events","الأخبار والفعاليات"),("library/","Library & museums","المكتبة والمتاحف")]
    about = [("about/","About Aurelia","عن أوريليا"),("research/","Research & institutes","البحث والمعاهد"),
             ("alumni/","Alumni & giving","الخريجون والدعم"),("about/#visit","Visit & contact","الزيارة والتواصل")]
    def col(title_en, title_ar, items):
        lis = "".join(f'<li><a href="/{h}">{T(e,a)}</a></li>' for h,e,a in items)
        return f'<div><h5>{T(title_en,title_ar)}</h5><ul>{lis}</ul></div>'
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="about">
        <a class="brand" href="/"><span style="color:var(--accent)">{CREST}</span>
          <span class="wordmark">{T("Aurelia","أوريليا")}<small>{T("University","جامعة")}</small></span></a>
        <p>{T("Lux et Labor. A university for people who would rather know than assume.","نورٌ وعمل. جامعة لمن يفضّلون المعرفة على الافتراض.")}</p>
        <p style="margin-block-start:16px">{T(C.CONTACT["addr_en"], C.CONTACT["addr_ar"])}</p>
      </div>
      {col("Study","الدراسة",study)}
      {col("Life","الحياة",life)}
      {col("The university","الجامعة",about)}
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> {T("Aurelia University","جامعة أوريليا")} · {T("All rights reserved","جميع الحقوق محفوظة")}</span>
      <span>{T("Accessibility","إمكانية الوصول")} · {T("Privacy","الخصوصية")} · {T("Freedom of information","حرية المعلومات")}</span>
    </div>
    <p class="footer-note">{T("Aurelia University is a fictional institution built as a design demonstration. Every programme, date, figure, policy and person shown is illustrative and does not describe a real university.","جامعة أوريليا مؤسسة خيالية أُنشئت كنموذج تصميمي. كل برنامج وتاريخ ورقم وسياسة وشخص مذكور هنا توضيحي ولا يصف جامعة حقيقية.")}</p>
  </div>
</footer>
<button class="to-top" aria-label="Back to top">
  <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 13V3M3.6 7.4 8 3l4.4 4.4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
</button>
<script src="/assets/app.js"></script>
</body>
</html>"""

def page(slug, title_en, title_ar, desc_en, desc_ar, body):
    return head(title_en, title_ar, desc_en, desc_ar, slug) + header(slug) + '<main id="main">' + body + "</main>" + footer()

def write(slug, html_text):
    d = OUT if slug == "home" else os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_text)

def cta_band(title_en, title_ar, text_en, text_ar, primary=("admissions/#apply","Start an application","ابدأ التقديم"), secondary=("about/#visit","Book a visit","احجز زيارة")):
    return f"""<section class="band-sm"><div class="wrap"><div class="cta" data-reveal>
  <div><h2 class="h2">{T(title_en,title_ar)}</h2><p>{T(text_en,text_ar)}</p></div>
  <div class="cta-actions">
    <a class="btn btn-gold" href="/{primary[0]}">{T(primary[1],primary[2])} {ARROW}</a>
    <a class="btn btn-ghost" href="/{secondary[0]}">{T(secondary[1],secondary[2])}</a>
  </div>
</div></div></section>"""

def page_hero(slug, crumb_en, crumb_ar, title_en, title_ar, lede_en, lede_ar):
    return f"""<section class="page-hero">
  <div class="wrap">
    <div class="crumbs"><a href="/">{T("Home","الرئيسية")}</a><span>/</span><span>{T(crumb_en,crumb_ar)}</span></div>
    <h1 class="display">{T(title_en,title_ar)}</h1>
    <p class="lede">{T(lede_en,lede_ar)}</p>
  </div>
</section>"""

def section_head(eyebrow_en, eyebrow_ar, title_en, title_ar, lede_en="", lede_ar="", link=None):
    l = ""
    if link:
        l = f'<a class="link" href="/{link[0]}">{T(link[1],link[2])} {ARROW}</a>'
    lede = f'<p class="lede">{T(lede_en,lede_ar)}</p>' if lede_en else ""
    return f"""<div class="section-head" data-reveal>
  <div class="stack"><span class="eyebrow">{T(eyebrow_en,eyebrow_ar)}</span>
    <h2 class="h2">{T(title_en,title_ar)}</h2>{lede}</div>{l}
</div>"""

