# Page content. Tokens like {{EMAIL}} are replaced from config.py.
NOSSN = '<p class="warn"><strong>Please do not send Social Security numbers, tax documents, or bank details by email or through this form.</strong> Once we reply, we will give you a secure way to share documents.</p>'

HOME = """<section class="hero">
<h1>Tax preparation and bookkeeping for individuals and small businesses</h1>
<p class="lead">Main office in Burlington, Kentucky, serving Northern Kentucky, Greater Cincinnati (Ohio), and Southeastern Indiana. Federal, state, and city returns, plus bookkeeping in Xero or QuickBooks. Meet in person, virtually, or work with us entirely by phone and email.</p>
<a class="btn" href="tel:{{PHONE_TEL}}">Call {{PHONE}}</a><a class="btn alt" href="contact.html">Contact us</a><a class="btn alt" href="resources/what-to-bring.html">Free "What to Bring" checklist</a>
</section>
<h2>What we do</h2>
<div class="grid">
<div class="card"><h3>Individual tax returns</h3><p>W-2 workers, retirees, families, gig workers, and landlords. $359 total for simple returns ($299 plus a $60 e-file fee), including federal and state returns. City or local returns $50 each when required.</p></div>
<div class="card"><h3>Small business returns</h3><p>Small corporation returns from $599. We work from your books, or from your bank statements if you don't keep books.</p></div>
<div class="card"><h3>Bookkeeping</h3><p>Monthly or catch-up bookkeeping in Xero or QuickBooks, so tax time is easier.</p></div>
<div class="card"><h3>Records setup</h3><p>Starting out or starting over? We set up accounting records from scratch.</p></div>
<div class="card"><h3>Prior-year &amp; back tax returns</h3><p>Behind on filing? We prepare prior-year and back tax returns, including 2023, 2024, and earlier years, so you can catch up on unfiled returns. <a href="services.html#prior-year">Learn more</a>.</p></div>
</div>
<p><a href="services.html">See services and pricing</a>. Looking for a gift or want to prepay? See our <a href="gift-certificate.html">prepaid tax return certificate</a>.</p>
<h2>How it works</h2>
<ol><li><strong>Call, email, or use the contact form.</strong> Tell us what you need.</li><li><strong>Share documents securely.</strong> We'll send you a secure Intuit Link portal invite to upload them, or meet in person.</li><li><strong>Review and file.</strong> We go over your return with you before it's filed.</li></ol>
<h2>Why local matters</h2>
<p>If you live in Northern Kentucky and work in Cincinnati, or live in an Ohio city with its own income tax, your return can involve more than one state and city. We prepare the federal, state, and local pieces together so they match.</p>
"""

SERVICES = """<h1>Services and pricing</h1>
<p>Clear starting prices. We'll give you a quote before we begin work. Fees effective {{FEES_EFFECTIVE}}.</p>
<table><caption class="meta">Starting prices</caption>
<thead><tr><th scope="col">Service</th><th scope="col">Starting price</th><th scope="col">Notes</th></tr></thead>
<tbody>
<tr><td>Individual tax return</td><td>$359 total for a simple return ($299 + $60 e-file fee)</td><td>The $299 base includes your federal and state returns. Local (city, municipal, or occupational) returns are $50 each when required. Schedule C from $50; other business schedules cost extra.</td></tr>
<tr><td>Small corporation return</td><td>Starting at $599</td><td>Final fee depends on complexity and the condition of your records.</td></tr>
<tr><td>Bookkeeping (Xero or QuickBooks)</td><td>Quoted</td><td>Monthly, quarterly, or catch-up. No payroll services.</td></tr>
<tr><td>Returns from bank statements</td><td>Quoted</td><td>For individuals and businesses without formal books.</td></tr>
<tr><td>Accounting records setup from scratch</td><td>Quoted</td><td>Chart of accounts, bank feeds, and a simple routine.</td></tr>
</tbody></table>
<p>What can change your fee: multiple states or cities, self-employment or rental schedules, the number of forms, and the condition of your records. Fees are never based on the size of your refund.</p>
<h2>Individual tax returns</h2>
<p>For W-2 employees, retirees, families, students, gig and 1099 workers, landlords, and people who moved between states. We prepare federal, Kentucky, Ohio, Ohio school district, and city returns where required.</p>
<h2 id="prior-year">Prior-Year &amp; Back Tax Returns</h2>
<p>If you haven't filed for an earlier tax year, such as 2023, 2024, or an earlier year, PR Accounting and Tax can help you catch up. We prepare prior-year and back tax returns, including federal, Kentucky, Ohio, and local returns, for individuals and small businesses. To get started, call <a href="tel:{{PHONE_TEL}}">{{PHONE}}</a> or <a href="contact.html">use our contact page</a>, and we'll explain what documents are needed and give you a quote before we begin.</p>
<h2>Small business and corporation returns</h2>
<p>S corporations, C corporations, partnerships and multi-member LLCs, and sole proprietors. We can prepare the owner's personal return too, so the numbers line up.</p>
<h2>Bookkeeping</h2>
<p>Ongoing or catch-up bookkeeping in Xero or QuickBooks: bank reconciliations, categorization, and year-end reports ready for tax time.</p>
<h2>Tax returns from bank statements</h2>
<p>No books? We can build your income and expense figures from bank and credit card statements. <a href="blog/bank-statement-returns.html">How it works</a>.</p>
<h2>Accounting records set up from scratch</h2>
<p>New business, or records that need a fresh start? We set up your accounting file, chart of accounts, and bank feeds, and show you a simple routine.</p>
<h2>Ways to work with us</h2>
<ul><li><strong>In person</strong> by appointment at our main office in Burlington, Kentucky.</li><li><strong>Virtually</strong> by video or phone.</li><li><strong>By phone or email</strong>, with documents shared securely through Intuit Link.</li></ul>
<h2>What we don't do</h2>
<p>We don't represent clients before the IRS or state tax agencies. If you need representation, we'll suggest you contact a CPA, Enrolled Agent, or attorney.</p>
<p><a class="btn" href="contact.html">Request a quote</a></p>
<p class="meta">Prefer to prepay, or give a return as a gift? See the <a href="gift-certificate.html">Prepaid Simple Individual Tax Return Certificate</a>.</p>"""

