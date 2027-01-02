# Localized Privacy Policy (19 points, honest real data flows),
# Content & Image Usage Policy (obsolete AI-illustration copy removed),
# and Accessibility Statement (WCAG 2.2 AA target).

PRIVACY_HTML = {
    "en": """
<p class="legal-meta">Effective date: January 2027 · Last updated: January 2027</p>
<p>This Privacy Policy explains how personal information is handled on <strong>shovo127.github.io</strong>, operated individually by <strong>Mohammed Thuhidul Islam Shovo</strong> (born in Chattogram, currently based in Dhaka, Bangladesh). This website is a personal portfolio, not a registered company or commercial service, and no Data Protection Officer is appointed.</p>

<h2>1. Operator &amp; Privacy Contact</h2>
<p>Operator: Mohammed Thuhidul Islam Shovo (Dhaka, Bangladesh). To submit a privacy inquiry, access, correction, or deletion request, please use the <a href="/#contact">Contact page</a> or message via verified social profiles (LinkedIn or GitHub).</p>

<h2>2. Personal Information Collected</h2>
<p>Browsing public pages does not require registration and does not collect your name, phone number, or residential address. Personal data is collected only when you voluntarily submit the Contact form or the Q&amp;A question form.</p>

<h2>3. Contact &amp; Q&amp;A Form Data</h2>
<p>When you submit a form, the following fields are sent over HTTPS: your name, email address, optional subject, message text, selected language code (<code>en</code>, <code>de</code>, or <code>bn</code>), and a hidden anti-spam honeypot field. Messages submitted through the Q&amp;A page are prefixed with <code>[Q&amp;A Question]</code> and are never published automatically.</p>

<h2>4. Hosting &amp; Technical Request Logs</h2>
<p>The static frontend is hosted on GitHub Pages, and API requests are handled by Cloudflare Workers. Those infrastructure providers may temporarily process standard technical request metadata (such as IP address, browser user agent, timestamp, and requested URL) to deliver pages, prevent abuse, and maintain reliability.</p>

<h2>5. How Form Data Is Transmitted &amp; Stored</h2>
<p>Form submissions are sent directly to a dedicated Cloudflare Worker API (<code>shovo-portfolio-api</code>) over HTTPS and stored in a private Cloudflare D1 database (<code>shovo-portfolio-db</code>). A salted cryptographic SHA-256 hash of the request IP address (not raw IP text) is recorded alongside the submission for basic abuse prevention.</p>

<h2>6. Active Service Providers &amp; Roles</h2>
<ul>
  <li><strong>GitHub Pages (GitHub, Inc.):</strong> Serves the public static HTML, CSS, JavaScript, and optimised image files.</li>
  <li><strong>Cloudflare Workers &amp; D1 (Cloudflare, Inc.):</strong> Hosts the contact/Q&amp;A API, gallery metadata API, and Admin API.</li>
  <li><strong>Cloudflare R2 (Cloudflare, Inc.):</strong> Stores photography uploaded through the Admin Panel.</li>
  <li><strong>Google Fonts (Google LLC):</strong> Delivers webfont files requested by your browser when displaying pages.</li>
</ul>
<p>No advertising networks, third-party analytics trackers, or data brokers are integrated on this website.</p>

<h2>7. Third-Party Font Requests</h2>
<p>Pages load typography from <code>fonts.googleapis.com</code> and <code>fonts.gstatic.com</code>. When your browser requests those fonts, Google may receive standard HTTP connection data such as your IP address and browser details under Google's own privacy policy.</p>

<h2>8. Cookies &amp; Local Storage</h2>
<p>On public pages, this site uses <strong>no tracking or advertising cookies</strong>. It stores only a single <code>localStorage</code> key (<code>shovo-theme</code>) inside your browser to remember your chosen light or dark theme.</p>

<h2>9. Admin-Only Session Cookies</h2>
<p>The restricted <code>/admin/</code> area uses a single <code>HttpOnly; Secure; SameSite=None</code> session cookie strictly to maintain an authenticated administrator session. Ordinary visitors never receive this cookie.</p>

<h2>10. Purposes &amp; Lawful Basis</h2>
<p>Submitted contact or question data is processed strictly for reviewing and replying to your inquiry, or evaluating whether a general question merits a public response without exposing your identity. Processing rests on your voluntary submission and consent, and on legitimate security interests for abuse prevention.</p>

<h2>11. Data Retention &amp; Actual System Limitation</h2>
<p>Submitted messages remain stored in the private D1 database until manually reviewed and deleted by the operator through the Admin Panel. <strong>Honest disclosure:</strong> this portfolio currently does <em>not</em> operate an automated timed-deletion job, so no fixed automatic retention period is promised.</p>

<h2>12. Access, Correction &amp; Deletion Requests</h2>
<p>You may request access to, correction of, or deletion of personal data you submitted by contacting the operator through the <a href="/#contact">Contact page</a>. Requests are reviewed manually and handled as promptly as practical.</p>

<h2>13. Withdrawal of Consent &amp; User Rights</h2>
<p>You may withdraw consent for further processing of a message you submitted and ask for its deletion. If you consider this site's handling of personal data relevant under Bangladesh's <strong>Personal Data Protection Act, 2026 (Act No. 63 of 2026 / ব্যক্তিগত উপাত্ত সুরক্ষা আইন, ২০২৬)</strong>, note that publishing this policy does not constitute a formal legal certification of compliance; it transparently documents actual practices and limitations.</p>

<h2>14. International Processing &amp; Transfers</h2>
<p>Because GitHub Pages, Cloudflare's global edge network, and Google Fonts operate internationally, technical request data and submitted messages may be processed on servers outside Bangladesh.</p>

<h2>15. Security Measures</h2>
<p>Measures include HTTPS transport, salted hashing of passwords and IP references, CSRF checks and rate limiting on Admin routes, honeypot filtering on forms, and separation of public static files from the private D1 database. No online system can guarantee absolute security.</p>

<h2>16. Children's Privacy</h2>
<p>This personal portfolio is intended for professional, academic, and general informational audiences and does not knowingly collect personal data from children.</p>

<h2>17. External Links</h2>
<p>Links to GitHub, LinkedIn, Facebook, Instagram, Coursera, Lerne Deutsch Mit Technologie, and Friends Social Welfare Organization (FSWO) lead to external platforms governed by their own privacy policies.</p>

<h2>18. Policy Updates</h2>
<p>This policy may be updated when site features or legal requirements change. The effective date at the top reflects the latest revision.</p>

<h2>19. Complaints &amp; Further Questions</h2>
<p>For questions, concerns, or privacy complaints regarding this website, please contact Mohammed Thuhidul Islam Shovo directly via the <a href="/#contact">Contact page</a>.</p>
""",
    "de": """
<p class="legal-meta">Gültig ab: Januar 2027 · Zuletzt aktualisiert: Januar 2027</p>
<p>Diese Datenschutzerklärung erläutert die Verarbeitung personenbezogener Daten auf <strong>shovo127.github.io</strong>, betrieben von <strong>Mohammed Thuhidul Islam Shovo</strong> (geboren in Chattogram, wohnhaft in Dhaka, Bangladesch). Dies ist ein persönliches Portfolio – kein eingetragenes Unternehmen – ohne bestellten Datenschutzbeauftragten.</p>

<h2>1. Verantwortlicher &amp; Kontakt</h2>
<p>Verantwortlich: Mohammed Thuhidul Islam Shovo (Dhaka, Bangladesch). Datenschutzanfragen sowie Auskunfts-, Berichtigungs- oder Löschanfragen können über die <a href="/de/#contact">Kontaktseite</a> gestellt werden.</p>

<h2>2. Erhobene personenbezogene Daten</h2>
<p>Beim Besuch öffentlicher Seiten ist keine Registrierung nötig; Name, Telefonnummer oder Wohnadresse werden nicht erhoben. Daten werden nur verarbeitet, wenn Sie das Kontakt- oder Q&amp;A-Formular freiwillig absenden.</p>

<h2>3. Kontakt- &amp; Q&amp;A-Formular</h2>
<p>Beim Absenden werden Name, E-Mail-Adresse, optionaler Betreff, Nachrichtentext, Sprachcode sowie ein unsichtbares Spam-Schutzfeld per HTTPS übermittelt. Q&amp;A-Fragen erhalten den Zusatz <code>[Q&amp;A Question]</code> und werden niemals automatisch veröffentlicht.</p>

<h2>4. Hosting &amp; technische Protokolle</h2>
<p>GitHub Pages hostet die statische Website; Cloudflare Workers verarbeitet API-Anfragen. Diese Anbieter können vorübergehend technische Verbindungsdaten (IP-Adresse, Browsertyp, Zeitstempel, URL) zur Auslieferung und Absicherung verarbeiten.</p>

<h2>5. Übertragung &amp; Speicherung</h2>
<p>Formulardaten gelangen über HTTPS an den Cloudflare Worker (<code>shovo-portfolio-api</code>) und werden in einer privaten Cloudflare-D1-Datenbank gespeichert. Zur Missbrauchsprävention wird lediglich ein gesalzener SHA-256-Hash der IP-Adresse gespeichert.</p>

<h2>6. Eingesetzte Dienstleister</h2>
<ul>
  <li><strong>GitHub Pages (GitHub, Inc.):</strong> Auslieferung der statischen Website.</li>
  <li><strong>Cloudflare Workers &amp; D1 (Cloudflare, Inc.):</strong> API und private Datenbank.</li>
  <li><strong>Cloudflare R2 (Cloudflare, Inc.):</strong> Medienspeicher für hochgeladene Galerie-Fotos.</li>
  <li><strong>Google Fonts (Google LLC):</strong> Bereitstellung der Webfonts.</li>
</ul>
<p>Es werden keine Werbe-Tracker, Drittanbieter-Analysen oder Datenverkäufe eingesetzt.</p>

<h2>7. Externe Webfonts</h2>
<p>Schriften werden über <code>fonts.googleapis.com</code> und <code>fonts.gstatic.com</code> geladen; dabei erhält Google technisch notwendige Verbindungsdaten gemäß eigener Datenschutzerklärung.</p>

<h2>8. Cookies &amp; Local Storage</h2>
<p>Öffentliche Seiten setzen keine Tracking- oder Werbe-Cookies. Im Browser wird lediglich <code>shovo-theme</code> im <code>localStorage</code> gespeichert, um Hell-/Dunkelmodus zu merken.</p>

<h2>9. Admin-Session-Cookie</h2>
<p>Der geschützte Bereich <code>/admin/</code> nutzt ein einzelnes <code>HttpOnly; Secure; SameSite=None</code>-Session-Cookie ausschließlich für die angemeldete Verwaltung.</p>

<h2>10. Zwecke &amp; Rechtsgrundlage</h2>
<p>Die Verarbeitung erfolgt ausschließlich zur Bearbeitung und Beantwortung Ihrer Anfrage auf Basis Ihrer freiwilligen Übermittlung sowie berechtigter Sicherheitsinteressen gegen Spam.</p>

<h2>11. Speicherdauer &amp; Systemgrenze</h2>
<p>Nachrichten bleiben gespeichert, bis sie manuell im Admin-Bereich gelöscht werden. Es existiert derzeit <strong>keine automatische zeitgesteuerte Löschung</strong>; daher wird keine feste Löschfrist zugesichert.</p>

<h2>12. Auskunft, Berichtigung &amp; Löschung</h2>
<p>Sie können Auskunft, Berichtigung oder Löschung Ihrer übermittelten Daten über die <a href="/de/#contact">Kontaktseite</a> anfordern.</p>

<h2>13. Widerruf &amp; rechtlicher Hinweis</h2>
<p>Sie können Ihre Einwilligung jederzeit widerrufen. Die Erwähnung des <strong>Personal Data Protection Act, 2026 von Bangladesch (Act No. 63 of 2026)</strong> stellt keine formelle Rechtskonformitäts-Bescheinigung dar, sondern dokumentiert tatsächliche Prozesse und Grenzen offen.</p>

<h2>14. Internationale Verarbeitung</h2>
<p>Durch die globale Infrastruktur von GitHub, Cloudflare und Google Fonts können technische Daten außerhalb Bangladeschs verarbeitet werden.</p>

<h2>15. Sicherheitsmaßnahmen</h2>
<p>HTTPS, gesalzene Hashes für Passwörter und IP-Referenzen, CSRF-Prüfung, Rate-Limiting im Admin und Honeypot-Schutz. Absolute Sicherheit kann im Internet niemand garantieren.</p>

<h2>16. Datenschutz von Kindern</h2>
<p>Dieses Portfolio richtet sich an berufliches und allgemeines Fachpublikum und erhebt wissentlich keine Daten von Kindern.</p>

<h2>17. Externe Links</h2>
<p>Links zu GitHub, LinkedIn, Facebook, Instagram, Coursera, LDMT und FSWO führen zu externen Plattformen mit eigenen Datenschutzrichtlinien.</p>

<h2>18. Änderungen</h2>
<p>Diese Erklärung wird bei Bedarf aktualisiert; das Datum oben zeigt den aktuellen Stand.</p>

<h2>19. Beschwerden &amp; Rückfragen</h2>
<p>Bitte wenden Sie sich bei Datenschutzfragen direkt über die <a href="/de/#contact">Kontaktseite</a> an Mohammed Thuhidul Islam Shovo.</p>
""",
    "bn": """
<p class="legal-meta">কার্যকর তারিখ: জানুয়ারি ২০২৭ · সর্বশেষ হালনাগাদ: জানুয়ারি ২০২৭</p>
<p>এই গোপনীয়তা নীতিতে ব্যাখ্যা করা হয়েছে কীভাবে <strong>shovo127.github.io</strong> ওয়েবসাইটে ব্যক্তিগত তথ্য পরিচালিত হয়। এটি <strong>মোহাম্মদ তৌহিদুল ইসলাম শুভ</strong> (জন্মস্থান চট্টগ্রাম, বর্তমান অবস্থান ঢাকা, বাংলাদেশ)-এর ব্যক্তিগত পোর্টফোলিও — এটি কোনো নিবন্ধিত কোম্পানি নয় এবং কোনো ডেটা প্রোটেকশন অফিসার (DPO) নিযুক্ত নেই।</p>

<h2>১. পরিচালনাকারী ও যোগাযোগ</h2>
<p>পরিচালনাকারী: মোহাম্মদ তৌহিদুল ইসলাম শুভ (ঢাকা, বাংলাদেশ)। গোপনীয়তা-সংক্রান্ত প্রশ্ন বা তথ্য দেখা, সংশোধন বা মুছে ফেলার অনুরোধের জন্য <a href="/bn/#contact">যোগাযোগ পাতা</a> ব্যবহার করুন।</p>

<h2>২. সংগৃহীত ব্যক্তিগত তথ্য</h2>
<p>পাবলিক পাতাগুলো দেখার জন্য কোনো নিবন্ধন লাগে না এবং ফোন নম্বর বা বাসার ঠিকানা সংগ্রহ করা হয় না। কেবল আপনি নিজে স্বেচ্ছায় যোগাযোগ বা Q&amp;A ফর্ম পূরণ করলেই তথ্য সংগৃহীত হয়।</p>

<h2>৩. যোগাযোগ ও Q&amp;A ফর্মের তথ্য</h2>
<p>ফর্ম জমা দিলে নাম, ইমেইল, ঐচ্ছিক বিষয়, বার্তা, নির্বাচিত ভাষা কোড এবং স্প্যাম প্রতিরোধী গোপন ফিল্ড HTTPS-এর মাধ্যমে পাঠানো হয়। Q&amp;A পাতার প্রশ্নগুলো <code>[Q&amp;A Question]</code> হিসেবে সংরক্ষিত হয় এবং কখনোই স্বয়ংক্রিয়ভাবে প্রকাশ করা হয় না।</p>

<h2>৪. হোস্টিং ও কারিগরি লগ</h2>
<p>স্ট্যাটিক সাইট GitHub Pages-এ এবং API Cloudflare Workers-এ চলে। সেবা সচল ও নিরাপদ রাখতে এই প্রতিষ্ঠানগুলো সাময়িকভাবে IP, ব্রাউজার তথ্য ও সময়সীমা প্রক্রিয়া করতে পারে।</p>

<h2>৫. তথ্য প্রেরণ ও সংরক্ষণ</h2>
<p>বার্তাগুলো HTTPS-এ <code>shovo-portfolio-api</code> হয়ে ব্যক্তিগত Cloudflare D1 ডেটাবেজে সংরক্ষিত হয়। অপব্যবহার রোধে মূল IP-এর বদলে কেবল সল্টযুক্ত SHA-256 হ্যাশ রাখা হয়।</p>

<h2>৬. ব্যবহৃত সেবাদাতা প্রতিষ্ঠান</h2>
<ul>
  <li><strong>GitHub Pages:</strong> পাবলিক স্ট্যাটিক ফাইল সরবরাহ করে।</li>
  <li><strong>Cloudflare Workers ও D1:</strong> ফর্ম API ও ব্যক্তিগত ডেটাবেজ পরিচালনা করে।</li>
  <li><strong>Cloudflare R2:</strong> অ্যাডমিন প্যানেলে আপলোড করা ছবি সংরক্ষণ করে।</li>
  <li><strong>Google Fonts:</strong> বাংলা ও ল্যাটিন ফন্ট সরবরাহ করে।</li>
</ul>
<p>কোনো বিজ্ঞাপন ট্র্যাকার বা তৃতীয় পক্ষের ডেটা বিক্রি চালু নেই।</p>

<h2>৭. ফন্ট অনুরোধ</h2>
<p>ওয়েবফন্ট <code>fonts.googleapis.com</code> ও <code>fonts.gstatic.com</code> থেকে লোড হয়; এতে Google নিজস্ব গোপনীয়তা নীতি অনুযায়ী সংযোগ তথ্য পেতে পারে।</p>

<h2>৮. কুকি ও লোকাল স্টোরেজ</h2>
<p>পাবলিক পাতায় কোনো ট্র্যাকিং কুকি নেই। কেবল থিম পছন্দ মনে রাখতে ব্রাউজারে <code>shovo-theme</code> সংরক্ষিত হয়।</p>

<h2>৯. অ্যাডমিন সেশন কুকি</h2>
<p>সুরক্ষিত <code>/admin/</code> অংশে লগইন বজায় রাখতে কেবল একটি <code>HttpOnly; Secure; SameSite=None</code> কুকি ব্যবহৃত হয়।</p>

<h2>১০. উদ্দেশ্য ও বৈধ ভিত্তি</h2>
<p>প্রেরিত বার্তা কেবল আপনার প্রশ্নের উত্তর দেওয়া ও নিরাপত্তা নিশ্চিত করার জন্য ব্যবহৃত হয়।</p>

<h2>১১. তথ্য সংরক্ষণ মেয়াদ ও সীমাবদ্ধতা</h2>
<p>বার্তাগুলো অ্যাডমিন প্যানেল থেকে ম্যানুয়ালি মুছে না ফেলা পর্যন্ত ডেটাবেজে থাকে। বর্তমানে কোনো <strong>স্বয়ংক্রিয় সময়ভিত্তিক মুছে ফেলার ব্যবস্থা নেই</strong>; তাই নির্দিষ্ট স্বয়ংক্রিয় মেয়াদ দাবি করা হচ্ছে না।</p>

<h2>১২. তথ্য দেখা, সংশোধন ও মুছে ফেলা</h2>
<p>আপনার পাঠানো তথ্য দেখতে, সংশোধন করতে বা মুছে ফেলতে <a href="/bn/#contact">যোগাযোগ পাতার</a> মাধ্যমে অনুরোধ করতে পারেন।</p>

<h2>১৩. সম্মতি প্রত্যাহার ও আইনি প্রসঙ্গ</h2>
<p>আপনি যেকোনো সময় সম্মতি প্রত্যাহার করে তথ্য মুছে ফেলার অনুরোধ করতে পারেন। বাংলাদেশের <strong>ব্যক্তিগত উপাত্ত সুরক্ষা আইন, ২০২৬ (২০২৬ সনের ৬৩ নং আইন)</strong> প্রসঙ্গে উল্লেখ করা হচ্ছে যে, এই নীতিমালা প্রকাশ করা কোনো আনুষ্ঠানিক আইনি প্রত্যয়ন নয়; এটি প্রকৃত তথ্য-প্রক্রিয়াকরণের স্বচ্ছ বিবরণ।</p>

<h2>১৪. আন্তর্জাতিক প্রক্রিয়াকরণ</h2>
<p>GitHub, Cloudflare ও Google Fonts-এর বৈশ্বিক নেটওয়ার্কের কারণে কারিগরি তথ্য বাংলাদেশের বাইরে প্রক্রিয়াকৃত হতে পারে।</p>

<h2>১৫. নিরাপত্তা ব্যবস্থা</h2>
<p>HTTPS, সল্টযুক্ত পাসওয়ার্ড ও IP হ্যাশ, CSRF সুরক্ষা, রেট-লিমিট এবং হানিপট ফিল্টারিং ব্যবহৃত হয়। তবে অনলাইনে শতভাগ নিরাপত্তার নিশ্চয়তা কেউ দিতে পারে না।</p>

<h2>১৬. শিশুদের গোপনীয়তা</h2>
<p>এই পোর্টফোলিওটি পেশাগত ও সাধারণ দর্শকদের জন্য তৈরি; জেনেশুনে শিশুদের ব্যক্তিগত তথ্য সংগ্রহ করা হয় না।</p>

<h2>১৭. বাহ্যিক লিংক</h2>
<p>GitHub, LinkedIn, Facebook, Instagram, Coursera, LDMT এবং FSWO লিংকগুলো নিজস্ব গোপনীয়তা নীতিমালার অধীনে পরিচালিত।</p>

<h2>১৮. নীতিমালা হালনাগাদ</h2>
<p>প্রয়োজনে এই নীতিমালা পরিবর্তিত হতে পারে; উপরের তারিখ সর্বশেষ সংশোধন নির্দেশ করে।</p>

<h2>১৯. অভিযোগ ও প্রশ্ন</h2>
<p>কোনো প্রশ্ন বা অভিযোগ থাকলে <a href="/bn/#contact">যোগাযোগ পাতার</a> মাধ্যমে সরাসরি যোগাযোগ করুন।</p>
"""
}

