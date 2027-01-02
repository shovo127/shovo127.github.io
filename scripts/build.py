"""
Restored Single-Page Portfolio Generator with Necessary Standalone Pages Only
- Full 10-section homepage in EN (/), DE (/de/), and BN (/bn/)
- Locked original single-row header (anchor links + FAQ + Q&A) and locked original single-row footer
- Necessary standalone pages ONLY: /faq/, /qa/, /privacy/, /usage-policy/, /accessibility/, and 4 project case studies (/projects/<slug>/)
- Zero pinned horizontal scroll traps · Zero TELC score · Verified FB/IG/LinkedIn/GitHub/LDMT
- Admin (/admin/) and Worker/D1/R2 untouched.
"""
import hashlib
import html
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legal_content import PRIVACY_HTML, USAGE_HTML, ACCESSIBILITY_HTML

ROOT = r"D:\Portfolio of Mohammed Thuhidul Islam Shovo\site"
DATA_PATH = os.path.join(ROOT, "assets", "data", "content.json")

def asset_version(rel_path):
    fp = os.path.join(ROOT, *rel_path.strip("/").split("/"))
    with open(fp, "rb") as af:
        return hashlib.sha256(af.read()).hexdigest()[:10]

CSS_VER = asset_version("assets/css/styles.css")
JS_VER = asset_version("assets/js/site.js")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    DATA = json.load(f)

META = DATA["meta"]
SITE_URL = META["siteUrl"].rstrip("/")
API_BASE = META["apiBaseUrl"].rstrip("/")

def esc(s):
    return html.escape(str(s or ""), quote=True)

def pick(obj, lang):
    if isinstance(obj, str):
        return obj
    if isinstance(obj, dict):
        return obj.get(lang) or obj.get("en") or ""
    return ""

def prefix(lang):
    return "" if lang == "en" else f"/{lang}"

def route_url(lang, rel):
    rel = rel.strip("/")
    p = prefix(lang)
    return f"{p}/{rel}/" if rel else (f"{p}/" if p else "/")

def anchor_url(lang, hash_id, is_home):
    if is_home:
        return f"#{hash_id}"
    return f"{route_url(lang, '')}#{hash_id}"

SVG_LOGO = '''<svg class="brand-mark brand-monogram" viewBox="0 0 32 32" fill="none" aria-hidden="true">
  <rect class="mono-frame" x="1.5" y="1.5" width="29" height="29" rx="3" stroke="currentColor" stroke-width="1.4"/>
  <path class="mono-s" d="M21.5 11.2c-.8-1.4-2.5-2.2-5-2.2-3.1 0-5.2 1.4-5.2 3.5 0 4.5 10.7 2.2 10.7 7.1 0 2.2-2.2 3.6-5.5 3.6-2.7 0-4.6-.8-5.7-2.4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
  <circle class="mono-dot" cx="23.5" cy="8.5" r="1.4" fill="#c2a478"/>
</svg>'''

SVG_SUN = '<svg class="icon-sun" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32l1.41-1.41"/></svg>'
SVG_MOON = '<svg class="icon-moon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3a7 7 0 0 0 9.79 9.79z"/></svg>'
SVG_MENU = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 7h16M4 17h16"/></svg>'
SVG_CLOSE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M18 6L6 18M6 6l12 12"/></svg>'
SVG_GITHUB = '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.52 2.34 1.08 2.91.83.09-.65.35-1.08.63-1.33-2.22-.25-4.56-1.11-4.56-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg>'
SVG_LINKEDIN = '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>'
SVG_FACEBOOK = '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 13.5h2.5l1-4H14v-2c0-1.03 0-2 2-2h1.5V2.14c-.326-.043-1.557-.14-2.857-.14C11.928 2 10 3.657 10 6.7v2.8H7v4h3V22h4v-8.5z"/></svg>'
SVG_INSTAGRAM = '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
SVG_GLOBE = '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'
SVG_GMAIL = '<svg width="19" height="19" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M3 7.5V18a1.5 1.5 0 0 0 1.5 1.5H6.5V11l5.5 4.2L17.5 11v8.5h2A1.5 1.5 0 0 0 21 18V7.5l-9 6.75L3 7.5z" opacity="0"/><path fill="#EA4335" d="M5 19.5h1.5V11.2L12 15.3l5.5-4.1v8.3H19c.83 0 1.5-.67 1.5-1.5V7.5c0-1.2-1.35-1.88-2.3-1.16L12 11 5.8 6.34C4.85 5.62 3.5 6.3 3.5 7.5V18c0 .83.67 1.5 1.5 1.5z" opacity="0"/><path fill="#4285F4" d="M3.5 18V8.1l4 3V19.5H5c-.83 0-1.5-.67-1.5-1.5z"/><path fill="#34A853" d="M16.5 19.5V11.1l4-3V18c0 .83-.67 1.5-1.5 1.5h-2.5z"/><path fill="#FBBC04" d="M16.5 6.4v4.7l4-3V7.5c0-1.2-1.35-1.88-2.3-1.16l-1.7.06z"/><path fill="#EA4335" d="M7.5 11.1V6.4L12 9.8l4.5-3.4v4.7L12 14.5l-4.5-3.4z"/><path fill="#C5221F" d="M3.5 7.5v.6l4 3V6.4L5.8 5.14C4.85 4.42 3.5 5.1 3.5 6.3v1.2z"/></svg>'
PUBLIC_EMAIL = "tshovo127@gmail.com"

ANTI_FLASH = '''<script>(function(){try{var s=localStorage.getItem('shovo-theme');var t=(s==='light'||s==='dark')?s:(window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>'''

FONTS_HTML = '''<link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&family=Noto+Sans+Bengali:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap" rel="stylesheet">'''

NAV_LABELS = {
    "en": {"home": "Home", "faq": "FAQ", "qa": "Q&A", "faqLead": "Concise answers to common questions about my background, projects, credentials, and policies.", "accessibility": "Accessibility", "all": "All", "searchFaq": "Search questions…", "noFaq": "No matching questions found.", "askTitle": "Ask a Question", "askNote": "Questions are reviewed manually before any response is considered and are never published automatically.", "privacyLink": "Privacy Policy", "next": "Next Project", "prev": "Previous Project", "backProjects": "All Projects"},
    "de": {"home": "Start", "faq": "FAQ", "qa": "Q&A", "faqLead": "Kompakte Antworten auf häufige Fragen zu Hintergrund, Projekten, Nachweisen und Datenschutz.", "accessibility": "Barrierefreiheit", "all": "Alle", "searchFaq": "Fragen durchsuchen…", "noFaq": "Keine passenden Fragen gefunden.", "askTitle": "Frage stellen", "askNote": "Fragen werden manuell geprüft und niemals automatisch veröffentlicht.", "privacyLink": "Datenschutz", "next": "Nächstes Projekt", "prev": "Vorheriges Projekt", "backProjects": "Alle Projekte"},
    "bn": {"home": "হোম", "faq": "FAQ", "qa": "Q&A", "faqLead": "পরিচিতি, প্রকল্প, সনদ এবং নীতিমালা সম্পর্কিত সাধারণ প্রশ্নের সংক্ষিপ্ত উত্তর।", "accessibility": "অ্যাক্সেসিবিলিটি", "all": "সবগুলো", "searchFaq": "প্রশ্ন খুঁজুন…", "noFaq": "কোনো মিল পাওয়া যায়নি।", "askTitle": "একটি প্রশ্ন করুন", "askNote": "প্রশ্নগুলো ম্যানুয়ালি পর্যালোচনা করা হয় এবং কখনোই স্বয়ংক্রিয়ভাবে প্রকাশ করা হয় না।", "privacyLink": "গোপনীয়তা নীতি", "next": "পরবর্তী প্রকল্প", "prev": "পূর্ববর্তী প্রকল্প", "backProjects": "সব প্রকল্প"}
}

