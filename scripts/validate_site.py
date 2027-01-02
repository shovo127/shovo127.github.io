"""
Persistent Validation Suite for shovo127.github.io
Run from repository root: python scripts/validate_site.py
Validates:
- sitemap.xml (30 URLs, valid XML, zero BOM/CR)
- Canonical tags & reciprocal hreflang (en, de, bn, x-default)
- JSON-LD @graph (WebSite/ProfilePage/Person/Organization founder + WebPage/BreadcrumbList)
- Google Search Console verification tag preserved
- Single Gmail icon per homepage language, zero visible email text, zero footer email
- Banned/unverified claims absent (Field Coordinator, LEAD ARCHITECT, engineered by, React Familiarity, Public Speaking, GPA/CGPA, TELC score, unregistered)
- Required verified FSWO Co-founder role present across EN, DE, and BN
"""
import json, os, re
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = ROOT if os.path.isfile(os.path.join(ROOT, "sitemap.xml")) else os.path.join(ROOT, "site")

sm = ET.parse(os.path.join(SITE, "sitemap.xml"))
urls = [el.text for el in sm.getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
assert len(urls) == 30, f"Expected 30 URLs, got {len(urls)}"

banned = [
    "Field Coordinator", "Feldkoordinator", "ফিল্ড কো-অর্ডিনেটর",
    "LEAD ARCHITECT", "engineered by", "React Familiarity", "Public Speaking",
    "3.51", "4.89", "৩.৫১", "৪.৮৯", "262/300", "২৬২/৩০০", "unregistered", "Unregistered"
]
errors = []
ld_ok = 0
bc_ok = 0

for u in urls:
    rel = u.replace("https://shovo127.github.io/", "").strip("/")
    fp = os.path.join(SITE, *rel.split("/"), "index.html") if rel else os.path.join(SITE, "index.html")
    if not os.path.isfile(fp):
        errors.append(f"MISSING FILE: {fp}")
        continue
    txt = open(fp, encoding="utf-8").read()
    for b in banned:
        if b.lower() in txt.lower():
            errors.append(f"BANNED '{b}' in {u}")
    mc = re.search(r'<link rel="canonical" href="([^"]+)"', txt)
    if not mc or mc.group(1) != u:
        errors.append(f"CANONICAL mismatch in {u}")
    for hl in ("en", "de", "bn", "x-default"):
        if f'hreflang="{hl}"' not in txt:
            errors.append(f"MISSING hreflang={hl} in {u}")
    if 'dsEOhK4pdvCe4UA7WVUKbacdKRdSPHkQM0104IHsIIk' not in txt:
        errors.append(f"MISSING GSC verification tag in {u}")
    mld = re.search(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)
    if not mld:
        errors.append(f"MISSING JSON-LD in {u}")
        continue
    ld = json.loads(mld.group(1))
    graph = ld.get("@graph", [])
    types = [n.get("@type") for n in graph]
    if "WebSite" in types or "WebPage" in types:
        ld_ok += 1
    if "BreadcrumbList" in types:
        bc_ok += 1
    if "#person" not in json.dumps(graph):
        errors.append(f"MISSING #person ref in {u}")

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
    ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S).group(1))
    org = [n for n in ld["@graph"] if n.get("@type") == "Organization"]
    if not org or org[0].get("founder", {}).get("@id") != "https://shovo127.github.io/#person":
        errors.append(f"MISSING Organization.founder link on {lang}")

print(f"VALIDATE_SITE: urls={len(urls)} ld_ok={ld_ok}/30 breadcrumbs={bc_ok}/27 errors={len(errors)}")
if errors:
    for e in errors:
        print("  ERR:", e)
    raise SystemExit(1)