USAGE_HTML = {
    "en": """
<p class="legal-meta">Effective date: January 2027 · Last updated: January 2027</p>
<p>This Content &amp; Image Usage Policy governs how original text, portraits, photographs, project editorial visuals, and design assets published on <strong>shovo127.github.io</strong> may be viewed, indexed, or reused.</p>

<h2>1. Copyright Ownership</h2>
<p>Unless otherwise attributed to an official project, issuing organization, or third-party platform, all original written content, portraits, photography, layouts, and editorial compositions on <code>shovo127.github.io</code> are © 2027 Mohammed Thuhidul Islam Shovo. All rights reserved.</p>

<h2>2. Original Portraits &amp; Personal Identity Protection</h2>
<p>Original photographs of Mohammed Thuhidul Islam Shovo are personal identity assets. You may view them on this website, but you may <strong>not</strong> download, copy, crop, alter, redistribute, publish elsewhere, use for impersonation, or include them in any dataset or image-generation workflow without prior written permission.</p>

<h2>3. Reproduction &amp; Redistribution</h2>
<p>Reproducing, mirroring, reposting, or redistributing original articles, case-study text, portraits, gallery photographs, or site layouts—in whole or in part, for commercial or non-commercial purposes—requires prior written permission from the site owner.</p>

<h2>4. Automated Scraping, Extraction &amp; Bulk Downloading</h2>
<p>Unauthorized automated scraping, programmatic harvesting, bulk downloading of images or pages, and cloning of this website's structure or media assets are strictly prohibited.</p>

<h2>5. AI Visibility vs. AI Training &amp; Dataset Harvesting</h2>
<p>Search engines and AI-powered search systems may read and reference public factual information on this site so that people searching for Mohammed Thuhidul Islam Shovo receive accurate information and links to his official portfolio and profiles. However, <strong>copying, bulk downloading, storing protected images, redistributing original content, or using any original portrait, photograph, or text to train AI models or build datasets requires prior written permission.</strong></p>

<h2>6. Impersonation &amp; Unauthorized Modification</h2>
<p>Creating fake profiles, derivative likenesses, deepfakes, misleading edits, or false professional claims using Mohammed Thuhidul Islam Shovo's name, portraits, credentials, or project descriptions is prohibited.</p>

<h2>7. Permitted Ordinary Search-Engine Indexing</h2>
<p>Legitimate search engines (such as Google and Bing) are permitted to crawl and index public pages, titles, descriptions, and structured metadata so visitors can discover this portfolio. The restricted <code>/admin/</code> area remains disallowed and non-indexed.</p>

<h2>8. Project Screenshots, Editorial Visuals &amp; Third-Party Rights</h2>
<p>Live website captures (such as Friends Social Welfare Organization) show genuine public interfaces. Editorial visuals representing projects are illustrative artworks rather than product screenshots. Official project logos, Coursera verification pages, GitHub repositories, and external platforms remain the property of their respective owners.</p>

<h2>9. Technical Directives Caveat (<code>robots.txt</code>)</h2>
<p>Technical crawler signals in <code>robots.txt</code> (including <code>Content-Signal: search=yes, ai-train=no, use=reference</code>) express the owner's usage boundaries as standard technical requests; they cannot mechanically guarantee that every third-party scraper or automated system will comply.</p>

<h2>10. External Links</h2>
<p>This website links to third-party platforms (GitHub, LinkedIn, Facebook, Instagram, Coursera, Lerne Deutsch Mit Technologie, and FSWO) governed by their own terms and privacy policies.</p>

<h2>11. Permission Requests</h2>
<p>To request written permission to cite, reproduce, or license any original text, portrait, or photograph from this portfolio, please submit a request through the <a href="/#contact">Contact section</a>.</p>
""",
    "de": """
<p class="legal-meta">Gültig ab: Januar 2027 · Zuletzt aktualisiert: Januar 2027</p>
<p>Diese Nutzungsrichtlinie regelt den Umgang mit Originaltexten, Porträts, Fotografien, redaktionellen Projektgrafiken und Designelementen auf <strong>shovo127.github.io</strong>.</p>

<h2>1. Urheberrecht</h2>
<p>Soweit nicht anders gekennzeichnet, unterliegen alle eigenen Texte, Porträts, Fotografien, Layouts und redaktionellen Kompositionen auf <code>shovo127.github.io</code> dem Urheberrecht © 2027 Mohammed Thuhidul Islam Shovo. Alle Rechte vorbehalten.</p>

<h2>2. Schutz der Originalporträts</h2>
<p>Die Originalfotografien von Mohammed Thuhidul Islam Shovo dürfen ohne vorherige schriftliche Genehmigung weder heruntergeladen, kopiert, verändert, weiterverbreitet, für Identitätsmissbrauch genutzt noch in Datensätze oder KI-Systeme eingespeist werden.</p>

<h2>3. Vervielfältigung &amp; Weiterverbreitung</h2>
<p>Jede Vervielfältigung, Spiegelung oder Weiterverbreitung eigener Texte, Fallstudien, Porträts, Galeriebilder oder Layouts erfordert eine vorherige schriftliche Zustimmung.</p>

<h2>4. Automatisiertes Scraping &amp; Massen-Downloads</h2>
<p>Unbefugtes Scraping, automatisierte Extraktion, Massen-Downloads von Bildern oder Seiten sowie das Klonen der Website sind untersagt.</p>

<h2>5. KI-Sichtbarkeit vs. KI-Training &amp; Datensatz-Erstellung</h2>
<p>Suchmaschinen und KI-Suchsysteme dürfen öffentliche Fakten dieser Website lesen und referenzieren, damit Nutzer bei der Suche nach Mohammed Thuhidul Islam Shovo korrekte Informationen und Links finden. Das <strong>Herunterladen, Speichern geschützter Bilder, Weiterverbreiten oder Verwenden eigener Porträts, Fotos und Texte zum KI-Training oder zur Datensatzerstellung erfordert jedoch eine vorherige schriftliche Genehmigung.</strong></p>

<h2>6. Identitätsmissbrauch &amp; unbefugte Bearbeitung</h2>
<p>Gefälschte Profile, Deepfakes, irreführende Bildbearbeitungen oder falsche berufliche Behauptungen unter Verwendung von Name, Porträts oder Nachweisen sind unzulässig.</p>

<h2>7. Zulässige Suchmaschinen-Indexierung</h2>
<p>Reguläre Suchmaschinen (z. B. Google und Bing) dürfen öffentliche Seiten, Titel, Beschreibungen und strukturierte Daten indexieren. Der Bereich <code>/admin/</code> bleibt ausgeschlossen.</p>

<h2>8. Projektbilder &amp; Rechte Dritter</h2>
<p>Live-Aufnahmen (z. B. FSWO) zeigen reale Websites; redaktionelle Projektgrafiken sind illustrative Darstellungen und keine Produkt-Screenshots. Offizielle Logos und verlinkte Plattformen bleiben Eigentum der jeweiligen Rechteinhaber.</p>

<h2>9. Hinweis zu <code>robots.txt</code></h2>
<p>Anweisungen in <code>robots.txt</code> (einschließlich <code>Content-Signal: search=yes, ai-train=no, use=reference</code>) sind technische Hinweise und garantieren nicht mechanisch die Einhaltung durch alle Drittanbieter.</p>

<h2>10. Externe Links</h2>
<p>Externe Links zu GitHub, LinkedIn, Facebook, Instagram, Coursera, LDMT und FSWO unterliegen den Bedingungen der jeweiligen Anbieter.</p>

<h2>11. Genehmigungsanfragen</h2>
<p>Schriftliche Nutzungsanfragen richten Sie bitte über den <a href="/de/#contact">Kontaktbereich</a>.</p>
""",
    "bn": """
<p class="legal-meta">কার্যকর তারিখ: জানুয়ারি ২০২৭ · সর্বশেষ হালনাগাদ: জানুয়ারি ২০২৭</p>
<p>এই কনটেন্ট ও ইমেজ ব্যবহার নীতিমালায় নির্ধারণ করা হয়েছে কীভাবে <strong>shovo127.github.io</strong>-এর মৌলিক লেখা, পোর্ট্রেট, ফটোগ্রাফি, এডিটোরিয়াল চিত্র ও ডিজাইন উপাদান দেখা, ইনডেক্স বা ব্যবহার করা যাবে।</p>

<h2>১. কপিরাইট মালিকানা</h2>
<p>অন্যথায় উল্লেখ না থাকলে <code>shovo127.github.io</code>-এর সকল মৌলিক লেখা, পোর্ট্রেট, ছবি ও ডিজাইন © ২০২৭ মোহাম্মদ তৌহিদুল ইসলাম শুভ। সর্বস্বত্ব সংরক্ষিত।</p>

<h2>২. মূল পোর্ট্রেট ও ব্যক্তিগত পরিচয় সুরক্ষা</h2>
<p>লিখিত অনুমতি ছাড়া মোহাম্মদ তৌহিদুল ইসলাম শুভ-এর কোনো মূল পোর্ট্রেট ডাউনলোড, কপি, পরিবর্তন, পুনঃপ্রচার, ছদ্মবেশ ধারণ বা কোনো ডেটাসেট/এআই সিস্টেমে ব্যবহার করা যাবে না।</p>

<h2>৩. পুনঃমুদ্রণ ও পুনঃবিতরণ</h2>
<p>এই ওয়েবসাইটের মৌলিক লেখা, কেস-স্টাডি বিবরণ, পোর্ট্রেট, গ্যালারি ছবি বা লেআউট বাণিজ্যিক বা অবাণিজ্যিকভাবে কপি বা পুনঃবিতরণের জন্য পূর্ব লিখিত অনুমতি প্রয়োজন।</p>

<h2>৪. স্বয়ংক্রিয় স্ক্র্যাপিং ও বাল্ক ডাউনলোড</h2>
<p>অননুমোদিত স্ক্র্যাপিং, স্বয়ংক্রিয় তথ্য আহরণ, বাল্ক ইমেজ ডাউনলোড এবং সাইটের কাঠামো বা মিডিয়া ক্লোন করা সম্পূর্ণ নিষিদ্ধ।</p>

<h2>৫. এআই অনুসন্ধানযোগ্যতা বনাম এআই প্রশিক্ষণ</h2>
<p>সার্চ ইঞ্জিন ও এআই অনুসন্ধান ব্যবস্থা এই পোর্টফোলিওর পাবলিক তথ্য পড়ে রেফারেন্স হিসেবে ব্যবহার করতে পারবে, যাতে কেউ মোহাম্মদ তৌহিদুল ইসলাম শুভ সম্পর্কে খুঁজলে সঠিক তথ্য ও অফিশিয়াল লিংক পান। তবে <strong>পূর্ব লিখিত অনুমতি ছাড়া কোনো ছবি বা কনটেন্ট ডাউনলোড, সংরক্ষণ, পুনঃবিতরণ বা এআই মডেল প্রশিক্ষণ/ডেটাসেট তৈরিতে ব্যবহার করা যাবে না।</strong></p>

<h2>৬. ছদ্মবেশ ও অননুমোদিত পরিবর্তন</h2>
<p>নাম, পোর্ট্রেট, সনদ বা প্রকল্পের তথ্য ব্যবহার করে ভুয়া প্রোফাইল, ডিপফেক বা বিভ্রান্তিকর সম্পাদনা তৈরি করা নিষিদ্ধ।</p>

<h2>৭. বৈধ সার্চ ইঞ্জিন ইনডেক্সিং</h2>
<p>Google ও Bing-সহ বৈধ সার্চ ইঞ্জিনগুলো পাবলিক পাতা, শিরোনাম, বিবরণ ও স্ট্রাকচার্ড ডেটা ক্রল ও ইনডেক্স করতে পারবে। <code>/admin/</code> অংশটি ক্রল ও ইনডেক্সিং থেকে মুক্ত থাকবে।</p>

<h2>৮. প্রকল্প চিত্র ও তৃতীয় পক্ষের অধিকার</h2>
<p>লাইভ ক্যাপচার (যেমন FSWO) বাস্তব ওয়েবসাইট প্রদর্শন করে। এডিটোরিয়াল চিত্রগুলো প্রকল্পের বিষয়বস্তুর শৈল্পিক উপস্থাপনা—কোনো কাল্পনিক অ্যাপ স্ক্রিনশট নয়। অফিশিয়াল লোগো ও বাহ্যিক প্ল্যাটফর্মগুলো সংশ্লিষ্ট মালিকদের সম্পত্তি।</p>

<h2>৯. <code>robots.txt</code> কারিগরি নির্দেশনার সীমাবদ্ধতা</h2>
<p><code>robots.txt</code>-এর নির্দেশনা (<code>Content-Signal: search=yes, ai-train=no, use=reference</code>) কেবল কারিগরি অনুরোধ প্রকাশ করে; এটি সব তৃতীয় পক্ষকে জোরপূর্বক নিয়ন্ত্রণ করার নিশ্চয়তা দেয় না।</p>

<h2>১০. বাহ্যিক লিংক</h2>
<p>GitHub, LinkedIn, Facebook, Instagram, Coursera, LDMT ও FSWO-এর নিজস্ব নীতিমালা ও শর্তাবলী প্রযোজ্য।</p>

<h2>১১. অনুমতির অনুরোধ</h2>
<p>কোনো মৌলিক লেখা বা ছবির ব্যবহারের লিখিত অনুমতির জন্য অনুগ্রহ করে <a href="/bn/#contact">যোগাযোগ সেকশনের</a> মাধ্যমে অনুরোধ পাঠান।</p>
"""
}