def social_icons_html():
    return (
        f'<a class="social-icon-link" href="mailto:{PUBLIC_EMAIL}" aria-label="Email">{SVG_GMAIL}</a>'
        f'<a class="social-icon-link" href="{esc(META["github"])}" target="_blank" rel="noopener noreferrer" aria-label="GitHub">{SVG_GITHUB}</a>'
        f'<a class="social-icon-link" href="{esc(META["linkedin"])}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">{SVG_LINKEDIN}</a>'
        f'<a class="social-icon-link" href="{esc(META["facebook"])}" target="_blank" rel="noopener noreferrer" aria-label="Facebook">{SVG_FACEBOOK}</a>'
        f'<a class="social-icon-link" href="{esc(META["instagram"])}" target="_blank" rel="noopener noreferrer" aria-label="Instagram">{SVG_INSTAGRAM}</a>'
        f'<a class="social-icon-link" href="{esc(META["ldmt"])}" target="_blank" rel="noopener noreferrer" aria-label="Lerne Deutsch Mit Technologie">{SVG_GLOBE}</a>'
    )

def render_project_card(p, lang, featured_cls=""):
    ui = DATA["ui"][lang]
    href = route_url(lang, f"projects/{p['slug']}")
    tags_html = "".join(f'<span class="tag">{esc(t)}</span>' for t in p.get("tags", []))
    live_dot = '<span class="live-pulse" aria-hidden="true"></span>' if p.get("isLive") else ""
    logo_url = p.get("logo")
    logo_kind = p.get("logoKind")
    if logo_url and logo_kind == "official":
        logo_html = f'<img class="project-logo-img" src="{esc(logo_url)}" alt="{esc(p["title"])} official logo" width="44" height="44" />'
    else:
        initials = "".join(w[0] for w in p["title"].split()[:2]).upper()
        logo_html = f'<span class="project-wordmark" title="Portfolio presentation mark">{esc(initials)}</span>'
    if p.get("visualType") == "editorial" and p.get("image"):
        badge_txt = {"en": "Editorial illustration", "de": "Redaktionelle Grafik", "bn": "এডিটোরিয়াল চিত্র"}[lang]
        media_html = f'''<div class="project-media editorial-frame">
          <img src="{esc(p["image"])}" alt="{esc(p["title"])} — editorial illustration" width="1280" height="720" loading="lazy" />
          <span class="media-badge">{live_dot}{esc(badge_txt)}</span>
        </div>'''
    elif p.get("visualType") == "screenshot" and p.get("image"):
        badge_txt = ui["projects"]["labels"]["visualNoteReal"]
        media_html = f'''<div class="project-media screenshot-frame">
          <img src="{esc(p["image"])}" alt="{esc(p["title"])} — live website capture" width="1280" height="800" />
          <span class="media-badge">{live_dot}{esc(badge_txt)}</span>
        </div>'''
    else:
        sp = p.get("spec") or {}
        metrics_html = "".join(f'<span class="spec-metric">{esc(m)}</span>' for m in sp.get("metrics", []))
        banner_html = f'<img class="spec-banner-img" src="{esc(logo_url)}" alt="{esc(p["title"])} official banner" />' if logo_kind == "banner" and logo_url else ""
        media_html = f'''<div class="project-media spec-plate">
          <div class="spec-grid-bg" aria-hidden="true"></div>
          <div class="spec-top"><span class="spec-index">{esc(sp.get("index", ""))}</span><span class="spec-lang">{esc(sp.get("language", ""))}</span></div>
          {banner_html}
          <div class="spec-repo"><span class="pulse-dot-inline" aria-hidden="true"></span><span>{esc(sp.get("repo", p["title"]))}</span></div>
          <div class="spec-metrics">{metrics_html}</div>
          <span class="spec-footnote">{esc(ui["projects"]["labels"]["visualNoteSpec"])}</span>
        </div>'''
    is_feat = bool(p.get("featured"))
    card_cls = f"project-card project-card-featured{featured_cls}" if is_feat else f"project-card{featured_cls}"
    if is_feat:
        wf_items = "".join(f'<span class="wf-step">{esc(step)}</span>' for step in pick(p.get("workflow", {}), lang))
        eco_text = pick(p.get("ecosystem", {}), lang)
        cat_text = pick(p.get("category", {}), lang) or pick(p["status"], lang)
        live_btn_label = {"en": "Visit Live Website", "de": "Live-Website öffnen", "bn": "লাইভ ওয়েবসাইট দেখুন"}[lang]
        case_btn_label = {"en": "Explore Case Study", "de": "Fallstudie ansehen", "bn": "কেস স্টাডি দেখুন"}[lang]
        return f'''<article class="{card_cls} reveal" data-project-id="{esc(p["id"])}">
      <div class="featured-media screenshot-frame">
        <a href="{href}" data-project-id="{esc(p["id"])}" style="display:block;">
          <img src="{esc(p["image"])}" alt="{esc(p["title"])} — live website capture" width="1280" height="800" loading="eager" />
        </a>
        <span class="media-badge">{live_dot}{esc(ui["projects"]["labels"]["visualNoteReal"])}</span>
      </div>
      <div class="project-body featured-body">
        <div class="project-meta"><span class="project-status">{live_dot}{esc(cat_text)}</span><span>{esc(pick(p["status"], lang))}</span></div>
        <h3 class="project-title featured-title">{esc(p["title"])}</h3>
        <p class="project-summary">{esc(pick(p["summary"], lang))}</p>
        <div class="featured-workflow" aria-label="Workflow">{wf_items}</div>
        <div class="project-tags">{tags_html}</div>
        {f'<p class="featured-ecosystem">{esc(eco_text)}</p>' if eco_text else ''}
        <div class="hero-actions" style="margin-top:0.5rem;">
          <a class="btn btn-primary btn-sm" href="{esc(p["liveUrl"])}" target="_blank" rel="noopener noreferrer">{esc(live_btn_label)} ↗</a>
          <a class="btn btn-outline btn-sm" href="{href}" data-project-id="{esc(p["id"])}">{esc(case_btn_label)} →</a>
        </div>
      </div>
    </article>'''
    return f'''<a class="{card_cls} reveal" href="{href}" data-project-id="{esc(p["id"])}" style="text-decoration:none;">
      {media_html}
      <div class="project-body">
        <div class="project-logo-lockup">
          {logo_html}
          <div>
            <div class="project-meta"><span class="project-status">{live_dot}{esc(pick(p["status"], lang))}</span><span>{esc(p["year"])}</span></div>
            <h3 class="project-title">{esc(p["title"])}</h3>
          </div>
        </div>
        <p class="project-summary">{esc(pick(p["summary"], lang))}</p>
        <div class="project-tags">{tags_html}</div>
        <div class="project-cta-row"><span>{esc(ui["projects"]["viewCase"])}</span><span aria-hidden="true">→</span></div>
      </div>
    </a>'''

