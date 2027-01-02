"""
Comprehensive Persistent Validation Suite for shovo127.github.io
Run from repository root:
  python scripts/validate_site.py          # local static + SEO + link + image + schema audit
  python scripts/validate_site.py --live   # also verify HTTP 200 on all 30 live production URLs
"""
import json, os, re, sys, urllib.request
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = ROOT if os.path.isfile(os.path.join(ROOT, "sitemap.xml")) else os.path.join(ROOT, "site")
CHECK_LIVE = "--live" in sys.argv
BASE = "https://shovo127.github.io"

sm = ET.parse(os.path.join(SITE, "sitemap.xml"))
urls = [el.text for el in sm.getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
assert len(urls) == 33, f"Expected 33 URLs, got {len(urls)}"

banned = [
    "Field Coordinator", "Feldkoordinator", "ফিল্ড কো-অর্ডিনেটর",
    "LEAD ARCHITECT", "engineered by", "React Familiarity", "Public Speaking",
    "Automobile Engineering Graduate", "Original Portrait · Uncropped", "Full Frame",
    "without invented ratings", "rather than senior software engineering",
    "returned HTTP 200", "UNITAR", "Gallery Ready for Uploads",
    "Level not formally assessed", "4.89", "৪.৮৯", "262/300", "২৬২/৩০০",
    "unregistered", "Unregistered", "without verified public source ownership"
]
errors = []
ld_ok = 0
bc_ok = 0
live_ok = 0
canon_seen = set()
desc_by_lang = {"en": set(), "de": set(), "bn": set()}
checked_internal = 0
checked_imgs = 0

def local_path_for_url(u):
    rel = u.replace(BASE + "/", "").strip("/")
    return os.path.join(SITE, *rel.split("/"), "index.html") if rel else os.path.join(SITE, "index.html")

for u in urls:
    if "/admin/" in u or u.endswith("/404.html"):
        errors.append(f"EXCLUDED URL in sitemap: {u}")
    if u in canon_seen:
        errors.append(f"DUPLICATE sitemap URL: {u}")
    canon_seen.add(u)

    fp = local_path_for_url(u)
    if not os.path.isfile(fp):
        errors.append(f"MISSING FILE: {fp}")
        continue
    txt = open(fp, encoding="utf-8").read()

    # Language code
    m_lang = re.search(r'<html lang="([^"]+)"', txt)
    lang = m_lang.group(1) if m_lang else "unknown"
    if lang not in ("en", "de", "bn"):
        errors.append(f"INVALID html lang '{lang}' in {u}")

    # Robots: no accidental noindex
    if re.search(r'<meta name="robots"[^>]*noindex', txt, re.I):
        errors.append(f"ACCIDENTAL noindex in {u}")

    # Banned wording check
    for b in banned:
        if b.lower() in txt.lower():
            errors.append(f"BANNED '{b}' in {u}")

    # Canonical check
    mc = re.search(r'<link rel="canonical" href="([^"]+)"', txt)
    if not mc or mc.group(1) != u:
        errors.append(f"CANONICAL mismatch in {u}")

    # Title, description, H1 checks
    mt = re.search(r"<title>(.*?)</title>", txt, re.S)
    md = re.search(r'<meta name="description" content="([^"]*)"', txt)
    h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", txt, re.S)
    if not mt or not mt.group(1).strip():
        errors.append(f"MISSING title in {u}")
    if not md or len(md.group(1).strip()) < 30:
        errors.append(f"MISSING/SHORT meta description in {u}")
    else:
        if md.group(1) in desc_by_lang.get(lang, set()):
            errors.append(f"DUPLICATE meta description in [{lang}] {u}")
        if lang in desc_by_lang:
            desc_by_lang[lang].add(md.group(1))
    if len(h1s) != 1:
        errors.append(f"EXPECTED 1 H1, got {len(h1s)} in {u}")

    # Reciprocal hreflang check
    for hl in ("en", "de", "bn", "x-default"):
        if f'hreflang="{hl}"' not in txt:
            errors.append(f"MISSING hreflang={hl} in {u}")

    # GSC verification meta tag preserved
    if "dsEOhK4pdvCe4UA7WVUKbacdKRdSPHkQM0104IHsIIk" not in txt:
        errors.append(f"MISSING GSC verification tag in {u}")

    # JSON-LD check
    mld = re.search(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)
    if not mld:
        errors.append(f"MISSING JSON-LD in {u}")
    else:
        ld = json.loads(mld.group(1))
        graph = ld.get("@graph", [])
        types = [n.get("@type") for n in graph]
        if "WebSite" in types or "WebPage" in types:
            ld_ok += 1
        if "BreadcrumbList" in types:
            bc_ok += 1
        if "#person" not in json.dumps(graph):
            errors.append(f"MISSING #person ref in {u}")

    # Internal links & image existence/alt checks (excluding JSON script payloads)
    html_only = re.sub(r"<script.*?</script>", "", txt, flags=re.S)
    for href in re.findall(r'href="(/[^"#?]*)"', html_only):
        if href.startswith("/assets/") or href in ("/favicon.ico", "/site.webmanifest", "/admin/"):
            continue
        checked_internal += 1
        target_fp = os.path.join(SITE, *href.strip("/").split("/"), "index.html") if href.strip("/") else os.path.join(SITE, "index.html")
        if not os.path.isfile(target_fp):
            errors.append(f"BROKEN internal link '{href}' in {u}")
    for img_tag in re.findall(r"<img\b[^>]*>", html_only):
        m_src = re.search(r'src="(/assets/[^"]+)"', img_tag)
        if m_src:
            checked_imgs += 1
            asset_fp = os.path.join(SITE, *m_src.group(1).strip("/").split("/"))
            if not os.path.isfile(asset_fp):
                errors.append(f"MISSING image asset '{m_src.group(1)}' in {u}")
        if 'alt="' not in img_tag:
            errors.append(f"IMAGE missing alt attr in {u}: {img_tag[:60]}")

    # Optional live HTTP 200 verification
    if CHECK_LIVE:
        try:
            req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            r = urllib.request.urlopen(req, timeout=10)
            if r.status == 200:
                live_ok += 1
            else:
                errors.append(f"LIVE HTTP {r.status}: {u}")
        except Exception as e:
            errors.append(f"LIVE ERR {u}: {e}")

# Homepage-specific checks (Gmail rule, FSWO Co-founder, Organization.founder)
for lang, rel, expected_role in [
    ("en", "", "Co-founder"),
    ("de", "de", "Mitgründer"),
    ("bn", "bn", "সহ-প্রতিষ্ঠাতা"),
]:
    fp = os.path.join(SITE, rel, "index.html") if rel else os.path.join(SITE, "index.html")
    txt = open(fp, encoding="utf-8").read()
    body = txt.split("<body")[1]
    mailto_n = body.count('href="mailto:tshovo127@gmail.com"')
    vis_email = "tshovo127@gmail.com" in re.sub(r'href="mailto:[^"]+"', "", re.sub(r"<script.*?</script>", "", body, flags=re.S))
    footer_email = "tshovo127@gmail.com" in body.split("<footer")[1].split("</footer>")[0]
    if mailto_n != 1 or vis_email or footer_email:
        errors.append(f"GMAIL rule failed on {lang}: mailto={mailto_n} vis={vis_email} footer={footer_email}")
    if expected_role not in body:
        errors.append(f"MISSING FSWO role '{expected_role}' on {lang}")
    # Verify FAQ & Q&A absent from primary navigation
    m_nav = re.search(r'<nav class="primary-nav"[^>]*>(.*?)</nav>', body, re.S)
    if m_nav and ('/faq/' in m_nav.group(1) or '/qa/' in m_nav.group(1)):
        errors.append(f"FAQ/Q&A found in primary nav on {lang}")
    # Verify section order: Projects immediately before Experience before Skills before Education
    pos = [body.find(f'id="{sid}"') for sid in ("projects", "experience", "skills", "education", "certificates", "community", "contact")]
    if any(p == -1 for p in pos) or pos != sorted(pos):
        errors.append(f"SECTION ORDER mismatch on {lang}: {pos}")
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S).group(1))
    org = [n for n in ld["@graph"] if n.get("@type") == "Organization"]
    if not org or org[0].get("founder", {}).get("@id") != "https://shovo127.github.io/#person":
        errors.append(f"MISSING Organization.founder link on {lang}")

# robots.txt sanity
robots = open(os.path.join(SITE, "robots.txt"), encoding="utf-8").read()
if "Disallow: /admin/" not in robots or "Sitemap: https://shovo127.github.io/sitemap.xml" not in robots:
    errors.append("robots.txt missing /admin/ disallow or Sitemap directive")

live_part = f" live_200={live_ok}/30" if CHECK_LIVE else ""
print(f"VALIDATE_SITE: urls={len(urls)} ld_ok={ld_ok}/{len(urls)} breadcrumbs={bc_ok}/{len(urls)-3} internal_links={checked_internal} images={checked_imgs}{live_part} errors={len(errors)}")
if errors:
    for e in errors:
        print("  ERR:", e)
    raise SystemExit(1)