ABOUT = """<h1>About {{FIRM}}</h1>
<p>{{FIRM}} is a small tax preparation and bookkeeping business based in Burlington, Kentucky, serving individuals and small businesses across Northern Kentucky, Greater Cincinnati, and Southeastern Indiana. We are {{LEGAL}}.</p>
<h2>Our preparer</h2>
<p><strong>Keith Daly</strong> holds a BS in Accounting and Economics from the University of Kentucky and completed an Information Systems curriculum at Northern Kentucky University. He ran an IT company for 17 years before focusing on tax preparation and small-business bookkeeping. Keith Daly or one of his associates will review your information and follow up with you personally.</p>
<p><strong>Credentials:</strong> Our preparer holds an IRS Preparer Tax Identification Number (PTIN), which the IRS requires of every paid tax return preparer. We are not CPAs, Enrolled Agents, or attorneys, and we are not registered with the Accountancy Board of Ohio. You can learn about preparer credentials at <a href="https://www.irs.gov/tax-professionals/choosing-a-tax-professional">IRS.gov: Choosing a tax professional</a>.</p>
<h2>Our promises</h2>
<ul><li>Keith Daly or one of his associates replies to your messages personally and promptly.</li><li>We explain your return in plain English.</li><li>We protect your information and use it only to prepare your return unless you give written consent.</li><li>We tell you our fee before we start.</li></ul>
<h2>Where we work</h2>
<p>Our main office is in Burlington, Kentucky, and we also serve clients across Northern Kentucky, Greater Cincinnati (Ohio), and Southeastern Indiana. Meetings are by appointment, and many clients work with us entirely by phone, email, or video.</p>
<p><a class="btn" href="contact.html">Get in touch</a></p>"""

