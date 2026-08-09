#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '.')
from build import assemble
from gen_part2 import head, LEGAL_SERVICE_JSONLD

ICON_CLOCK_SM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/></svg>'
ICON_CAL_SM = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
ICON_BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12H4M10 6l-6 6 6 6"/></svg>'

def article_jsonld(title, description, slug, date_pub):
    return '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "''' + title.replace('"', '\\"') + '''",
  "description": "''' + description.replace('"', '\\"') + '''",
  "url": "https://kesharilawfirm.com/''' + slug + '''",
  "datePublished": "''' + date_pub + '''",
  "author": { "@type": "Organization", "name": "Keshari Law Firm" },
  "publisher": { "@type": "Organization", "name": "Keshari Law Firm", "logo": { "@type": "ImageObject", "url": "https://kesharilawfirm.com/assets/og-image.jpg" } },
  "mainEntityOfPage": "https://kesharilawfirm.com/''' + slug + '''"
}
</script>'''

def render_article(slug, category, title, description, date_pub, date_display, read_time, lede, body_sections, cta_note):
    """body_sections: list of (heading_or_None, html_content) tuples"""
    sections_html = ""
    for heading, content in body_sections:
        if heading:
            sections_html += "        <h2>" + heading + "</h2>\n"
        sections_html += content + "\n"

    main_html = '''
  <div class="article-header">
    <div class="container">
      <span class="tag">''' + category + '''</span>
      <h1>''' + title + '''</h1>
      <div class="article-meta">
        <span>''' + ICON_CAL_SM + date_display + '''</span>
        <span>''' + ICON_CLOCK_SM + read_time + ''' read</span>
      </div>
      <p class="article-lede">''' + lede + '''</p>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <a href="insights.html" class="back-link">''' + ICON_BACK + '''Back to Insights</a>
      <div class="article-body policy-content">
''' + sections_html + '''
      </div>

      <div class="article-cta">
        <h3>Discuss Your Situation With Us</h3>
        <p>''' + cta_note + '''</p>
        <a href="contact.html" class="btn btn--gold">Request a Consultation</a>
      </div>

      <div class="article-disclaimer">
        <p><strong>Disclaimer:</strong> This article provides general information about Indian law for educational purposes and does not constitute legal advice. Laws and procedures can change, and outcomes depend on the specific facts of each matter. For guidance on your situation, please consult Keshari Law Firm or another qualified advocate directly.</p>
      </div>
    </div>
  </section>
'''

    with open(slug, 'w') as f:
        f.write(assemble(
            "insights.html",  # keep Insights highlighted in nav for article pages
            head(title + " | Keshari Law Firm", description, slug) + "\n" + article_jsonld(title, description, slug, date_pub),
            main_html
        ))
    print(slug, "written")