def locked_shell(lang, rel_path, title, description, body_html, include_gsap=False, schema_obj=None, og_type="website"):
    ui = DATA["ui"][lang]
    nl = NAV_LABELS[lang]
    is_home = rel_path.strip("/") == ""
    canonical = SITE_URL + route_url(lang, rel_path)
    lang_btns = "".join(
        f'<a class="lang-btn{" active" if c == lang else ""}" href="{route_url(c, rel_path)}" hreflang="{c}" aria-label="{c.upper()}">{c.upper()}</a>'
        for c in ("en", "de", "bn")
    )
    hreflangs = (
        f'<link rel="alternate" hreflang="en" href="{SITE_URL + route_url("en", rel_path)}" />\n'
        f'  <link rel="alternate" hreflang="de" href="{SITE_URL + route_url("de", rel_path)}" />\n'
        f'  <link rel="alternate" hreflang="bn" href="{SITE_URL + route_url("bn", rel_path)}" />\n'
        f'  <link rel="alternate" hreflang="x-default" href="{SITE_URL + route_url("en", rel_path)}" />'
    )
    schema_tag = f'<script type="application/ld+json">{json.dumps(schema_obj, ensure_ascii=False)}</script>' if schema_obj else ""
    gsap_tags = (
        '<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.7/dist/gsap.min.js" defer></script>\n'
        '  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.7/dist/ScrollTrigger.min.js" defer></script>\n  '
        if include_gsap else ""
    )
    data_json = json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")

    return f'''<!DOCTYPE html>
<html lang="{lang}" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}" />
  <link rel="canonical" href="{canonical}" />
  {hreflangs}
  <meta name="robots" content="index, follow" />
  <meta name="google-site-verification" content="dsEOhK4pdvCe4UA7WVUKbacdKRdSPHkQM0104IHsIIk" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(description)}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{SITE_URL}/assets/images/og-shovo-1200x630.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(title)}" />
  <meta name="twitter:description" content="{esc(description)}" />
  <meta name="twitter:image" content="{SITE_URL}/assets/images/og-shovo-1200x630.jpg" />
  <meta name="theme-color" content="#0b0c0e" />
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="48x48" href="/assets/images/favicon-48x48.png" />
  <link rel="icon" type="image/png" sizes="96x96" href="/assets/images/favicon-96x96.png" />
  <link rel="icon" type="image/svg+xml" href="/assets/images/favicon.svg" />
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/images/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />
  {ANTI_FLASH}
  {FONTS_HTML}
  <link rel="stylesheet" href="/assets/css/styles.css?v={CSS_VER}" />
  {schema_tag}
</head>
<body data-api-base="{esc(API_BASE)}">
  <a class="skip-link" href="#main">{esc(ui["skip"])}</a>
  <div class="scroll-progress" aria-hidden="true"></div>

  <header class="site-header{"" if is_home else " scrolled"}">
    <div class="container header-inner">
      <a class="brand" href="{route_url(lang, "")}" aria-label="{esc(META["fullName"])}">
        {SVG_LOGO}
        <span>Shovo</span>
      </a>
      <nav class="primary-nav" aria-label="Primary navigation">
        <a class="nav-link" href="{anchor_url(lang, "projects", is_home)}">{esc(ui["nav"]["projects"])}</a>
        <a class="nav-link" href="{anchor_url(lang, "experience", is_home)}">{esc(ui["nav"]["experience"])}</a>
        <a class="nav-link" href="{anchor_url(lang, "skills", is_home)}">{esc(ui["nav"]["skills"])}</a>
        <a class="nav-link" href="{anchor_url(lang, "education", is_home)}">{esc(ui["nav"]["education"])}</a>
        <a class="nav-link" href="{anchor_url(lang, "certificates", is_home)}">{esc(ui["nav"]["certificates"])}</a>
        <a class="nav-link" href="{anchor_url(lang, "community", is_home)}">{esc(ui["nav"]["community"])}</a>
        <a class="nav-link" href="{anchor_url(lang, "contact", is_home)}">{esc(ui["nav"]["contact"])}</a>
      </nav>
      <div class="header-controls">
        <div class="lang-switch" role="group" aria-label="Language">{lang_btns}</div>
        <button class="icon-btn" type="button" data-theme-toggle aria-label="Toggle theme">{SVG_SUN}{SVG_MOON}</button>
        <button class="icon-btn menu-toggle" type="button" data-menu-open aria-label="Open menu" aria-controls="mobile-drawer" aria-expanded="false">{SVG_MENU}</button>
      </div>
    </div>
  </header>

  <div class="mobile-drawer" id="mobile-drawer" aria-hidden="true" inert>
    <div class="drawer-top">
      <span class="brand">{SVG_LOGO}<span>Shovo</span></span>
      <button class="icon-btn" type="button" data-menu-close aria-label="Close menu">{SVG_CLOSE}</button>
    </div>
    <nav class="drawer-links" aria-label="Mobile navigation" style="overflow-y:auto;">
      <a href="{anchor_url(lang, "projects", is_home)}">{esc(ui["nav"]["projects"])}</a>
      <a href="{anchor_url(lang, "experience", is_home)}">{esc(ui["nav"]["experience"])}</a>
      <a href="{anchor_url(lang, "skills", is_home)}">{esc(ui["nav"]["skills"])}</a>
      <a href="{anchor_url(lang, "education", is_home)}">{esc(ui["nav"]["education"])}</a>
      <a href="{anchor_url(lang, "certificates", is_home)}">{esc(ui["nav"]["certificates"])}</a>
      <a href="{anchor_url(lang, "community", is_home)}">{esc(ui["nav"]["community"])}</a>
      <a href="{anchor_url(lang, "contact", is_home)}">{esc(ui["nav"]["contact"])}</a>
      <a href="{route_url(lang, "faq")}">{esc(nl["faq"])}</a>
      <a href="{route_url(lang, "qa")}">{esc(nl["qa"])}</a>
    </nav>
    <div class="footer-copy">© 2027 {esc(META["fullName"])}</div>
  </div>

  <main id="main">{body_html}</main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-copy">© 2027 {esc(META["fullName"])}. {esc(ui["footer"]["rights"])}</div>
      <div class="footer-right">
        <nav class="footer-links" aria-label="Secondary and legal links">
          <a href="{route_url(lang, "faq")}">{esc(nl["faq"])}</a>
          <a href="{route_url(lang, "qa")}">{esc(nl["qa"])}</a>
          <a href="{route_url(lang, "privacy")}">{esc(ui["footer"]["privacy"])}</a>
          <a href="{route_url(lang, "usage-policy")}">{esc(ui["footer"]["usage"])}</a>
          <a href="{route_url(lang, "accessibility")}">{esc(nl["accessibility"])}</a>
        </nav>
      </div>
    </div>
  </footer>

  <div class="modal-backdrop" id="case-modal" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="case-modal-title">
    <div class="modal-panel" role="document">
      <div class="modal-header">
        <h3 id="case-modal-title" class="modal-title"></h3>
        <div class="modal-header-actions" id="case-modal-header-actions"></div>
        <button class="icon-btn" type="button" data-modal-close aria-label="Close modal">{SVG_CLOSE}</button>
      </div>
      <div class="modal-content" id="case-modal-body"></div>
    </div>
  </div>

  <script>window.__PORTFOLIO_DATA__ = {data_json};</script>
  {gsap_tags}<script src="/assets/js/site.js?v={JS_VER}" defer></script>
</body>
</html>'''