ACCESSIBILITY_HTML = {
    "en": """
<p class="legal-meta">Reference standard: WCAG 2.2 AA (target)</p>
<h2>1. Commitment</h2>
<p>This portfolio is designed to be usable across desktop, tablet, and mobile devices, supporting keyboard navigation, readable typography, and both light and dark themes.</p>
<h2>2. Implemented Features</h2>
<ul>
  <li>Semantic HTML5 landmarks (<code>header</code>, <code>nav</code>, <code>main</code>, <code>footer</code>) and skip-to-content links.</li>
  <li>Clear visible focus outlines for keyboard users across links, buttons, menus, accordions, and forms.</li>
  <li>Full <code>prefers-reduced-motion</code> support disabling scroll-driven pinning, parallax, marquee motion, and logo pulses.</li>
  <li>Descriptive alternative text for portraits, live captures, and official logos.</li>
  <li>Accessible ARIA states on mobile drawers, dropdowns, modals, and FAQ accordions.</li>
</ul>
<h2>3. Feedback &amp; Limitations</h2>
<p>If you encounter an accessibility barrier on any page, please report it via the <a href="/#contact">Contact page</a> so it can be investigated and improved.</p>
""",
    "de": """
<p class="legal-meta">Referenzstandard: WCAG 2.2 AA (Ziel)</p>
<h2>1. Anspruch</h2>
<p>Dieses Portfolio ist für Desktop, Tablet und Mobilgeräte mit Tastaturnavigation, klarer Typografie sowie Hell- und Dunkelmodus gestaltet.</p>
<h2>2. Umgesetzte Maßnahmen</h2>
<ul>
  <li>Semantische HTML5-Struktur und „Zum Inhalt springen“-Link.</li>
  <li>Deutlich sichtbare Fokusrahmen für die Tastaturbedienung.</li>
  <li>Unterstützung von <code>prefers-reduced-motion</code> zum Deaktivieren von Animationen und Pinning.</li>
  <li>Beschreibende Alt-Texte und ARIA-Zustände für Menüs, Dialoge und FAQ-Akkordeons.</li>
</ul>
<h2>3. Rückmeldung</h2>
<p>Bitte melden Sie Barrieren über die <a href="/de/#contact">Kontaktseite</a>.</p>
""",
    "bn": """
<p class="legal-meta">মানদণ্ড: WCAG 2.2 AA (লক্ষ্য)</p>
<h2>১. অঙ্গীকার</h2>
<p>এই পোর্টফোলিওটি ডেস্কটপ, ট্যাবলেট ও মোবাইলে কীবোর্ড নেভিগেশন, স্পষ্ট ফন্ট এবং লাইট/ডার্ক থিম সমর্থনসহ তৈরি করা হয়েছে।</p>
<h2>২. বাস্তবায়িত বৈশিষ্ট্যসমূহ</h2>
<ul>
  <li>সঠিক HTML5 ল্যান্ডমার্ক ও স্কিপ-টু-কনটেন্ট লিংক।</li>
  <li>কীবোর্ড ব্যবহারকারীদের জন্য স্পষ্ট ফোকাস আউটলাইন।</li>
  <li><code>prefers-reduced-motion</code> চালু থাকলে সব অ্যানিমেশন ও পিনিং বন্ধ হয়ে যায়।</li>
  <li>সব ছবি ও লোগোর জন্য বর্ণনামূলক Alt টেক্সট এবং FAQ/মেনুতে ARIA স্টেট।</li>
</ul>
<h2>৩. মতামত</h2>
<p>কোনো অ্যাক্সেসিবিলিটি সমস্যা চোখে পড়লে অনুগ্রহ করে <a href="/bn/#contact">যোগাযোগ পাতায়</a> জানান।</p>
"""
}