# ============================================================ ARTICLE 1 ====
render_article(
    slug="child-custody-india-guide.html",
    category="Family Law",
    title="Child Custody in India: What Parents Should Know",
    description="A general guide to how child custody works in India — the types of custody, how courts decide, and what the process typically looks like.",
    date_pub="2026-03-10",
    date_display="March 2026",
    read_time="7 min",
    lede="Custody disputes are among the most emotionally difficult legal matters a family can face. Here is a general overview of how Indian courts approach these decisions.",
    body_sections=[
        (None, "        <p>When parents separate or divorce, deciding where a child will live and who will make decisions on their behalf is rarely simple. Indian custody law is built around a single guiding principle: the welfare of the child comes before the preferences of either parent. Understanding how that principle plays out in practice can make a difficult process feel less unpredictable.</p>"),

        ("Which Law Applies", "        <p>Custody matters in India are generally governed by the personal law applicable to the family's religion, alongside the secular Guardians and Wards Act, 1890, which courts frequently apply regardless of religion when appointing or regulating a guardian. For Hindus, Buddhists, Jains, and Sikhs, the Hindu Minority and Guardianship Act, 1956 applies alongside personal law principles under the Hindu Marriage Act where divorce proceedings are involved. Muslim, Christian, and Parsi families have their own applicable personal law frameworks. In practice, most contested custody matters are decided with reference to the Guardians and Wards Act's welfare-of-the-child standard, whichever personal law also applies.</p>"),

        ("Types of Custody", '''        <ul>
          <li><strong>Physical custody:</strong> which parent the child primarily lives with day to day.</li>
          <li><strong>Legal custody:</strong> the right to make major decisions about the child&rsquo;s education, health, and upbringing.</li>
          <li><strong>Sole custody:</strong> one parent holds primary physical and/or legal custody, often with visitation rights for the other.</li>
          <li><strong>Joint custody:</strong> both parents share physical and/or legal custody, an arrangement Indian courts are increasingly willing to consider where it serves the child&rsquo;s interests.</li>
          <li><strong>Interim custody:</strong> a temporary arrangement ordered while the main case is pending.</li>
        </ul>'''),

        ("How Courts Decide: The &ldquo;Welfare of the Child&rdquo; Standard", '''        <p>Courts do not start from an assumption that either parent is automatically entitled to custody. Instead, they weigh a range of factors, including:</p>
        <ul>
          <li>The child&rsquo;s age &mdash; very young children are often placed with the mother, though this is a consideration rather than an absolute rule, and courts increasingly look past it where the facts warrant.</li>
          <li>Each parent&rsquo;s ability to provide a stable home, financially and emotionally.</li>
          <li>The child&rsquo;s own wishes, given appropriate weight as the child grows older &mdash; courts will often speak with an older child directly, sometimes in chambers.</li>
          <li>Each parent&rsquo;s conduct, including any history of neglect, abuse, or instability.</li>
          <li>Continuity &mdash; courts are often reluctant to disrupt a child&rsquo;s existing school, home, and social environment without good reason.</li>
          <li>The willingness of each parent to support the child&rsquo;s relationship with the other parent.</li>
        </ul>'''),

        ("The Process, Broadly", '''        <p>A custody matter is typically initiated through a petition filed before the family court with jurisdiction, often alongside or following divorce or maintenance proceedings. Courts frequently encourage mediation before or during litigation, recognising that negotiated arrangements tend to hold up better over time than imposed ones. Where mediation does not resolve things, the matter proceeds through evidence and hearings, and the court issues a custody order that can address physical custody, visitation schedule, and decision-making authority.</p>
        <p>Custody orders are not necessarily final. Where circumstances materially change &mdash; a relocation, a change in either parent&rsquo;s situation, or evidence of harm &mdash; a party can approach the court to modify the existing arrangement.</p>'''),

        ("Practical Steps for Parents", '''        <ul>
          <li>Keep records of your involvement in the child&rsquo;s life &mdash; school events, medical appointments, daily care.</li>
          <li>Avoid involving the child directly in the dispute or speaking negatively about the other parent in front of them; courts take note of this.</li>
          <li>Consider mediation early &mdash; it is often faster, less adversarial, and gives both parents more control over the outcome than litigation.</li>
          <li>Keep communication with the other parent in writing where the relationship is strained, so there is a clear record if needed later.</li>
        </ul>'''),
    ],
    cta_note="Every family&rsquo;s circumstances are different, and custody matters are rarely one-size-fits-all. If you&rsquo;re navigating a custody question, we&rsquo;re glad to talk through your specific situation."
)