def page_header(lang, eyebrow, title_html, lead="", crumbs=None):
    nl = NAV_LABELS[lang]
    bc_items = [f'<a href="{route_url(lang, "")}">{esc(nl["home"])}</a>']
    for label, href in (crumbs or []):
        bc_items.append('<span aria-hidden="true">/</span>')
        if href:
            bc_items.append(f'<a href="{href}">{esc(label)}</a>')
        else:
            bc_items.append(f'<span aria-current="page">{esc(label)}</span>')
    lead_html = f'<p class="page-lead">{esc(lead)}</p>' if lead else ""
    return f'''<section class="page-hero"><div class="container">
      <nav class="breadcrumbs" aria-label="Breadcrumb">{"".join(bc_items)}</nav>
      <span class="eyebrow">{esc(eyebrow)}</span>
      <h1 class="page-title">{title_html}</h1>
      {lead_html}
    </div></section>'''

def page_schema(lang, rel_path, name, description, crumbs=None):
    page_url = SITE_URL + route_url(lang, rel_path)
    items = [
        {"@type": "ListItem", "position": 1, "name": NAV_LABELS[lang]["home"], "item": SITE_URL + route_url(lang, "")}
    ]
    pos = 2
    for label, href in (crumbs or []):
        item_url = (SITE_URL + href) if href else page_url
        items.append({"@type": "ListItem", "position": pos, "name": label, "item": item_url})
        pos += 1
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": f"{page_url}#webpage",
                "url": page_url,
                "name": name,
                "description": description,
                "inLanguage": lang,
                "isPartOf": {"@id": f"{SITE_URL}/#website"},
                "about": {"@id": f"{SITE_URL}/#person"},
                "breadcrumb": {"@id": f"{page_url}#breadcrumb"}
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{page_url}#breadcrumb",
                "itemListElement": items
            }
        ]
    }

def write_page(lang, rel_path, content):
    out_dir = os.path.join(ROOT, *([lang] if lang != "en" else []), *(rel_path.strip("/").split("/") if rel_path.strip("/") else []))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

def clean_redundant_pages():
    redundant = ["about", "experience", "education", "skills", "certifications", "community", "photography", "contact"]
    for base in ("", "de", "bn"):
        for r in redundant:
            p = os.path.join(ROOT, base, r) if base else os.path.join(ROOT, r)
            if os.path.isdir(p):
                shutil.rmtree(p)
                print(f"Removed redundant standalone dir: {p}")
        proj_idx = os.path.join(ROOT, base, "projects", "index.html") if base else os.path.join(ROOT, "projects", "index.html")
        if os.path.isfile(proj_idx):
            os.remove(proj_idx)
            print(f"Removed redundant projects index: {proj_idx}")