CONTACT = """<h1>Contact us</h1>
<p>Call us at <a href="tel:{{PHONE_TEL}}">{{PHONE}}</a> or email <a href="mailto:{{EMAIL}}">{{EMAIL}}</a>. We offer in-person appointments at our main office in Burlington, Kentucky, virtual meetings, and phone-and-email-only service.</p>
""" + NOSSN + """
<form name="contact" method="POST" action="FORM_ACTION_PLACEHOLDER">
<input type="hidden" name="_subject" value="New website inquiry - PR Accounting and Tax">
<input type="hidden" name="_next" value="https://{{DOMAIN}}/thanks.html">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_template" value="table">
<p class="hp"><label for="_honey">Leave this field empty</label><input id="_honey" name="_honey" tabindex="-1" autocomplete="off"></p>
<div class="field"><label for="name">Name <span aria-hidden="true">*</span></label><input id="name" name="name" required autocomplete="name"></div>
<div class="field"><label for="email">Email <span aria-hidden="true">*</span></label><input id="email" name="email" type="email" required autocomplete="email"></div>
<div class="field"><label for="inquiry">Inquiry type <span aria-hidden="true">*</span></label>
<select id="inquiry" name="inquiry_type" required><option value="">Choose one</option><option>Individual return</option><option>Business return</option><option>Bookkeeping</option><option>Records setup</option><option>Tax question</option><option>Other</option></select></div>
<div class="field"><label for="message">Message <span aria-hidden="true">*</span></label><textarea id="message" name="message" rows="6" required aria-describedby="msghelp"></textarea>
<p id="msghelp" class="meta">Briefly describe what you need. No SSNs, account numbers, or tax documents, please.</p></div>
<p class="meta">Fields marked * are required. By submitting, you agree we may reply by email. See our <a href="privacy.html">Privacy Policy</a>.</p>
<button class="btn" type="submit">Send message</button>
</form>
<h2>Prefer your own email app?</h2>
<p><a class="btn alt" href="mailto:{{EMAIL}}?subject=Inquiry%20from%20website&amp;body=Name%3A%0AInquiry%20type%20(Individual%20return%2C%20Business%20return%2C%20Bookkeeping%2C%20Records%20setup%2C%20Tax%20question%2C%20Other)%3A%0AMessage%3A%0A%0A(Please%20do%20not%20include%20SSNs%20or%20tax%20documents.)">Email us directly</a></p>
<p class="review-inline">Already a client? If you'd like to share your experience, you can <a href="review.html">leave us a Google review</a>. Thank you.</p>
<h2>Service area</h2>
<p>Our main office is in Burlington, Kentucky. We also serve clients across Northern Kentucky, Greater Cincinnati (Ohio), and Southeastern Indiana, with virtual, phone, and email service for clients elsewhere. We do not publish a street address; in-person meetings are by appointment.</p>"""

FAQS = [
("What do I need to bring to my tax appointment?","See our <a href=\"resources/what-to-bring.html\">What to Bring checklist</a>. Start with last year's return, photo ID, all W-2s and 1099s, and records of any estimated payments. Please don't email SSNs or tax documents; we'll give you a secure way to share them."),
("How much does tax preparation cost?","Simple individual returns are $359 total ($299 plus a $60 e-file fee), including federal and state returns. Local (city, municipal, or occupational) returns are $50 each when required. Schedule C starts at $50; other business schedules cost extra. Small corporation returns start at $599. Bookkeeping and bank-statement returns are quoted. See <a href=\"services.html\">Services and pricing</a>. Fees are never based on your refund."),
("What credentials do you hold?","Our preparer holds an IRS Preparer Tax Identification Number (PTIN). We are not CPAs, Enrolled Agents, or attorneys, and we are not registered with the Accountancy Board of Ohio."),
("Do you prepare Ohio, Cincinnati, RITA, and school district returns?","Yes. We prepare Ohio state (IT 1040), school district (SD 100), and municipal returns, including Cincinnati and RITA returns, along with Kentucky returns."),
("Do I have to file a Cincinnati return if my employer withholds city tax?","Often not, if your only income is wages with Cincinnati tax fully withheld, according to the city's FAQs. Other income or a refund claim can change that. See <a href=\"blog/cincinnati-city-income-tax.html\">our city tax guide</a>."),
("I live in one city and work in another. Will I be taxed twice?","Usually your home city gives some credit for tax paid to your work city, but the credit may be partial. See <a href=\"blog/rita-cca-municipal-tax.html\">how municipal tax works</a>."),
("Can I do everything without coming in?","Yes. You can work with us by video, phone, or email, with documents shared securely. In-person appointments at our main office in Burlington, Kentucky are also available."),
("How do you keep my information secure?","We follow a written information security plan and use multi-factor authentication. We never ask for SSNs by email or text. See <a href=\"blog/protecting-documents-scams.html\">how we protect your documents</a>."),
("How long will my refund take?","The IRS says most e-filed refunds are issued in less than 21 days, but some take longer. We can't promise a refund amount or date. Track your federal refund at IRS.gov with \"Where's My Refund?\""),
("What if I get a letter from the IRS or the state after you file?","Contact us. We'll help you understand the letter and, if it relates to a return we prepared, review it with you. We don't represent clients before tax agencies; if you need representation, we'll suggest you contact a CPA, Enrolled Agent, or attorney."),
("Can you file my back taxes or prior-year returns?","Yes. We prepare prior-year and back tax returns, including 2023, 2024, and earlier years, so you can catch up on years you haven't filed. This includes federal, Kentucky, Ohio, and local returns for earlier years. Call <a href=\"tel:{{PHONE_TEL}}\">{{PHONE}}</a> or <a href=\"contact.html\">contact us</a> to get started."),
("Can you help if I haven't filed in several years?","Yes. We can prepare prior-year returns. Generally, you have three years to claim a refund, so it's worth starting soon."),
("Can you fix a mistake on a return someone else prepared?","Often, yes, by preparing an amended return. Bring the original return and the documents related to the error."),
("Do you work with S corporations, partnerships, and LLCs?","Yes. Small corporation returns start at $599, and we also prepare partnership and sole proprietor returns."),
("When are business returns due?","For calendar-year businesses, partnership and S corporation returns are generally due March 15, and C corporation returns April 15. See <a href=\"blog/2027-tax-deadlines.html\">key deadlines</a>."),
("Should my LLC elect S corporation status?","It depends on your profit and costs, including payroll. See <a href=\"blog/llc-vs-s-corporation.html\">LLC vs. S corporation</a>, and contact us to look at your numbers."),
("Do you offer bookkeeping?","Yes, in Xero or QuickBooks, including catch-up work and setting up records from scratch."),
("Can you prepare my return if I don't keep books?","Yes. We can prepare returns from your bank and credit card statements. See <a href=\"blog/bank-statement-returns.html\">how it works</a>."),
("What if I need an extension?","An extension gives more time to file, not to pay. See <a href=\"blog/extensions.html\">how extensions work</a>."),
("Do you serve Northern Kentucky and Cincinnati-area residents?","Yes. Our main office is in Burlington, Kentucky, and we serve clients across Northern Kentucky, Greater Cincinnati (Ohio), and Southeastern Indiana, including many who live in one state and work in the other."),
("How do I pay, and when is payment due?","We accept credit and debit cards, checks, and ACH or other electronic payments. Payment is due when your return is complete, before it is filed. We will give you your fee before we start."),
("Do you offer refund advances?","No. We do not offer refund advance loans."),
("How long should I keep my tax records?","Generally at least three years, and longer in some cases. We keep our client records for seven years. See <a href=\"blog/records-to-keep.html\">records to keep</a>."),
]
import re as _re
FAQ = "<h1>Frequently asked questions</h1><p>Answers are general information. Questions? <a href=\"contact.html\">Contact us</a>.</p>" + "".join(
    f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQS)