# ============================================================ ARTICLE 2 ====
render_article(
    slug="fir-arrest-rights-guide.html",
    category="Criminal Law",
    title="Arrested or Named in an FIR? Understanding Your Basic Rights",
    description="A general guide to your rights if you are arrested or named in an FIR in India, including bail basics and practical first steps.",
    date_pub="2026-04-02",
    date_display="April 2026",
    read_time="8 min",
    lede="Being arrested or finding yourself named in a First Information Report is frightening, and decisions made in the first few hours often matter most. Here is what to know.",
    body_sections=[
        (None, "        <p>An FIR, or First Information Report, is the document police prepare when they receive information about the commission of a cognisable offence &mdash; one serious enough that police can investigate and arrest without prior court permission. Being named in an FIR does not mean you have been convicted of anything; it means an investigation has begun. What happens next depends heavily on how the first hours and days are handled.</p>"),

        ("Your Rights at the Time of Arrest", '''        <ul>
          <li><strong>Right to know the grounds of arrest.</strong> Police are required to inform you of the reasons for your arrest.</li>
          <li><strong>Right to inform someone.</strong> You are entitled to have a friend, relative, or other person of your choice informed of your arrest and where you are being held.</li>
          <li><strong>Right to legal counsel.</strong> You have the right to consult an advocate of your choice, and to have your lawyer present during interrogation.</li>
          <li><strong>Right to be produced before a magistrate.</strong> You must be brought before a magistrate within 24 hours of arrest, excluding travel time, and cannot be held in custody beyond that without judicial authorisation.</li>
          <li><strong>Right to a medical examination.</strong> You can request a medical examination at the time of arrest, which can be important evidence if there are concerns about treatment in custody.</li>
        </ul>
        <p>India&rsquo;s criminal procedure framework was substantially re-codified in 2024 with the Bharatiya Nyaya Sanhita (replacing the Indian Penal Code) and the Bharatiya Nagarik Suraksha Sanhita (replacing the Code of Criminal Procedure). The core protections above continue under the new framework, though provision numbers have changed &mdash; another reason to have counsel confirm the current, applicable provisions for your specific matter.</p>'''),

        ("Bailable vs. Non-Bailable Offences", '''        <p>Offences are classified as bailable or non-bailable, and this classification significantly affects how quickly bail can be obtained:</p>
        <ul>
          <li><strong>Bailable offences</strong> generally carry a right to bail &mdash; the police or court is expected to grant it as a matter of course, subject to conditions.</li>
          <li><strong>Non-bailable offences</strong> do not carry an automatic right to bail; it is granted at the court&rsquo;s discretion, after considering factors like the severity of the alleged offence, flight risk, and possibility of tampering with evidence or witnesses.</li>
        </ul>
        <p>Where there is reasonable apprehension of arrest before it happens, a person can apply for <strong>anticipatory bail</strong>, a pre-arrest protection that, if granted, generally means the person will be released on bail if arrested for the offence in question. This is a time-sensitive remedy and is best pursued as soon as the risk of arrest becomes apparent.</p>'''),

        ("What To Do in the First Few Hours", '''        <ul>
          <li>Stay calm and avoid resisting arrest, even if you believe it is unjustified &mdash; that is a matter to contest through legal process, not at the scene.</li>
          <li>Ask for the grounds of arrest in writing if not already provided.</li>
          <li>Contact an advocate immediately, or ask that one be contacted on your behalf.</li>
          <li>Avoid signing any document or statement you do not fully understand &mdash; you are entitled to have it explained, and to have your advocate review it.</li>
          <li>Note the time and circumstances of the arrest and the names of the officers involved, if possible.</li>
        </ul>'''),

        ("If You Are Named in an FIR But Not Arrested", '''        <p>Being named in an FIR without an immediate arrest is common, particularly for less serious offences or where investigation is ongoing. Depending on the situation, an advocate may advise applying for anticipatory bail, cooperating with the investigation while preserving your rights, or, in appropriate cases, challenging the FIR itself before the High Court where it discloses no genuine offence or amounts to an abuse of process. Each of these is a significant strategic decision that benefits from early legal input, rather than something to navigate alone.</p>'''),
    ],
    cta_note="If you or someone close to you has been arrested or named in an FIR, time matters. Reach out as early as possible so we can advise on the right next step."
)