def build_all():
    clean_redundant_pages()
    standalone_routes = []

    for lang in ("en", "de", "bn"):
        ui = DATA["ui"][lang]
        nl = NAV_LABELS[lang]
        seo = DATA["seo"][lang]

        # ---- FULL 10-SECTION HOMEPAGE (RESTORED FROM e02068e + ALL VERIFIED IMPROVEMENTS) ----
        marquee_items = "".join(f'<span class="marquee-item">{esc(x)}</span>' for x in ui["hero"]["marquee"])
        about_paras = "".join(f"<p>{esc(p)}</p>" for p in ui["about"]["paragraphs"])
        about_facts = "".join(f'<div class="fact-cell"><span class="fact-label">{esc(f["label"])}</span><span class="fact-value">{esc(f["value"])}</span></div>' for f in ui["about"]["facts"])
        # Focused 10-skill evidence-backed grid
        skills_rows = []
        for idx, sk in enumerate(DATA.get("skillsList", []), 1):
            ev = sk.get("evidence", {})
            ev_href = ev.get("href", "#")
            if not ev.get("external") and ev_href.startswith("/"):
                ev_href = f"{prefix(lang)}{ev_href}"
            ext_attrs = ' target="_blank" rel="noopener noreferrer"' if ev.get("external") else ""
            ev_arrow = "↗" if ev.get("external") else "→"
            skills_rows.append(
                f'<article class="skill-item reveal">'
                f'<div class="skill-item-top"><span class="skill-num">{idx:02d}</span><span class="skill-type">{esc(pick(sk["type"], lang))}</span></div>'
                f'<h3 class="skill-title">{esc(pick(sk["title"], lang))}</h3>'
                f'<a class="skill-evidence-link" href="{esc(ev_href)}"{ext_attrs}>{esc(pick(ev.get("label",""), lang))} <span aria-hidden="true">{ev_arrow}</span></a>'
                f'</article>'
            )
        skills_grid_html = "".join(skills_rows)

        lang_cards = "".join(
            f'<article class="language-card reveal">'
            f'<div class="language-card-top"><span class="language-code">{esc(lg["code"].upper())}</span>'
            + (f' <span class="language-level">{esc(pick(lg["level"], lang))}</span>' if pick(lg["level"], lang) else '')
            + f'</div>'
            f'<h4 class="language-name">{esc(pick(lg["name"], lang))}</h4>'
            f'<p class="language-note">{esc(pick(lg["note"], lang))}</p>'
            f'</article>'
            for lg in DATA.get("languages", [])
        )
        proj_cards = "".join(render_project_card(p, lang) for p in DATA["projects"])
        exp_rows = "".join(
            f'<div class="ledger-row reveal"><div class="ledger-period">{esc(pick(e["period"], lang))}</div><div><h3 class="ledger-title">{esc(pick(e["title"], lang))}</h3><div class="ledger-org">{esc(e["org"])}</div><ul class="ledger-bullets">{"".join(f"<li>{esc(b)}</li>" for b in pick(e["bullets"], lang))}</ul></div><div class="ledger-badge">{esc(pick(e["badge"], lang))}</div></div>'
            for e in DATA["experience"]
        )
        edu_rows = "".join(
            f'<div class="ledger-row reveal"><div class="ledger-period">{esc(ed["period"])}</div><div><h3 class="ledger-title">{esc(pick(ed["title"], lang))}</h3><div class="ledger-org">{esc(ed["org"])}</div><p class="ledger-desc">{esc(pick(ed["desc"], lang))}</p></div><div class="ledger-badge">{esc(ed["badge"])}</div></div>'
            for ed in DATA["education"]
        )
        cert_group_label = {"en": "Coursera · Feb 2026", "de": "Coursera · Feb 2026", "bn": "Coursera · ফেব ২০২৬"}[lang]
        cert_rows = "".join(
            f'<div class="cert-row reveal"><div class="cert-date">{esc(cert_group_label)}</div><div class="cert-name">{esc(c["title"])}</div><div class="cert-issuer">{esc(c["issuer"])}</div><a class="cert-link" href="{esc(c["url"])}" target="_blank" rel="noopener noreferrer">{esc(ui["certificates"]["verifyBtn"])} ↗</a></div>'
            for c in DATA["certificates"]
        )
        act_pills = "".join(f"<span>{esc(a)}</span>" for a in ui["community"]["activities"])

        home_schema = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "@id": f"{SITE_URL}/#website",
                    "url": f"{SITE_URL}/",
                    "name": f"{META['fullName']} — Portfolio",
                    "inLanguage": ["en", "de", "bn"],
                    "publisher": {"@id": f"{SITE_URL}/#person"}
                },
                {
                    "@type": "ProfilePage",
                    "@id": f"{SITE_URL + route_url(lang, '')}#profilepage",
                    "url": SITE_URL + route_url(lang, ""),
                    "name": seo["title"],
                    "description": seo["description"],
                    "inLanguage": lang,
                    "isPartOf": {"@id": f"{SITE_URL}/#website"},
                    "mainEntity": {"@id": f"{SITE_URL}/#person"}
                },
                {
                    "@type": "Person",
                    "@id": f"{SITE_URL}/#person",
                    "name": META["fullName"],
                    "alternateName": ["Shovo", "Thuhidul", "মোহাম্মদ তৌহিদুল ইসলাম শুভ"],
                    "url": f"{SITE_URL}/",
                    "image": f"{SITE_URL}/assets/images/portraits/shovo-primary-960w.webp",
                    "address": {"@type": "PostalAddress", "addressLocality": "Dhaka", "addressCountry": "BD"},
                    "homeLocation": {"@type": "Place", "name": "Dhaka, Bangladesh"},
                    "birthPlace": {"@type": "Place", "name": "Chattogram, Bangladesh"},
                    "alumniOf": {
                        "@type": "EducationalOrganization",
                        "name": "Dhaka Polytechnic Institute",
                        "department": "Automobile Technology"
                    },
                    "memberOf": {"@id": f"{META['fswo']}#organization"},
                    "hasCredential": [
                        {
                            "@type": "EducationalOccupationalCredential",
                            "name": c["title"],
                            "recognizedBy": {"@type": "Organization", "name": c["issuer"]},
                            "url": c["url"]
                        }
                        for c in DATA["certificates"]
                    ],
                    "knowsLanguage": [
                        {"@type": "Language", "name": "Bengali", "alternateName": "bn"},
                        {"@type": "Language", "name": "German", "alternateName": "de"},
                        {"@type": "Language", "name": "English", "alternateName": "en"}
                    ],
                    "knowsAbout": [
                        "Automobile Technology",
                        "Automotive Aftersales Service",
                        "Graphic Design",
                        "Visual Communication",
                        "IT Support and Troubleshooting",
                        "AI Tools and Prompt Engineering",
                        "Microsoft 365",
                        "Digital Project Planning",
                        "Community Engagement"
                    ],
                    "sameAs": [META["github"], META["linkedin"], META["facebook"], META["instagram"], META["ldmt"], META["fswo"]]
                },
                {
                    "@type": "Organization",
                    "@id": f"{META['fswo']}#organization",
                    "name": "Friends Social Welfare Organization (FSWO)",
                    "url": META["fswo"],
                    "foundingDate": "2019",
                    "description": "Community-led, volunteer-run social welfare initiative active in Bangladesh since 2019.",
                    "founder": {"@id": f"{SITE_URL}/#person"}
                }
            ]
        }

        home_body = f'''
        <section class="hero">
          <div class="container hero-grid">
            <div>
              <div class="hero-meta hero-enter hero-enter-1"><span class="eyebrow"><span class="live-pulse" aria-hidden="true"></span>{esc(ui["hero"]["eyebrow"])}</span></div>
              <h1 class="hero-title hero-enter hero-enter-2">{esc(ui["hero"]["titleLine1"])}<span class="serif-line">{esc(ui["hero"]["titleLine2"])}</span></h1>
              <p class="hero-subtitle hero-enter hero-enter-3">{esc(ui["hero"]["subtitle"])}</p>
              <div class="hero-actions hero-enter hero-enter-4">
                <a class="btn btn-primary" href="#projects">{esc(ui["hero"]["ctaPrimary"])} →</a>
                <a class="btn btn-outline" href="#contact">{esc(ui["hero"]["ctaSecondary"])}</a>
              </div>
            </div>
            <figure class="hero-portrait-wrap hero-enter hero-enter-3">
              <div class="portrait-frame">
                <button type="button" class="lightbox-btn" aria-label="{esc(META["fullName"])} — {esc(ui["hero"]["portraitCaptionRight"])}" data-gallery-src="/assets/images/portraits/shovo-primary-1440w.webp" data-gallery-title="{esc(META["fullName"])}" data-gallery-caption="{esc(ui["hero"]["portraitCaptionRight"])}">
                  <picture>
                    <source type="image/webp" srcset="/assets/images/portraits/shovo-primary-480w.webp 480w, /assets/images/portraits/shovo-primary-960w.webp 960w, /assets/images/portraits/shovo-primary-1440w.webp 1440w" sizes="(max-width: 919px) 92vw, 460px" />
                    <img src="/assets/images/portraits/shovo-primary-960w.webp" alt="Mohammed Thuhidul Islam Shovo" width="960" height="1280" fetchpriority="high" />
                  </picture>
                </button>
              </div>
              <figcaption class="portrait-caption"><span>{esc(ui["hero"]["portraitCaptionLeft"])}</span><span>{esc(ui["hero"]["portraitCaptionRight"])}</span></figcaption>
            </figure>
          </div>
        </section>

        <div class="marquee-band" aria-label="Focus areas ticker" title="Click to pause or resume"><div class="marquee-track">{marquee_items}{marquee_items}</div></div>

        <section class="section" id="projects">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc(ui["projects"]["eyebrow"])}</span>
              <div><h2 class="section-title">{ui["projects"]["title"]}</h2><p class="section-lead">{esc(ui["projects"]["lead"])}</p></div>
            </div>
            <div class="projects-grid">{proj_cards}</div>
            {f'<p class="project-note reveal">{esc(ui["projects"]["caveat"])}</p>' if ui["projects"].get("caveat") else ''}
          </div>
        </section>

        <section class="section" id="experience">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc(ui["experience"]["eyebrow"])}</span>
              <div><h2 class="section-title">{ui["experience"]["title"]}</h2><p class="section-lead">{esc(ui["experience"]["lead"])}</p></div>
            </div>
            <div class="ledger">{exp_rows}</div>
          </div>
        </section>

        <section class="section" id="skills">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc(ui["skills"]["eyebrow"])}</span>
              <div><h2 class="section-title">{ui["skills"]["title"]}</h2><p class="section-lead">{esc(ui["skills"]["lead"])}</p></div>
            </div>
            <div class="cap-progress-line" aria-hidden="true"><div class="cap-progress-fill"></div></div>
            <div class="skills-focused-grid">{skills_grid_html}</div>
            <div class="languages-panel reveal">
              <div class="languages-panel-head">
                <h3 class="languages-title">{esc(ui["skills"].get("languagesTitle", "Languages"))}</h3>
                <p class="languages-lead">{esc(ui["skills"].get("languagesLead", ""))}</p>
              </div>
              <div class="languages-grid">{lang_cards}</div>
            </div>
          </div>
        </section>

        <section class="section" id="education">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc(ui["education"]["eyebrow"])}</span>
              <h2 class="section-title">{ui["education"]["title"]}</h2>
            </div>
            <div class="ledger">{edu_rows}</div>
          </div>
        </section>

        <section class="section" id="certificates">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc(ui["certificates"]["eyebrow"])}</span>
              <div><h2 class="section-title">{ui["certificates"]["title"]}</h2><p class="section-lead">{esc(ui["certificates"]["lead"])}</p></div>
            </div>
            <div class="cert-table">{cert_rows}</div>
          </div>
        </section>

        <section class="section" id="community">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc(ui["community"]["eyebrow"])}</span>
              <h2 class="section-title">{ui["community"]["title"]}</h2>
            </div>
            <div class="community-grid">
              <div class="reveal">
                <div class="fswo-logo-lockup">
                  <img src="/assets/images/logos/fswo-logo.png" alt="Friends Social Welfare Organization official logo" width="68" height="51" />
                  <span class="status-notice" style="margin-bottom:0;">{esc(ui["community"]["badge"])}</span>
                </div>
                <p style="color:var(--text-secondary);font-size:1.02rem;line-height:1.7;">{esc(ui["community"]["body"])}</p>
                <div class="activity-pills">{act_pills}</div>
                <div style="margin-top:1.75rem;"><a class="btn btn-outline" href="{esc(META["fswo"])}" target="_blank" rel="noopener noreferrer">{esc(ui["community"]["visitSite"])} ↗</a></div>
              </div>
              <figure class="community-media reveal">
                <button type="button" class="lightbox-btn" aria-label="Friends Social Welfare Organization — {esc(ui["community"]["photoLabel"])}" data-gallery-src="/assets/images/projects/fswo-live.webp" data-gallery-title="Friends Social Welfare Organization" data-gallery-caption="{esc(ui["community"]["photoLabel"])}">
                  <img src="/assets/images/projects/fswo-live.webp" alt="Friends Social Welfare Organization website capture" width="1280" height="800" />
                </button>
                <figcaption class="photo-note">{esc(ui["community"]["photoLabel"])}</figcaption>
              </figure>
            </div>
          </div>
        </section>

        <section class="section" id="gallery">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc({"en": "07 / Photography", "de": "07 / Fotografie", "bn": "০৭ / ফটোগ্রাফি"}[lang])}</span>
              <div><h2 class="section-title">{esc({"en": "Photography", "de": "Fotografie", "bn": "ফটোগ্রাফি"}[lang])}</h2><p class="section-lead">{esc({"en": "Original photographs captured on location.", "de": "Eigene Fotografien vor Ort aufgenommen.", "bn": "ব্যক্তিগতভাবে তোলা মৌলিক আলোকচিত্র।"}[lang])}</p></div>
            </div>
            <div id="gallery-container" class="gallery-empty reveal">
              <p style="font-size:0.95rem;color:var(--text-secondary);">{esc({"en": "Published photographs load automatically here.", "de": "Veröffentlichte Fotos werden hier automatisch geladen.", "bn": "প্রকাশিত আলোকচিত্রগুলো এখানে স্বয়ংক্রিয়ভাবে প্রদর্শিত হয়।"}[lang])}</p>
            </div>
          </div>
        </section>

        <section class="section" id="contact">
          <div class="container">
            <div class="section-header reveal">
              <span class="eyebrow">{esc({"en": "08 / Contact", "de": "08 / Kontakt", "bn": "০৮ / যোগাযোগ"}[lang])}</span>
              <div><h2 class="section-title">{ui["contact"]["title"]}</h2><p class="section-lead">{esc(ui["contact"]["lead"])}</p></div>
            </div>
            <div class="contact-grid">
              <div class="reveal">
                <span class="fact-label">{esc(ui["contact"]["profiles"])}</span>
                <p style="color:var(--text-secondary);margin-top:0.5rem;">{esc(ui["contact"]["locationLine"])}</p>
                <div class="social-row">{social_icons_html()}</div>
              </div>
              <form class="contact-form reveal" id="contact-form" novalidate>
                <input type="text" name="website" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true" />
                <div class="field-row">
                  <div class="field"><label for="c-name">{esc(ui["contact"]["name"])}</label><input id="c-name" name="name" type="text" required maxlength="120" /></div>
                  <div class="field"><label for="c-email">{esc(ui["contact"]["email"])}</label><input id="c-email" name="email" type="email" required maxlength="180" /></div>
                </div>
                <div class="field"><label for="c-subject">{esc(ui["contact"]["subject"])}</label><input id="c-subject" name="subject" type="text" maxlength="160" /></div>
                <div class="field"><label for="c-message">{esc(ui["contact"]["message"])}</label><textarea id="c-message" name="message" required maxlength="2500"></textarea></div>
                <p class="privacy-inline-note">{esc(nl["askNote"])} <a href="{route_url(lang, "privacy")}">{esc(nl["privacyLink"])}</a></p>
                <div style="display:flex;align-items:center;gap:1rem;flex-wrap:wrap;">
                  <button class="btn btn-primary" type="submit">{esc(ui["contact"]["send"])} →</button>
                  <span class="form-status" role="status" aria-live="polite"></span>
                </div>
              </form>
            </div>
          </div>
        </section>'''

        write_page(lang, "", locked_shell(lang, "", seo["title"], seo["description"], home_body, include_gsap=True, schema_obj=home_schema, og_type="profile"))
        if lang == "en": standalone_routes.append("")

        # ---- DEDICATED PROJECT CASE STUDIES (SUPPLEMENT HOMEPAGE) ----
        projs = DATA["projects"]
        for i, p in enumerate(projs):
            rel = f"projects/{p['slug']}"
            cs = p["caseStudy"]
            labels = ui["projects"]["labels"]
            prev_p = projs[i - 1] if i > 0 else None
            next_p = projs[i + 1] if i < len(projs) - 1 else None
            logo_badge = f'<img class="project-logo-img" src="{esc(p["logo"])}" alt="{esc(p["title"])} official logo" width="48" height="48" />' if p.get("logoKind") == "official" else f'<span class="project-wordmark">{esc("".join(w[0] for w in p["title"].split()[:2]).upper())}</span>'
            if p.get("visualType") == "editorial" and p.get("image"):
                visual_html = f'<figure class="case-hero-lightbox" style="border:1px solid var(--border-hairline);background:#0d0e11;margin-bottom:2rem;overflow:hidden;"><button type="button" class="lightbox-btn" aria-label="{esc(p["title"])} — {esc(labels["visualNoteReal"])}" data-gallery-src="{esc(p["image"])}" data-gallery-title="{esc(p["title"])}" data-gallery-caption="{esc(labels["visualNoteReal"])}"><img src="{esc(p["image"])}" alt="{esc(p["title"])} editorial visual" width="1280" height="720" style="width:100%;height:auto;max-height:520px;object-fit:cover;display:block;" /></button><figcaption class="photo-note">{esc(labels["visualNoteReal"])}</figcaption></figure>'
            elif p.get("visualType") == "screenshot" and p.get("image"):
                visual_html = f'<figure class="case-hero-lightbox" style="border:1px solid var(--border-hairline);background:#0d0e11;margin-bottom:2rem;"><button type="button" class="lightbox-btn" aria-label="{esc(p["title"])} — {esc(labels["visualNoteReal"])}" data-gallery-src="{esc(p["image"])}" data-gallery-title="{esc(p["title"])}" data-gallery-caption="{esc(labels["visualNoteReal"])}"><img src="{esc(p["image"])}" alt="{esc(p["title"])} live capture" width="1280" height="800" style="width:100%;height:auto;max-height:560px;object-fit:contain;" /></button><figcaption class="photo-note">{esc(labels["visualNoteReal"])}</figcaption></figure>'
            else:
                sp = p.get("spec") or {}
                banner_html = f'<img class="spec-banner-img" src="{esc(p["logo"])}" alt="{esc(p["title"])} official banner" />' if p.get("logoKind") == "banner" else ""
                visual_html = f'<div class="spec-plate" style="border:1px solid var(--border-hairline);margin-bottom:2rem;min-height:200px;"><div class="spec-grid-bg" aria-hidden="true"></div><div class="spec-top"><span class="spec-index">{esc(sp.get("index",""))}</span><span class="spec-lang">{esc(sp.get("language",""))}</span></div>{banner_html}<div class="spec-repo"><span class="pulse-dot-inline"></span><span>{esc(sp.get("repo", p["title"]))}</span></div><div class="spec-metrics">{"".join(f"<span class=spec-metric>{esc(m)}</span>" for m in sp.get("metrics",[]))}</div><span class="spec-footnote">{esc(labels["visualNoteSpec"])}</span></div>'
            feats = "".join(f"<li>— {esc(x)}</li>" for x in pick(cs["features"], lang))
            links = "".join(filter(None, [
                f'<a class="btn btn-primary" href="{esc(p["liveUrl"])}" target="_blank" rel="noopener noreferrer">{esc(ui["projects"]["liveLink"])} ↗</a>' if p.get("liveUrl") else "",
                f'<a class="btn btn-outline" href="{esc(p["repoUrl"])}" target="_blank" rel="noopener noreferrer">{esc(ui["projects"]["repoLink"])} ↗</a>' if p.get("repoUrl") else "",
            ]))
            case_body = page_header(lang, f"{pick(p['status'], lang)} · {p['year']}", esc(p["title"]), pick(p["summary"], lang), crumbs=[(ui["nav"]["projects"], anchor_url(lang, "projects", False)), (p["title"], None)]) + f'''
            <section class="page-body"><div class="container" style="max-width:980px;">
              <div class="project-logo-lockup" style="margin-bottom:1.75rem;">{logo_badge}<div><span class="eyebrow">{esc(labels["overview"])}</span><div class="project-tags" style="margin-top:0.4rem;">{"".join(f"<span class=tag>{esc(t)}</span>" for t in p.get("tags",[]))}</div></div></div>
              {visual_html}
              <p style="font-size:1.12rem;color:var(--text-primary);margin-bottom:1.75rem;max-width:66ch;">{esc(pick(cs["overview"], lang))}</p>
              <div class="case-grid">
                <div class="case-block"><h4>{esc(labels["problem"])}</h4><p>{esc(pick(cs["problem"], lang))}</p></div>
                <div class="case-block"><h4>{esc(labels["features"])}</h4><ul>{feats}</ul></div>
                <div class="case-block"><h4>{esc(labels["tools"])}</h4><p>{esc(pick(cs["tools"], lang))}</p></div>
                <div class="case-block"><h4>{esc(labels["contribution"])}</h4><p>{esc(pick(cs["contribution"], lang))}</p></div>
              </div>
              <div class="project-note" style="margin-top:2rem;"><strong>{esc(labels["decisions"])}:</strong> {esc(pick(cs["decisions"], lang))}</div>
              <div class="hero-actions" style="margin-top:2rem;">{links}</div>
              <nav class="case-nav" aria-label="Project navigation">
                <div>{f'<a class="btn btn-outline btn-sm" href="{route_url(lang, "projects/" + prev_p["slug"])}">← {esc(prev_p["title"])}</a>' if prev_p else f'<a class="btn btn-outline btn-sm" href="{anchor_url(lang, "projects", False)}">← {esc(nl["backProjects"])}</a>'}</div>
                <div>{f'<a class="btn btn-outline btn-sm" href="{route_url(lang, "projects/" + next_p["slug"])}">{esc(next_p["title"])} →</a>' if next_p else f'<a class="btn btn-outline btn-sm" href="{anchor_url(lang, "projects", False)}">{esc(nl["backProjects"])} →</a>'}</div>
              </nav>
            </div></section>'''
            case_schema = page_schema(lang, rel, f"{p['title']} — {META['fullName']}", pick(p["summary"], lang)[:155], crumbs=[(ui["nav"]["projects"], anchor_url(lang, "projects", False)), (p["title"], None)])
            if p.get("id") == "mail-merge-by-shovo":
                case_schema["@graph"].append({
                    "@type": "SoftwareApplication",
                    "name": p["title"],
                    "url": p["liveUrl"],
                    "applicationCategory": "ProductivityApplication",
                    "operatingSystem": "Web, Google Chrome",
                    "softwareVersion": "2.0.1",
                    "author": {"@id": f"{SITE_URL}/#person"},
                    "description": pick(p["summary"], lang)
                })
            write_page(lang, rel, locked_shell(lang, rel, f"{p['title']} — {META['fullName']}", pick(p["summary"], lang)[:155], case_body, schema_obj=case_schema))
            if lang == "en": standalone_routes.append(rel)

        # ---- NECESSARY STANDALONE: FAQ ----
        cat_btns = f'<button class="faq-cat-btn active" type="button" data-faq-cat="all" aria-pressed="true">{esc(nl["all"])}</button>' + "".join(
            f'<button class="faq-cat-btn" type="button" data-faq-cat="{esc(c["id"])}" aria-pressed="false">{esc(pick(c["label"], lang))}</button>'
            for c in DATA["faqCategories"]
        )
        faq_items = "".join(
            f'<div class="faq-item" data-cat="{esc(item["cat"])}">'
            f'<button class="faq-trigger" type="button" aria-expanded="false" aria-controls="faq-p-{idx}"><span>{esc(pick(item["q"], lang))}</span><span class="faq-icon" aria-hidden="true">+</span></button>'
            f'<div class="faq-panel" id="faq-p-{idx}" hidden><p>{esc(pick(item["a"], lang))}</p></div></div>'
            for idx, item in enumerate(DATA["faq"])
        )
        faq_body = page_header(lang, nl["faq"], nl["faq"], nl["faqLead"], crumbs=[(nl["faq"], None)]) + f'''
        <section class="page-body"><div class="container" style="max-width:920px;">
          <div class="faq-controls">
            <label for="faq-search" class="sr-only">{esc(nl["searchFaq"])}</label>
            <input id="faq-search" class="faq-search" type="search" placeholder="{esc(nl["searchFaq"])}" />
            <div class="faq-cats" role="group" aria-label="FAQ categories">{cat_btns}</div>
          </div>
          <div class="faq-list" id="faq-list">{faq_items}</div>
          <p id="faq-empty" style="color:var(--text-secondary);padding:1.5rem 0;" hidden>{esc(nl["noFaq"])}</p>
        </div></section>'''
        write_page(lang, "faq", locked_shell(lang, "faq", f"{nl['faq']} — {META['fullName']}", nl["faqLead"], faq_body, schema_obj=page_schema(lang, "faq", f"{nl['faq']} — {META['fullName']}", nl["faqLead"], [(nl["faq"], None)])))
        if lang == "en": standalone_routes.append("faq")

        # ---- NECESSARY STANDALONE: Q&A ----
        qa_cards = "".join(f'<article class="qa-card"><span class="qa-topic">{esc(pick(q["topic"], lang))}</span><h2>{esc(pick(q["q"], lang))}</h2><p>{esc(pick(q["a"], lang))}</p></article>' for q in DATA["qa"])
        qa_body = page_header(lang, nl["qa"], nl["qa"], nl["askNote"], crumbs=[(nl["qa"], None)]) + f'''
        <section class="page-body"><div class="container">
          <div class="qa-grid">{qa_cards}</div>
          <div style="max-width:680px;border-top:1px solid var(--border-hairline);padding-top:2.5rem;">
            <h2 style="font-size:1.5rem;font-weight:500;margin-bottom:0.5rem;">{esc(nl["askTitle"])}</h2>
            <p style="color:var(--text-secondary);margin-bottom:1.5rem;">{esc(nl["askNote"])}</p>
            <form class="contact-form" id="qa-form" data-sending="{esc(ui["contact"]["sending"])}" data-sent="{esc(ui["contact"]["sent"])}" data-error="{esc(ui["contact"]["error"])}">
              <input type="text" name="website" class="sr-only" tabindex="-1" autocomplete="off" aria-hidden="true" />
              <div class="field-row">
                <div class="field"><label for="q-name">{esc(ui["contact"]["name"])}</label><input id="q-name" name="name" type="text" required maxlength="120" /></div>
                <div class="field"><label for="q-email">{esc(ui["contact"]["email"])}</label><input id="q-email" name="email" type="email" required maxlength="180" /></div>
              </div>
              <div class="field"><label for="q-subj">{esc(ui["contact"]["subject"])}</label><input id="q-subj" name="subject" type="text" maxlength="160" /></div>
              <div class="field"><label for="q-msg">{esc(ui["contact"]["message"])}</label><textarea id="q-msg" name="message" required maxlength="2500"></textarea></div>
              <p class="privacy-inline-note"><a href="{route_url(lang, "privacy")}">{esc(nl["privacyLink"])}</a></p>
              <div style="display:flex;align-items:center;gap:1rem;flex-wrap:wrap;"><button class="btn btn-primary" type="submit">{esc(ui["contact"]["send"])} →</button><span class="form-status" role="status" aria-live="polite"></span></div>
            </form>
          </div>
        </div></section>'''
        write_page(lang, "qa", locked_shell(lang, "qa", f"{nl['qa']} — {META['fullName']}", nl["askNote"][:155], qa_body, schema_obj=page_schema(lang, "qa", f"{nl['qa']} — {META['fullName']}", nl["askNote"][:155], [(nl["qa"], None)])))
        if lang == "en": standalone_routes.append("qa")

        # ---- NECESSARY STANDALONE: PRIVACY, USAGE POLICY, ACCESSIBILITY ----
        priv_desc = "Privacy practices, actual data flows, and Personal Data Protection Act 2026 disclosures."
        write_page(lang, "privacy", locked_shell(lang, "privacy", f"{ui['footer']['privacy']} — {META['fullName']}", priv_desc,
            page_header(lang, "Legal", esc(ui["footer"]["privacy"]), crumbs=[(ui["footer"]["privacy"], None)]) + f'<section class="page-body"><div class="container"><article class="legal-article">{PRIVACY_HTML[lang]}</article></div></section>',
            schema_obj=page_schema(lang, "privacy", f"{ui['footer']['privacy']} — {META['fullName']}", priv_desc, [(ui["footer"]["privacy"], None)])))
        if lang == "en": standalone_routes.append("privacy")

        usage_desc = "Copyright, original portrait protection, and automated crawler policy."
        write_page(lang, "usage-policy", locked_shell(lang, "usage-policy", f"{ui['footer']['usage']} — {META['fullName']}", usage_desc,
            page_header(lang, "Policy", esc(ui["footer"]["usage"]), crumbs=[(ui["footer"]["usage"], None)]) + f'<section class="page-body"><div class="container"><article class="legal-article">{USAGE_HTML[lang]}</article></div></section>',
            schema_obj=page_schema(lang, "usage-policy", f"{ui['footer']['usage']} — {META['fullName']}", usage_desc, [(ui["footer"]["usage"], None)])))
        if lang == "en": standalone_routes.append("usage-policy")

        a11y_desc = "Accessibility features and feedback contact (WCAG 2.2 AA target)."
        write_page(lang, "accessibility", locked_shell(lang, "accessibility", f"{nl['accessibility']} — {META['fullName']}", a11y_desc,
            page_header(lang, "Accessibility", esc(nl["accessibility"]), crumbs=[(nl["accessibility"], None)]) + f'<section class="page-body"><div class="container"><article class="legal-article">{ACCESSIBILITY_HTML[lang]}</article></div></section>',
            schema_obj=page_schema(lang, "accessibility", f"{nl['accessibility']} — {META['fullName']}", a11y_desc, [(nl["accessibility"], None)])))
        if lang == "en": standalone_routes.append("accessibility")

    # Branded 404.html (uses locked header/footer)
    notfound_body = page_header("en", "404", "Page not found", "The page you requested does not exist or has been moved.", crumbs=[("404", None)]) + '''
    <section class="page-body"><div class="container"><div class="hero-actions"><a class="btn btn-primary" href="/">Return Home →</a><a class="btn btn-outline" href="/#projects">View Projects</a><a class="btn btn-outline" href="/#contact">Contact</a></div></div></section>'''
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(locked_shell("en", "404", f"Page Not Found — {META['fullName']}", "Requested page could not be found.", notfound_body))

    # Clean sitemap.xml (strict LF, reciprocal hreflang + x-default, Google Sitemaps 0.9)
    urls_xml = []
    for r in standalone_routes:
        prio = "1.0" if r == "" else ("0.8" if r.startswith("projects/") else "0.6")
        x_default = SITE_URL + route_url("en", r)
        for lang in ("en", "de", "bn"):
            loc = SITE_URL + route_url(lang, r)
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{SITE_URL + route_url(c, r)}"/>' for c in ("en", "de", "bn"))
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{x_default}"/>'
            urls_xml.append(f'  <url>\n    <loc>{loc}</loc>{alts}\n    <priority>{prio}</priority>\n  </url>')
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls_xml) + '\n</urlset>\n')

    with open(os.path.join(ROOT, "assets", "images", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="4" fill="#0b0c0e"/><rect x="1.5" y="1.5" width="29" height="29" rx="3" fill="none" stroke="#eceee9" stroke-width="1.4"/><path d="M21.5 11.2c-.8-1.4-2.5-2.2-5-2.2-3.1 0-5.2 1.4-5.2 3.5 0 4.5 10.7 2.2 10.7 7.1 0 2.2-2.2 3.6-5.5 3.6-2.7 0-4.6-.8-5.7-2.4" fill="none" stroke="#eceee9" stroke-width="1.8" stroke-linecap="round"/><circle cx="23.5" cy="8.5" r="1.6" fill="#c2a478"/></svg>')
    print(f"BUILT {len(standalone_routes) * 3} pages ({len(standalone_routes)} routes x 3 languages) + 404.html + sitemap.xml ({len(urls_xml)} URLs)")

if __name__ == "__main__":
    build_all()