FAQ_SCHEMA = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":_re.sub("<[^>]+>","",a)}} for q,a in FAQS]}

CHECK = """<h2>Everyone</h2><ul class="checklist">
<li>&#9744; Last year's federal, state, and city returns (if we didn't prepare them)</li>
<li>&#9744; Photo ID for you and your spouse</li>
<li>&#9744; Social Security cards or ITIN letters for everyone on the return (show in person or share securely; never email)</li>
<li>&#9744; Bank routing and account numbers for direct deposit</li>
<li>&#9744; IRS Identity Protection PIN letter, if you have one</li>
<li>&#9744; Any letters from the IRS, Kentucky, Ohio, or a city</li></ul>
<h2>Income</h2><ul class="checklist">
<li>&#9744; W-2s from every job (include state and local boxes)</li>
<li>&#9744; 1099-NEC, 1099-K, 1099-MISC</li>
<li>&#9744; 1099-INT, 1099-DIV, 1099-B (brokerage)</li>
<li>&#9744; 1099-R (retirement) and SSA-1099 (Social Security)</li>
<li>&#9744; 1099-G (unemployment or state refunds)</li>
<li>&#9744; K-1s from partnerships, S corporations, or trusts</li>
<li>&#9744; Self-employment income and expenses, or bank statements</li>
<li>&#9744; Rental income and expenses</li></ul>
<h2>Deductions and credits</h2><ul class="checklist">
<li>&#9744; Form 1098 (mortgage interest) and property tax bills</li>
<li>&#9744; Charitable donation receipts</li>
<li>&#9744; Child care provider name, address, tax ID, and amount paid</li>
<li>&#9744; Form 1098-T and education expenses; Form 1099-Q for 529 withdrawals</li>
<li>&#9744; Form 1095-A (Marketplace health insurance)</li>
<li>&#9744; Car loan interest statement and VIN (new U.S.-assembled vehicle)</li>
<li>&#9744; Overtime and tip records</li>
<li>&#9744; Federal, state, and city estimated tax payments (dates and amounts)</li></ul>
<h2>Small business</h2><ul class="checklist">
<li>&#9744; Year-end profit and loss and balance sheet, or all bank and credit card statements</li>
<li>&#9744; Xero or QuickBooks access</li>
<li>&#9744; Payroll reports from your payroll provider</li>
<li>&#9744; 1099s you issued and W-9s you collected</li>
<li>&#9744; Assets bought or sold (dates and amounts)</li>
<li>&#9744; Loan statements</li>
<li>&#9744; Mileage log</li></ul>
<h2>Life changes this year?</h2><p>Moved, married, divorced, had a baby, started a business, or bought or sold a home? Tell us.</p>"""