# ============================================================ ARTICLE 3 ====
render_article(
    slug="property-registration-odisha-guide.html",
    category="Property Law",
    title="Property Registration in Odisha: A Step-by-Step Overview",
    description="A general walkthrough of how property registration works in Odisha, from title verification through to post-registration mutation.",
    date_pub="2026-05-14",
    date_display="May 2026",
    read_time="7 min",
    lede="Buying or transferring property is one of the largest financial decisions most people make. Here is a general overview of what the registration process in Odisha typically involves.",
    body_sections=[
        (None, "        <p>Under the Registration Act, 1908, most property transactions above a certain value must be registered to be legally valid &mdash; an unregistered sale deed generally cannot transfer clear legal title, no matter how much has been paid. In Odisha, registration is handled through the office of the Sub-Registrar with jurisdiction over the property&rsquo;s location, under the Inspector General of Registration, Odisha. Here is what the process generally involves.</p>"),

        ("1. Title and Encumbrance Verification", '''        <p>Before anything else, the property&rsquo;s title should be verified &mdash; confirming the seller genuinely owns what they are selling, and that the property is free of undisclosed loans, disputes, or claims. This typically involves reviewing the chain of ownership documents and obtaining an Encumbrance Certificate, which shows registered transactions against the property over a chosen period. It is generally advisable to check encumbrance history covering a substantial period, often 12 to 30 years, rather than only the most recent transaction.</p>'''),

        ("2. Determining Stamp Duty and Registration Fee", '''        <p>Stamp duty is calculated as a percentage of the property&rsquo;s value &mdash; either the transaction value or the government-notified circle rate for the area, whichever is higher &mdash; and is payable before registration. Registration fee is charged separately, typically as a smaller percentage of the value. Rates and any applicable rebates (some states offer reduced stamp duty for property registered solely in a woman&rsquo;s name, for instance) are revised periodically, so it is worth confirming the current applicable rate before budgeting for a transaction.</p>'''),

        ("3. Drafting the Sale Deed", '''        <p>The sale deed is the core legal document recording the transaction &mdash; the parties, the property description, the sale consideration, and the terms of transfer. Because this document defines what has legally been agreed, careful drafting matters: vague property descriptions or missing terms are a common source of later disputes.</p>'''),

        ("4. Registration at the Sub-Registrar&rsquo;s Office", '''        <ul>
          <li>Stamp duty and registration fee are paid, typically online in advance in Odisha&rsquo;s current system.</li>
          <li>An appointment is scheduled at the Sub-Registrar office with jurisdiction over the property.</li>
          <li>Both parties (or their authorised representatives) and two witnesses attend in person, with identity documents, PAN, photographs, and the property documents.</li>
          <li>Biometric verification and photographs are captured as part of the registration process.</li>
          <li>Once registration is complete, the registered deed is issued &mdash; this, not the earlier draft or agreement to sell, is the document that legally evidences the transfer.</li>
        </ul>'''),

        ("5. Mutation &mdash; The Step People Often Forget", '''        <p>Registration transfers legal title, but it does not automatically update local revenue or municipal records to reflect the new owner. That separate step, called mutation, should be completed afterward with the relevant tehsil or municipal office. Mutation matters for property tax records, future transactions, and in some cases for establishing possession. Buyers sometimes assume registration alone is sufficient and skip this step, which can create complications later.</p>'''),

        ("Common Issues Worth Watching For", '''        <ul>
          <li>Unclear or disputed inheritance where the seller is one of several legal heirs.</li>
          <li>Earlier unregistered transactions in the chain of title.</li>
          <li>Discrepancies between physical boundaries and recorded survey/plot details.</li>
          <li>Outstanding loans or encumbrances not disclosed by the seller.</li>
        </ul>
        <p>Given the sums involved and the difficulty of unwinding a completed transaction, a legal review of title documents before signing anything &mdash; including any advance or token payment &mdash; is generally a worthwhile step, not an optional formality.</p>'''),
    ],
    cta_note="If you&rsquo;re buying, selling, or inheriting property in Odisha, we can review the documents and walk you through what to check before you commit."
)


