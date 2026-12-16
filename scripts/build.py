"""Generates index.html, privacy-policy.html, terms-of-service.html in the project root.
Edit the CONFIG block, then run:  python3 scripts/build.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ================= CONFIG =================
LEGAL_NAME = "TOMAR PROTECTION SERVICES PRIVATE LIMITED"   # as per GST certificate
BRAND = "TISA Security"
SITE = "https://www.tisasecurity.com"                # replace with the Vercel/live URL later if needed
ADDR = "M B-37, Indralok Colony, Rawali Mahdood, SIDCUL, Haridwar, Uttarakhand, India – 249402"   # as per GST certificate
GSTIN = "05AAGCT8282Q1ZI"
EMAIL = "info@tisasecurity.com"
PH1, PH2 = "+91-9410905535", "+91-7451894592"
UPDATED = "16 December 2026"
REMOTE_LOGO = "https://www.tisasecurity.com/image/logo.png"
# ==========================================

def page(fname, title, body, desc):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND} – {LEGAL_NAME}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{BRAND} – {LEGAL_NAME}">
<meta property="og:description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
</head>
<body id="top">
<div class="topbar"><div class="container"><span>📞 <a href="tel:{PH1}">{PH1}</a> · <a href="tel:{PH2}">{PH2}</a></span><span>✉ <a href="mailto:{EMAIL}">{EMAIL}</a></span></div></div>
<header class="site"><div class="container">
<a class="brand" href="/"><img src="/assets/logo.png" data-remote="{REMOTE_LOGO}" alt="{BRAND} logo"><span class="logo-fallback">TPS</span><div><b>TOMAR PROTECTION</b><span>SERVICES PRIVATE LIMITED</span></div></a>
<button class="burger" aria-label="Menu">☰</button>
<nav class="main"><ul>
<li><a href="/">Home</a></li><li><a href="/#about">About</a></li><li><a href="/#services">Services</a></li>
<li><a href="/#clients">Clients</a></li><li><a href="/#contact">Contact</a></li><li><a class="cta" href="/#contact">Enquiry</a></li>
</ul></nav></div></header>
{body}
<footer class="site"><div class="container">
<div class="grid">
<div><h4>{BRAND}</h4><p><span class="legal-name">{LEGAL_NAME}</span></p><p style="margin-top:8px">Your Safety, Our Mission — Since 2016. PSARA-registered, ISO 9001:2015 certified security and facility management company.</p><p style="margin-top:10px">📍 {ADDR}</p><p style="margin-top:6px">GSTIN: {GSTIN}</p></div>
<div><h4>Quick Links</h4><ul><li><a href="/">Home</a></li><li><a href="/#about">About Us</a></li><li><a href="/#services">Services</a></li><li><a href="/#clients">Clients</a></li><li><a href="/#contact">Contact</a></li></ul></div>
<div><h4>Legal</h4><ul><li><a href="/privacy-policy.html">Privacy Policy</a></li><li><a href="/terms-of-service.html">Terms of Service</a></li></ul></div>
<div><h4>Contact</h4><ul><li>📞 <a href="tel:{PH1}">{PH1}</a></li><li>📞 <a href="tel:{PH2}">{PH2}</a></li><li>✉ <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>🌐 www.tisasecurity.com</li></ul></div>
</div>
<div class="legal-bar"><span>© <span class="year">2026</span> {LEGAL_NAME} All rights reserved.</span>
<nav><a href="/privacy-policy.html">Privacy Policy</a><a href="/terms-of-service.html">Terms of Service</a></nav></div>
</div></footer>
<script src="/js/main.js"></script>
</body></html>"""
    open(os.path.join(ROOT, fname), "w", encoding="utf-8").write(html)

def card(ico, h, s, p):
    return f'<div class="card"><div class="ico">{ico}</div><h3>{h}</h3><div class="sub">{s}</div><p>{p}</p></div>'

services = [("🛡️","On-site Security Guarding","Trained manpower","Disciplined, uniformed guards for offices, factories, societies and campuses."),
("🚓","Mobile Security Guarding","Patrol &amp; response","Vehicle patrols with rapid response to alarms and incidents across your sites."),
("📡","Remote Guarding","Tech-enabled","CCTV and sensor monitoring from our 24/7 command center."),
("🔥","Fire &amp; Safety Services","Protect people &amp; assets","Intelligent fire alarms, equipment and safety audits."),
("📋","Security Consultancy &amp; Risk Management","Risk management","Site surveys, threat assessments and tailored security plans."),
("💼","Payroll Management","Compliance made easy","Statutory-compliant payroll and manpower administration."),
("🧹","Housekeeping","Facility management","Professional housekeeping and integrated facility services."),
("🤝","Recruitment &amp; Placement","Hire right","Screened, verified manpower placement for your business."),
("🎓","Training","Skilled workforce","Guard, supervisor and fire-safety training programmes.")]