PRINT = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>What to Bring checklist (printable) | {{FIRM}}</title>
<style>body{font-family:Arial,sans-serif;color:#000;max-width:48rem;margin:1rem auto;padding:0 1rem;font-size:11pt;line-height:1.35}h1{font-size:16pt;margin:0}h2{font-size:12pt;margin:.8rem 0 .2rem;border-bottom:1px solid #000}ul{list-style:none;padding:0;margin:0;columns:2}li{margin:.15rem 0;break-inside:avoid}.f{font-size:8.5pt;margin-top:1rem;border-top:1px solid #000;padding-top:.4rem}.noprint{margin:.5rem 0}@media print{.noprint{display:none}}mark{background:none;font-weight:bold}</style></head>
<body><main><h1>{{FIRM}}: What to Bring for Your Tax Appointment</h1><p>Tax year 2026 &middot; Phone: {{PHONE}} &middot; Email: {{EMAIL}}</p>
<p class="noprint"><button onclick="window.print()">Print this checklist</button> &middot; <a href="what-to-bring.html">Back to checklist page</a></p>
""" + CHECK.replace(' class="checklist"','') + """
<p><strong>Never email SSNs or tax documents.</strong> We'll give you a secure way to share them.</p>
<p class="f">{{FIRM}} is {{LEGAL}}, Main office in Burlington, Kentucky. Not a CPA firm. Not registered with the Accountancy Board of Ohio and not permitted to practice as a public accounting firm. Serving Northern Kentucky, Greater Cincinnati, and Southeastern Indiana clients. Preparer holds an IRS PTIN.</p></main></body></html>"""

RES = """<h1>Free resources</h1><ul class="postlist">
<li><a href="what-to-bring.html">What to Bring checklist</a> (web page) and <a href="what-to-bring-print.html">printable version</a></li>
<li><a href="../blog/2027-tax-deadlines.html">Key 2027 tax deadlines</a></li>
<li><a href="../local-taxes.html">Northern Kentucky &amp; Cincinnati Local Taxes guide</a></li>
<li><a href="../blog/starting-a-business.html">New business tax starter guide</a></li>
<li><a href="../blog/year-end-planning-small-business.html">Year-end tax planning checklist</a></li></ul>
"""

PRIVACY = """<h1>Privacy Policy</h1><p>Effective date: December 11, 2026</p>
<p>{{FIRM}} ({{LEGAL}}) respects your privacy. As a tax return preparer, we are a "financial institution" under the Gramm-Leach-Bliley Act (GLBA) and follow the FTC Privacy and Safeguards Rules. We are also bound by Internal Revenue Code sections 6713 and 7216, which restrict how tax preparers use and disclose tax return information.</p>
<h2>Information we collect</h2><ul><li>Information you give us: name, contact details, and the tax and financial documents you provide to have a return prepared or bookkeeping done.</li><li>Information from our website contact form: name, email, inquiry type, and message. Form submissions are delivered to us by FormSubmit, a third-party form service.</li><li>Basic technical data our website host may log (such as IP address and browser type) for security.</li></ul>
<h2>How we use it</h2><ul><li>To prepare your tax returns, provide bookkeeping, and respond to your questions.</li><li>To meet legal and recordkeeping requirements.</li><li>We do not use or disclose your tax return information for any other purpose, including marketing other services, without your signed written consent as required by Section 7216.</li></ul>
<h2>What we share</h2><p>We do not sell your information. We share it only as needed to provide our services (for example, e-filing with the IRS and state and local tax agencies, and service providers such as our tax software and secure file-sharing vendors who are required to protect it), as required by law, or with your written consent.</p>
<h2>How we protect it</h2><p>We maintain a written information security program with administrative, technical, and physical safeguards, including multi-factor authentication and secure document sharing (Intuit Link). Please do not send SSNs or tax documents by regular email or through our website form.</p>
<h2>Cookies and analytics</h2><p>This website does not use advertising cookies or analytics.</p>
<h2>Retention</h2><p>We keep records as long as required by law and our retention policy (generally seven years), then dispose of them securely.</p>
<h2>Your choices</h2><p>You may ask to review or correct the information we hold about you. Former clients receive the same protections as current clients.</p>
<h2>Contact</h2><p>Questions: <a href="mailto:{{EMAIL}}">{{EMAIL}}</a>.</p>"""

ACCESS = """<h1>Accessibility statement</h1>
<p>{{FIRM}} wants everyone to be able to use this website. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA.</p>
<h2>What we've done</h2><ul><li>Semantic headings and landmarks, and a "skip to main content" link.</li><li>Keyboard navigation with visible focus indicators.</li><li>Text and background colors that meet contrast requirements.</li><li>Form fields with visible labels.</li><li>Layouts that work on phones and when zoomed to 200%.</li><li>No auto-playing media.</li></ul>
<h2>Need help or found a problem?</h2><p>Email <a href="mailto:{{EMAIL}}">{{EMAIL}}</a> and tell us the page and the problem. We'll work with you to provide the information another way, and to fix the issue.</p>
<p>Last reviewed: December 2026.</p>"""

REVIEW = """<div class="review-page">
<section class="review-card review-standalone" id="review-link-pending" aria-labelledby="review-heading">
<p class="review-eyebrow">{{FIRM}}</p>
<h1 id="review-heading">Thank you for trusting us with your taxes</h1>
<p>If you worked with {{FIRM}}, we'd be grateful if you'd share a short Google review. Honest reviews from clients like you help local families and small businesses decide who to work with. It only takes a minute, and it's completely optional.</p>
<p class="review-actions"><a class="btn" id="review-link" href="{{REVIEW_HREF}}"{{REVIEW_ATTRS}}>Leave a Google review{{REVIEW_NEWTAB}}</a></p>
{{REVIEW_DRAFT_NOTE}}
<details class="review-hints"><summary>Not sure what to write? (optional)</summary>
<ul><li>How quickly we responded to your questions</li><li>Whether we explained your return clearly</li><li>How easy it was to share documents and get your return filed</li><li>What working with us was like overall</li></ul>
<p class="meta">Please leave out Social Security numbers, refund amounts, and other private tax details.</p></details>
<p class="review-alt">Have a concern or a suggestion? Please <a href="mailto:{{EMAIL}}?subject=Feedback%20for%20PR%20Accounting">email us directly</a> at {{EMAIL}}, or call <a href="tel:{{PHONE_TEL}}">{{PHONE}}</a>. We'd like to hear from you.</p>
</section>
</div>"""

CERT = """<h1>Prepaid Simple Individual Tax Return Certificate</h1>
<p class="lead">A prepaid certificate for one simple individual federal and state return, prepared by {{FIRM}}. Some people buy one for a family member, a student, or a first-time filer, and some buy one for themselves ahead of tax season.</p>
<aside class="note" id="entity-note"><p><strong>A quick note:</strong> Our LLC reinstatement with the Kentucky Secretary of State is in process. Certificates are sold by L &amp; L Sales and Service LLC, doing business as {{FIRM}}.</p></aside>
<h2>What the certificate covers</h2>
<ul><li>One <strong>simple individual return</strong>: federal and state, with e-file included ($299 base fee plus $60 e-file fee).</li>
<li>Simple means W-2 wages, interest, or Social Security income with the standard deduction, and no special schedules.</li>
<li>Local (city, municipal, or occupational) returns are $50 each when required, and a Schedule C starts at $50. These are not included and are paid separately if needed.</li>
<li>Returns with other schedules, multiple states, rental or investment income, or a business may cost more. We will tell you the fee before we begin any work, and you can apply the certificate's value toward it.</li></ul>
<p>The certificate does not expire. It is prepared by Keith Daly or one of his associates, and no particular refund amount or outcome is promised.</p>
<section class="order-box" aria-labelledby="order-heading">
<h2 id="order-heading">Order summary</h2>
<table class="order-table"><caption class="sr-only">Certificate order summary</caption>
<thead><tr><th scope="col">Item</th><th scope="col" class="amt">Amount</th></tr></thead>
<tbody>
<tr><td>Prepaid Simple Individual Tax Return Certificate</td><td class="amt">${{CERT_PRICE}}</td></tr>
<tr><td>Processing fee</td><td class="amt">${{CERT_FEE}}</td></tr>
</tbody>
<tfoot><tr><th scope="row">Total</th><td class="amt"><strong>${{CERT_TOTAL}}</strong></td></tr></tfoot></table>
<p class="meta"><strong>About the processing fee:</strong> A ${{CERT_FEE}} processing fee applies to every certificate purchase, whether you pay by credit card, debit card, or bank transfer (ACH).</p>
<p class="review-actions"><a class="btn" id="pay-link" href="{{CERT_PAY_HREF}}"{{CERT_PAY_ATTRS}}>Pay securely with QuickBooks</a><a class="btn alt" href="contact.html">Or request an invoice</a></p>
{{CERT_DRAFT_NOTE}}
<p class="meta">Payments are handled on a secure QuickBooks payment page. This website never sees or stores your card or bank account numbers. If you would rather not pay online, choose &quot;Or request an invoice&quot; and we will follow up.</p>
</section>
<h2>How it works</h2>
<ol><li><strong>Purchase the certificate</strong> using the button above, or request an invoice. We will email you a receipt and your certificate.</li>
<li><strong>Contact us when you are ready to file.</strong> The certificate holder reaches out by phone, email, or our contact form.</li>
<li><strong>Share documents securely.</strong> We will send a secure Intuit Link portal invite, or you can meet with us in person. Please never send documents by email.</li></ol>
<p class="warn"><strong>Please do not send Social Security numbers, tax documents, or bank details through this page, the contact form, or by email.</strong> We do not ask for them to purchase a certificate.</p>
<h2>Transfer and refund terms</h2>
<ul><li><strong>Transfers:</strong> A certificate may be given to or used by another person, such as a family member. Just let us know who will be using it when you contact us.</li>
<li><strong>Not used:</strong> If a certificate has not been used, you may ask for a refund of the amount paid. The processing fee is returned as well.</li>
<li><strong>Return outside the certificate's scope:</strong> If the return turns out to need more than a simple individual return, the certificate's value applies toward the fee we quote you, and you pay only the difference. If you decide not to proceed and no work has begun, you may ask for a refund.</li>
<li><strong>After work has begun:</strong> Once we have started preparing a return, the certificate cannot be refunded for that return.</li>
<li><strong>No expiration date.</strong> Prices and the scope of a simple return may change for future tax years, so please contact us before the return you want prepared.</li></ul>
<p>Questions before you buy? Call <a href="tel:{{PHONE_TEL}}">{{PHONE}}</a> or <a href="contact.html">contact us</a>. See also <a href="services.html">services and pricing</a>.</p>"""

PAGES = [
 dict(path="index.html", title="Tax Preparation & Bookkeeping | Northern Kentucky, Cincinnati area", desc="Tax preparation and bookkeeping for individuals and small businesses, based in Burlington, Kentucky, serving Northern Kentucky, Greater Cincinnati, and Southeastern Indiana. Call (859) 534-9693.", body=HOME),
 dict(path="services.html", title="Services & Pricing", desc="Simple individual returns $359 total ($299 + $60 e-file) incl. federal and state; local returns $50 each. Small corporation returns from $599. Bookkeeping in Xero or QuickBooks. Northern Kentucky, Cincinnati area.", body=SERVICES),
 dict(path="gift-certificate.html", title="Prepaid Tax Return Certificate", desc="Prepaid certificate for one simple individual federal and state tax return, prepared by PR Accounting and Tax in Burlington, Kentucky. No expiration date.", body=CERT),
 dict(path="about.html", title="About", desc="A small tax preparation and bookkeeping business based in Northern Kentucky and Cincinnati. PTIN holder.", body=ABOUT),
 dict(path="contact.html", title="Contact", desc="Email-first contact for tax preparation and bookkeeping in the Northern Kentucky, Cincinnati area.", body=CONTACT),
 dict(path="faq.html", title="FAQ", desc="Answers to common questions about tax preparation, pricing, city tax, and bookkeeping in the Northern Kentucky, Cincinnati area.", body=FAQ, schema=FAQ_SCHEMA),
 dict(path="resources/index.html", title="Free resources", desc="Free tax checklists and guides for Northern Kentucky and Cincinnati-area taxpayers.", body=RES),
 dict(path="resources/what-to-bring.html", title="What to Bring checklist", desc="Free checklist of documents to bring to your tax appointment.", body='<h1>What to Bring: tax appointment checklist</h1><p>For 2026 tax returns. <a class="btn alt noprint" href="what-to-bring-print.html">Printable version</a></p>' + NOSSN + CHECK),
 dict(path="resources/what-to-bring-print.html", raw=True, title="", desc="", body=PRINT),
 dict(path="thanks.html", title="Thank you", desc="Message received.", body='''<h1>Thank you</h1><p>We received your message and Keith Daly or one of his associates will reply by email or phone as soon as possible. Please don\'t send SSNs or tax documents by email.</p><p><a href="index.html">Back to home</a></p>
<section class="review-card" id="review-link-pending" aria-labelledby="review-heading">
<h2 id="review-heading">Would you share a quick review?</h2>
<p>If you recently had a return prepared or worked with {{FIRM}}, a short Google review helps other families and small businesses in Northern Kentucky and the Cincinnati area find us. A sentence or two is plenty, and it&#8217;s completely optional.</p>
<p class="review-actions"><a class="btn" id="review-link" href="{{REVIEW_HREF}}"{{REVIEW_ATTRS}}>Leave a Google review{{REVIEW_NEWTAB}}</a></p>
{{REVIEW_DRAFT_NOTE}}
<p class="review-alt">Is there anything we could have done better? Please <a href="mailto:{{EMAIL}}?subject=Feedback%20for%20PR%20Accounting">email us directly</a>. We read every message and appreciate hearing from you.</p>
</section>'''),
 dict(path="review.html", title="Leave a Review", desc="Share your experience with PR Accounting and Tax, a tax preparation and bookkeeping business serving Northern Kentucky and the Cincinnati area.", body=REVIEW),
 dict(path="privacy.html", title="Privacy Policy", desc="How we collect, use, and protect your information.", body=PRIVACY),
 dict(path="accessibility.html", title="Accessibility", desc="Our commitment to WCAG 2.1 AA accessibility.", body=ACCESS),
]

LOCAL = """<h1>Northern Kentucky &amp; Cincinnati Local Taxes</h1>
<p>Living on one side of the river and working on the other can mean returns for two states and one or more cities. Here's an overview; details change, so confirm current rules.</p>
<h2>Kentucky occupational license taxes</h2><p>Many Northern Kentucky cities and counties, including in Boone, Kenton, and Campbell counties, levy occupational license taxes on wages and business net profits earned there.</p>
<h2>Kentucky&ndash;Ohio reciprocity</h2><p>Kentucky residents who earn wages in Ohio generally pay state income tax on those wages to Kentucky, not Ohio. <a href="blog/kentucky-resident-working-cincinnati.html">Read more</a>.</p>
<h2>Cincinnati city income tax</h2><p>Cincinnati taxes wages earned in the city, including those of Kentucky commuters, at 1.8%. <a href="blog/cincinnati-city-income-tax.html">Our guide</a>.</p>
<h2>RITA and other Ohio municipal returns</h2><p><a href="blog/rita-cca-municipal-tax.html">How Ohio municipal tax collection works</a>.</p>
<h2>Ohio school district income tax</h2><p>For Ohio residents of taxing districts. <a href="blog/ohio-school-district-income-tax.html">Does your district have one?</a></p>
<p><a class="btn" href="contact.html">Ask about your local taxes</a></p>"""

AREAS = """<h1>Areas served: Northern Kentucky &amp; the Cincinnati area</h1>
<p>Our main office is in Burlington, Kentucky. We serve individuals and small businesses in person by appointment, and virtually, by phone, or by email across Northern Kentucky, Greater Cincinnati (Ohio), and Southeastern Indiana.</p>
<h2>Northern Kentucky</h2><ul><li><strong>Burlington</strong> (main office; by appointment)</li><li>Florence</li><li>Union</li><li>Hebron</li><li>Covington</li><li>Erlanger</li><li>Independence</li><li>Fort Mitchell</li></ul>
<h2>Cincinnati area (Ohio)</h2><ul><li>Cincinnati</li><li>West Chester</li><li>Mason</li><li>Blue Ash</li><li>Norwood</li></ul>
<h2>Southeastern Indiana</h2><p>We serve Southeastern Indiana clients virtually, by phone, and by email, and in person by appointment.</p>
<p>Each area can have its own local tax rules. See <a href="local-taxes.html">Northern Kentucky &amp; Cincinnati Local Taxes</a>.</p>
"""

PAGES += [
 dict(path="local-taxes.html", title="Northern Kentucky & Cincinnati Local Taxes", desc="Kentucky occupational license tax, KY-OH reciprocity, Cincinnati city tax, RITA, and Ohio school district tax explained. Northern Kentucky, Cincinnati area.", body=LOCAL),
 dict(path="areas-served.html", title="Areas Served: Northern Kentucky & Cincinnati Area", desc="Serving Burlington, Florence, Union, Hebron, Covington, and the Cincinnati area. In person, virtual, and email.", body=AREAS),
]