# ============================================================ ARTICLE 4 ====
render_article(
    slug="starting-business-india-legal-guide.html",
    category="Corporate &amp; Business Law",
    title="Starting a Business in India: Key Legal Steps Before You Begin",
    description="A general guide to choosing a business structure, registration essentials, and the foundational legal documents new businesses in India should have in place.",
    date_pub="2026-06-08",
    date_display="June 2026",
    read_time="8 min",
    lede="Most early-stage founders focus on the product and the market — understandably. But a handful of legal decisions made early are difficult and expensive to unwind later.",
    body_sections=[
        (None, "        <p>Choosing the right business structure, registering correctly, and putting basic agreements in writing rarely feels urgent when a business is just starting out. But these foundations shape how much liability you carry personally, how easily you can raise money or bring on partners, and how disputes get resolved if something goes wrong later. Here is a general overview of what to consider.</p>"),

        ("Choosing a Business Structure", '''        <ul>
          <li><strong>Sole Proprietorship:</strong> simplest to set up, minimal compliance, but no separation between personal and business liability &mdash; the owner is personally on the hook for business debts.</li>
          <li><strong>Partnership</strong> (under the Indian Partnership Act, 1932): straightforward for two or more founders, but partners generally carry personal liability, and disputes between partners without a clear agreement can be difficult to resolve.</li>
          <li><strong>Limited Liability Partnership</strong> (under the LLP Act, 2008): combines partnership flexibility with limited liability protection, a popular middle ground for professional and services businesses.</li>
          <li><strong>Private Limited Company</strong> (under the Companies Act, 2013): a separate legal entity with limited liability for shareholders, generally the preferred structure for businesses planning to raise outside investment, but with more compliance obligations.</li>
          <li><strong>One Person Company:</strong> allows a single founder to get company-structure benefits, including limited liability, without needing a co-founder.</li>
        </ul>
        <p>The right choice depends on factors like how many founders are involved, whether you plan to raise investment, your risk tolerance for personal liability, and how much ongoing compliance you can realistically manage.</p>'''),

        ("Registration Essentials", '''        <ul>
          <li><strong>PAN and TAN</strong> for the business entity.</li>
          <li><strong>GST registration</strong> where turnover crosses the applicable threshold, or where the business makes inter-state supplies regardless of turnover.</li>
          <li><strong>Shops and Establishment registration</strong> under the applicable state law &mdash; a general requirement for most commercial establishments.</li>
          <li><strong>Udyam (MSME) registration</strong> &mdash; optional but often beneficial, unlocking certain government schemes, easier credit access, and payment protections against delayed payments from larger buyers.</li>
          <li>Sector-specific licences or registrations, where relevant to the particular business.</li>
        </ul>'''),

        ("Foundational Documents Worth Having Early", '''        <ul>
          <li><strong>Founders&rsquo; agreement</strong> (for partnerships, LLPs, and companies with multiple founders) &mdash; covering equity split, roles, vesting, and what happens if a founder exits. This is one of the most commonly skipped documents, and one of the most regretted omissions when a dispute later arises.</li>
          <li><strong>Constitutional documents</strong> &mdash; a partnership deed, LLP agreement, or Memorandum and Articles of Association for a company, setting out how the entity is governed.</li>
          <li><strong>Standard vendor and customer contracts</strong> &mdash; even simple, reusable templates are better than informal understandings once real money is changing hands.</li>
          <li><strong>Non-disclosure agreements</strong> for early conversations with potential partners, investors, or contractors.</li>
        </ul>'''),

        ("Ongoing Compliance to Plan For", '''        <p>Depending on the structure chosen, ongoing obligations typically include periodic GST returns, income tax filings, and &mdash; for LLPs and companies &mdash; annual filings with the Registrar of Companies. Missing these is a common, avoidable source of penalties for early-stage businesses that are otherwise doing well operationally.</p>'''),

        ("Common Early Mistakes", '''        <ul>
          <li>Operating for months on a verbal understanding between co-founders, with nothing in writing.</li>
          <li>Choosing a structure based on what is fastest to set up, rather than what suits the business&rsquo;s actual plans.</li>
          <li>Using informal purchase orders or emails instead of proper contracts with early vendors or clients.</li>
          <li>Delaying registration and compliance until it becomes a problem, rather than building it in from the start.</li>
        </ul>'''),
    ],
    cta_note="Whether you&rsquo;re choosing a structure, drafting a founders&rsquo; agreement, or reviewing a contract before you sign it, we&rsquo;re happy to help you get the foundation right."
)