home = f"""
<section class="hero"><div class="container">
<span class="tag">SECURITY WITH SATISFACTION</span>
<h1>Trusted Security Partner</h1>
<p>Your Safety, Our Mission — Since 2016. Comprehensive protection solutions tailored to your needs, serving businesses and homes with excellence and reliability.</p>
<a class="btn" href="#contact">🛡 Get Started</a><a class="btn outline" href="#services">Our Services</a>
</div></section>
<section><div class="container grid g4">
{card("⚡","24/7 Rapid Response","Always alert","Our command center never sleeps.")}
{card("🔒","Advanced Security Systems","Technology-led","Modern surveillance and access-control solutions.")}
{card("🔥","Intelligent Fire Alarms","Early detection","Smart detection and response for fire safety.")}
{card("🏠","Smart Home Automation","Connected living","Security and automation for modern homes.")}
</div></section>
<section class="alt"><div class="container grid g3">
{card("🏅","A Decade of Experience","Solutions you can depend on","10+ years of affluent and diverse experience.")}
{card("🎓","Professionally Trained Manpower","Consistently trained guards","Discipline, integrity and protection in every post.")}
{card("🕑","24x7 Assistance &amp; 100% Satisfaction","Always here","Round-the-clock support for every client.")}
</div></section>
<section id="about"><div class="container about-wrap">
<img src="https://www.tisasecurity.com/img/gallery/98.jpeg" alt="{BRAND} guards in training" onerror="this.style.visibility='hidden'">
<div><div class="sec-title" style="text-align:left;margin-bottom:14px"><small>About Us</small><h2>Discipline • Integrity • Protection</h2></div>
<p>Established in 2016, <b>{LEGAL_NAME}</b> (operating as {BRAND}) is a PSARA-registered and ISO 9001:2015 certified security and facility management company based in Haridwar, Uttarakhand, serving clients across India.</p>
<ul class="ticks"><li>PSARA licensed &amp; ISO 9001:2015 certified</li><li>VIP protection, CCTV monitoring and access control</li><li>Best Security Agency – Uttarakhand Excellence Awards 2023</li></ul></div>
</div></section>
<div class="stats"><div class="container grid g4"><div><b>1000+</b>Corporate Clients</div><div><b>24/7</b>Command Center</div><div><b>1500+</b>Trained Guards</div><div><b>Pan India</b>Presence</div></div></div>
<section class="alt"><div class="container about-wrap">
<div><div class="sec-title" style="text-align:left;margin-bottom:14px"><small>Our Core Strengths</small><h2>Built on vigilance</h2></div>
<div class="bar"><div class="t"><span>Vigilance &amp; Response</span><span>98%</span></div><div class="track"><div class="fill" style="width:98%"></div></div></div>
<div class="bar"><div class="t"><span>Technology Integration</span><span>95%</span></div><div class="track"><div class="fill" style="width:95%"></div></div></div>
<div class="bar"><div class="t"><span>Client Satisfaction</span><span>97%</span></div><div class="track"><div class="fill" style="width:97%"></div></div></div></div>
<div class="quote">“Reliable, disciplined and always responsive. A dependable partner for our plant’s safety.”<cite>— R. Mehta, Industrialist</cite></div>
</div></section>
<section><div class="container"><div class="sec-title"><small>Recognition</small><h2>Awards &amp; Certificates</h2><p>Best Security Agency – Uttarakhand Excellence Awards 2023</p></div>
<div class="certs"><span>MSME</span><span>CAPSI</span><span>IAF</span><span>ISO 9001:2015</span><span>PSARA</span></div></div></section>
<section class="alt" id="services"><div class="container"><div class="sec-title"><small>What we do</small><h2>Our Services</h2><p>End-to-end security and facility solutions.</p></div>
<div class="grid g3">{''.join(card(*s) for s in services)}</div></div></section>
<section id="clients"><div class="container"><div class="sec-title"><small>Trusted by</small><h2>Our Clients</h2><p>1000+ corporate clients across industries — manufacturing, hospitality, education, residential societies and more.</p></div>
<div class="certs"><span>Manufacturing</span><span>Hospitality</span><span>Education</span><span>Residential</span><span>Retail</span><span>Healthcare</span></div></div></section>
<section class="alt" id="contact"><div class="container grid g2" style="grid-template-columns:1.3fr 1fr">
<div><h2 style="color:var(--maroon);margin-bottom:6px">Connect With Us</h2><p style="margin-bottom:16px">Send an enquiry and our team will get back to you.</p>
<form action="mailto:{EMAIL}" method="post" enctype="text/plain"><div class="row"><input name="name" required placeholder="Your name"><input name="email" required type="email" placeholder="Email"></div>
<div class="row"><input name="phone" placeholder="Phone"><select name="service">{''.join('<option>'+s[2 if False else 1]+'</option>' for s in services)}</select></div>
<textarea name="message" rows="5" placeholder="How can we help?"></textarea>
<label style="display:block;margin-bottom:14px;font-size:14px"><input type="checkbox" required style="width:auto;margin:0 8px 0 0">I agree to the <a href="/privacy-policy.html">Privacy Policy</a> and <a href="/terms-of-service.html">Terms of Service</a>.</label>
<button class="btn green" type="submit">Submit Enquiry</button></form></div>
<div class="info-box"><h3>Head Office</h3><p><b>{LEGAL_NAME}</b></p><p>📍 {ADDR}</p><p>📞 {PH1}<br>📞 {PH2}</p><p>✉ <a href="mailto:{EMAIL}">{EMAIL}</a></p><p>🌐 www.tisasecurity.com</p></div>
</div></section>"""
page("index.html", "Security Company in Haridwar, Uttarakhand", home,
     f"{BRAND} ({LEGAL_NAME}) – PSARA-registered, ISO 9001:2015 certified security and facility management company in Haridwar, Uttarakhand. Your Safety, Our Mission – Since 2016.")