# ============================================================ ARTICLE 5 ====
render_article(
    slug="employee-rights-termination-guide.html",
    category="Labour &amp; Employment Law",
    title="Employee Rights During Termination: A General Guide",
    description="A general overview of employee rights around notice, dues, and remedies for wrongful termination under Indian labour law.",
    date_pub="2026-06-25",
    date_display="June 2026",
    read_time="7 min",
    lede="Losing a job is stressful enough without also being uncertain about what you're legally owed. Here is a general overview of how Indian law approaches termination.",
    body_sections=[
        (None, "        <p>Employment termination in India is governed by a mix of the employment contract, applicable state Shops and Establishment legislation, and &mdash; for eligible employees &mdash; the Industrial Disputes Act, 1947. Which protections apply can depend significantly on how the employee's role is classified, so this is genuinely an area where the specifics of your situation matter.</p>"),

        ("&ldquo;Workman&rdquo; vs. Other Employees", '''        <p>The Industrial Disputes Act draws a distinction between a &ldquo;workman&rdquo; &mdash; broadly, employees engaged in manual, technical, clerical, or supervisory work below a certain pay/authority threshold &mdash; and other employees, such as those in purely managerial or administrative roles. Workmen have access to specific statutory protections around retrenchment that other employees generally do not, who instead rely more heavily on the terms of their individual employment contract and general contract law.</p>'''),

        ("Notice Period", '''        <p>Notice requirements typically come from the employment contract itself, read alongside the applicable state Shops and Establishment Act or, for eligible workmen in industrial establishments, the Industrial Employment (Standing Orders) Act. Where a contract specifies a notice period or pay in lieu of notice, that term is generally enforceable in both directions &mdash; by the employer and the employee.</p>'''),

        ("Retrenchment vs. Termination for Cause vs. Resignation", '''        <ul>
          <li><strong>Retrenchment</strong> generally refers to termination for reasons unrelated to misconduct &mdash; redundancy, restructuring, or business reasons. For eligible workmen with at least one year of continuous service, this typically triggers specific procedural requirements (such as notice or pay in lieu, and retrenchment compensation) under the Industrial Disputes Act.</li>
          <li><strong>Termination for cause</strong> (misconduct, poor performance following due process) follows a different path and generally requires the employer to have followed a fair process, often including a show-cause notice and an opportunity to respond.</li>
          <li><strong>Resignation</strong> is voluntary and generally governed by the notice terms in the contract, though disputes can arise over whether a resignation was genuinely voluntary.</li>
        </ul>'''),

        ("What Should Be Included in Full and Final Settlement", '''        <ul>
          <li>Unpaid salary up to the last working day.</li>
          <li>Encashment of accumulated, unused leave, where the policy or contract provides for it.</li>
          <li><strong>Gratuity</strong>, for employees who have completed five years of continuous service, under the Payment of Gratuity Act, 1972.</li>
          <li>Provident fund settlement or transfer.</li>
          <li>Any retrenchment compensation due, where applicable.</li>
          <li>Any other dues specified in the employment contract or company policy.</li>
        </ul>'''),

        ("If a Termination Seems Unfair", '''        <p>An employee who believes a termination was unlawful &mdash; procedurally improper, discriminatory, or in violation of statutory protections &mdash; can raise the matter with the relevant Labour Commissioner, or pursue it before the Labour Court or Industrial Tribunal where applicable. Remedies can include reinstatement, back wages, or compensation, depending on the facts and forum. These processes have specific timelines, so it is worth seeking advice promptly rather than waiting.</p>'''),

        ("Before You Sign Anything", '''        <p>It is common for employers to present a full and final settlement letter or release document at the time of termination. Before signing, it is worth independently calculating what you believe you are owed, and understanding what rights, if any, you may be giving up by signing. This is a reasonable thing to ask time to review, even under pressure to sign quickly.</p>'''),
    ],
    cta_note="If your termination doesn&rsquo;t feel right — or you just want a second opinion on a settlement offer before you sign — we&rsquo;re happy to review it with you."
)