# ---------- legal pages ----------
def legal(title, other, sections, intro):
    toc = "".join(f'<li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(sections, 1))
    body = "".join(f'<h2 id="s{i}">{i}. {h}</h2>{t}' for i, (h, t) in enumerate(sections, 1))
    return f"""<div class="page-hero"><div class="container"><div class="crumbs"><a href="/">Home</a> / {title}</div><h1>{title}</h1><p>Last updated: {UPDATED}</p></div></div>
<section><div class="container legal-wrap">
<aside class="toc"><h4>On this page</h4><ol>{toc}</ol><p style="margin-top:14px;font-size:13px">Also read: <a href="{other[0]}">{other[1]}</a></p></aside>
<article class="legal">{intro}{body}</article></div></section>"""

priv = [
("Who We Are", f"<p>This Privacy Policy explains how <b>{LEGAL_NAME}</b> (“{BRAND}”, “we”, “us”), registered at {ADDR}, collects, uses and protects personal information when you visit {SITE.replace('https://','')}, contact us, or use our security and facility management services.</p>"),
("Information We Collect", "<p>We may collect:</p><ul><li><b>Contact details</b> – name, email, phone number, company and address when you submit an enquiry or career application.</li><li><b>Service information</b> – site details, staffing and security requirements shared for quotations and contracts.</li><li><b>Recruitment data</b> – résumé, identity and address-verification documents and background-verification details of applicants and guards.</li><li><b>Technical data</b> – IP address, browser type, pages visited and cookies.</li><li><b>CCTV and access-control data</b> – images and entry logs captured at client premises where we provide monitoring services, under the client’s instructions.</li></ul>"),
("How We Use Your Information", "<ul><li>To respond to enquiries and provide quotations and services.</li><li>To perform contracts, billing, payroll and statutory compliance (including PSARA, EPF, ESI and labour laws).</li><li>To recruit, verify and deploy personnel.</li><li>To improve our website, security and customer experience.</li><li>To send service updates and, with your consent, marketing communications.</li><li>To communicate with you on messaging channels such as WhatsApp, only where you have contacted us or opted in.</li><li>To comply with legal obligations and protect our rights.</li></ul>"),
("Legal Basis and Consent", "<p>We process personal data with your consent, to perform a contract, to comply with applicable Indian law including the Digital Personal Data Protection Act, 2023 and the Information Technology Act, 2000, and for legitimate business purposes. You may withdraw consent at any time by writing to us.</p>"),
("Sharing of Information", "<p>We do not sell personal data. We may share it with:</p><ul><li>Clients, only to the extent needed for guard deployment and verification.</li><li>Verification agencies and government or regulatory authorities (e.g. PSARA licensing authority, police) as required by law.</li><li>Trusted service providers (hosting, email, messaging, payroll, analytics) bound by confidentiality obligations.</li><li>Professional advisers, or a successor in a merger or acquisition.</li></ul>"),
("Cookies", "<p>Our website may use cookies and similar technologies to remember preferences and analyse traffic. You can control cookies through your browser settings; disabling them may affect some features.</p>"),
("Data Security and Retention", "<p>We use reasonable administrative, technical and physical safeguards to protect information. No method of transmission or storage is completely secure. We keep data only as long as needed for the purposes above or as required by law, after which it is deleted or anonymised.</p>"),
("Your Rights", "<p>Subject to applicable law, you may request access to, correction or erasure of your personal data, withdraw consent, and nominate another person to exercise your rights. Contact us using the details below; we will respond within a reasonable time.</p>"),
("Third-Party Links and Embeds", "<p>Our site may contain links or embeds (such as social media posts or maps) from third parties. Their privacy practices are their own; please review their policies.</p>"),
("Children’s Privacy", "<p>Our website and services are not directed at children under 18, and we do not knowingly collect their personal data.</p>"),
("Changes to this Policy", "<p>We may update this policy from time to time. The “Last updated” date above shows the latest revision; continued use of the site means you accept the changes.</p>"),
("Contact Us", f"<p>For privacy questions or requests:<br><b>{LEGAL_NAME}</b><br>{ADDR}<br>Email: <a href='mailto:{EMAIL}'>{EMAIL}</a><br>Phone: {PH1}, {PH2}</p>"),
]
page("privacy-policy.html", "Privacy Policy",
     legal("Privacy Policy", ("/terms-of-service.html", "Terms of Service"), priv, "<p>Your privacy matters to us. Please read this policy carefully.</p>"),
     f"Privacy Policy of {BRAND} ({LEGAL_NAME}).")

terms = [
("Acceptance of Terms", f"<p>By accessing {SITE.replace('https://','')} or engaging <b>{LEGAL_NAME}</b> (“{BRAND}”, “we”, “us”), you agree to these Terms of Service. If you do not agree, please do not use the website or our services.</p>"),
("Our Services", "<p>We provide on-site, mobile and remote guarding, fire and safety services, security consultancy and risk management, housekeeping, training, recruitment and placement, and payroll management. Scope, deployment strength, duty hours, rates and duration are set out in a written service agreement or work order signed by both parties.</p>"),
("Website Use", "<p>You agree to use the website lawfully and not to: attempt unauthorised access; introduce malware; scrape or copy content for commercial use; submit false enquiries; or interfere with the site’s operation. Information on the website is general and may be changed without notice.</p>"),
("Quotations, Fees and Payment", "<ul><li>Quotations are valid for the period stated and are subject to site survey.</li><li>Invoices are raised as per the agreement and are payable within the agreed credit period.</li><li>Rates are exclusive of GST and applicable statutory levies unless stated; government-mandated wage revisions are billed to the client.</li><li>Delayed payments may attract interest and may lead to suspension of services after notice.</li></ul>"),
("Client Responsibilities", "<ul><li>Provide safe access, basic facilities and accurate site information to deployed personnel.</li><li>Not engage personnel for duties outside the agreed scope or for unlawful tasks.</li><li>Not directly hire our deployed staff during the contract and for a period after, except as agreed in writing.</li><li>Promptly report incidents, complaints or performance concerns.</li></ul>"),
("Our Responsibilities and Standard of Care", "<p>We will deploy trained, verified personnel and perform services with reasonable skill and care, in compliance with PSARA and applicable laws. Security services reduce risk but cannot guarantee that no loss, theft, damage or injury will occur.</p>"),
("Limitation of Liability", "<p>To the extent permitted by law, we are not liable for indirect or consequential losses, loss of profit or data. Our total liability for any claim is limited to the fees paid for the service in the month in which the claim arose, unless the agreement states otherwise. We are not liable for events beyond reasonable control (force majeure), including natural disasters, riots, strikes, government orders or acts of war.</p>"),
("Confidentiality", "<p>Each party shall keep confidential information received from the other secret and use it only for the purposes of the services, except where disclosure is required by law.</p>"),
("Intellectual Property", f"<p>The {LEGAL_NAME} name, logo, website content and materials are our property or used under licence. You may not reproduce or use them without our written permission.</p>"),
("Termination", "<p>Either party may terminate a service agreement by giving written notice as specified in it (typically 30 days). We may suspend or terminate immediately for non-payment, unsafe working conditions or unlawful instructions. Fees for services already rendered remain payable.</p>"),
("Third-Party Links", "<p>Links to third-party sites are provided for convenience; we are not responsible for their content or practices.</p>"),
("Governing Law and Disputes", "<p>These terms are governed by the laws of India. Disputes shall first be attempted to be resolved amicably, failing which they shall be subject to the exclusive jurisdiction of the courts at Haridwar, Uttarakhand.</p>"),
("Changes to Terms", "<p>We may revise these terms at any time by posting the updated version on this page. Continued use after changes constitutes acceptance. See also our <a href='/privacy-policy.html'>Privacy Policy</a>.</p>"),
("Contact Us", f"<p><b>{LEGAL_NAME}</b><br>{ADDR}<br>Email: <a href='mailto:{EMAIL}'>{EMAIL}</a><br>Phone: {PH1}, {PH2}</p>"),
]
page("terms-of-service.html", "Terms of Service",
     legal("Terms of Service", ("/privacy-policy.html", "Privacy Policy"), terms, "<p>Please read these terms before using our website or services.</p>"),
     f"Terms of Service of {BRAND} ({LEGAL_NAME}).")
print("built OK")