# ============================================================ ARTICLE 6 ====
render_article(
    slug="consumer-complaint-filing-guide.html",
    category="Consumer &amp; Civil Rights Protection",
    title="Filing a Consumer Complaint in India: A Practical Guide",
    description="A general guide to the Consumer Protection Act, 2019 — who can file a complaint, where, and what the process typically involves.",
    date_pub="2026-07-16",
    date_display="July 2026",
    read_time="6 min",
    lede="Defective products, denied refunds, and unfair trade practices are more common than most people realise — and Indian consumer law gives you a structured way to respond.",
    body_sections=[
        (None, "        <p>The Consumer Protection Act, 2019 replaced the older 1986 Act with a more modern framework, one that explicitly recognises e-commerce transactions, product liability, and misleading advertisements. It gives consumers a relatively accessible route to raise a complaint without necessarily needing to go through lengthy civil litigation.</p>"),

        ("Who Can File, and For What", '''        <ul>
          <li>Deficiency in a service &mdash; delayed, incomplete, or substandard service.</li>
          <li>Defective goods.</li>
          <li>Unfair or restrictive trade practices, including misleading advertising.</li>
          <li>Overcharging or charging beyond the price displayed or agreed.</li>
          <li>Sale of hazardous goods that do not meet required safety standards.</li>
        </ul>
        <p>The Act also introduced <strong>product liability</strong> provisions, allowing a consumer harmed by a defective product to seek compensation from the manufacturer, and in some circumstances the seller, even without needing to prove negligence in the traditional sense.</p>'''),

        ("Where to File: The Three-Tier System", '''        <p>Consumer complaints are heard by a tiered system of Consumer Disputes Redressal Commissions:</p>
        <ul>
          <li><strong>District Commission</strong> &mdash; handles complaints up to a defined claim value, and is the first point of filing for most individual consumer disputes.</li>
          <li><strong>State Commission</strong> &mdash; hears appeals from District Commission orders, and original complaints above the district-level threshold.</li>
          <li><strong>National Commission</strong> &mdash; hears appeals from State Commissions, and original complaints above the state-level threshold.</li>
        </ul>
        <p>The specific rupee thresholds for each tier are set by notification and have been revised over time, so it is worth confirming the current applicable limits when filing rather than relying on older figures.</p>'''),

        ("E-Commerce Purchases", '''        <p>The Consumer Protection (E-Commerce) Rules, 2020 extend specific obligations to online marketplaces and sellers &mdash; clear display of return, refund, and exchange policies, a designated grievance officer, and a prohibition on unfair trade practices such as manipulating search results to disadvantage consumers or charging different prices to different consumers without a transparent basis. Complaints about online purchases are handled through the same consumer commission structure as offline ones.</p>'''),

        ("The Process, Broadly", '''        <ul>
          <li>Keep all documentation &mdash; receipts, invoices, correspondence, screenshots, warranty cards.</li>
          <li>Raise the issue with the seller or service provider directly first, ideally in writing, and keep a record of that communication. Many disputes resolve at this stage, and a written trail helps either way.</li>
          <li>If unresolved, a complaint can be filed with the appropriate Consumer Commission, generally with a modest filing fee that scales with claim value.</li>
          <li>The Act also provides for <strong>mediation</strong> as an alternative track, which can resolve straightforward disputes faster than full adjudication.</li>
          <li>Be mindful of the limitation period &mdash; consumer complaints generally need to be filed within two years of the cause of action, though this can be relaxed by the Commission for sufficient reason.</li>
        </ul>'''),

        ("A Few Practical Tips", '''        <ul>
          <li>Put your complaint to the company in writing (email is fine) before escalating &mdash; it creates a clear timeline and is often required.</li>
          <li>Don&rsquo;t discard packaging, receipts, or warranty documents until a defective-product issue is fully resolved.</li>
          <li>For higher-value or more complex disputes &mdash; particularly product liability claims &mdash; it is worth having the complaint properly drafted rather than filing informally, since how the claim is framed affects what remedy the Commission can award.</li>
        </ul>'''),
    ],
    cta_note="If you&rsquo;re dealing with a defective product, a denied refund, or an unfair trade practice, we can help you understand your options and, where it makes sense, prepare a formal complaint."
)

print("\\nAll blog articles generated.")











