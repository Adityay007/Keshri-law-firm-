# Keshari Law Firm — Website

A premium, BCI Rule 36–compliant informational website. Static HTML/CSS/JS,
no build step, no framework — deploys directly to GitHub Pages or any static
host.

**v2 update:** firm name corrected to "Keshari" (matching kesharilawfirm.com),
real contact details and practice areas pulled from the live site, and a full
6-article blog added. See "What Changed in This Update" below.

## File Structure

```
keshari-law-firm/
├── index.html                        Home
├── about.html                        Firm philosophy + Advocate profile
├── practice-areas.html               8 real practice areas
├── team.html                         Team profile + memberships
├── insights.html                     Blog listing (6 real articles)
├── contact.html                      Real address, phone, email, live map
├── disclaimer.html / privacy-policy.html / terms-conditions.html /
│   cookie-policy.html / accessibility-statement.html
├── child-custody-india-guide.html            ┐
├── fir-arrest-rights-guide.html              │
├── property-registration-odisha-guide.html   │  6 full blog articles
├── starting-business-india-legal-guide.html  │
├── employee-rights-termination-guide.html    │
├── consumer-complaint-filing-guide.html      ┘
├── sitemap.xml, robots.txt, favicon.svg
├── css/styles.css                    Single shared stylesheet
├── js/main.js                        Progressive enhancement only
└── build.py, gen_part1–5.py, gen_blog.py,
    regenerate_all.py                 Optional: regenerates all HTML.
                                       Delete before deploying if you don't
                                       want the build tooling in the repo.
```

## What Changed in This Update

Pulled from **kesharilawfirm.com** (your live site) and applied throughout:

- **Firm name corrected**: "Kesari" → **"Keshari"** everywhere (title tags,
  JSON-LD, footer, disclaimer, domain references) to match your actual domain.
- **Real contact details**: address (No-27/9693, Kendupatna, Balipada, Dadha,
  Bhubaneswar – 751024, Odisha), phone (+91 78737 54996), email
  (kesharilawfirm8@gmail.com) — replacing every bracketed placeholder.
- **Real practice areas** (8, replacing my earlier invented list): Family Law,
  Criminal Law, Civil Litigation, Corporate & Business Law, Property Law,
  Legal Documentation & Drafting, Labour & Employment Law, Consumer & Civil
  Rights Protection.
- **Live Google Maps embed** on `contact.html`, built from the real address.
- **Deliberately left out** from the old site: the testimonials section, the
  "500+ Cases" stat, and the "Professional Team" block (which was template
  placeholder content — four stock photos captioned "Financial Consultant,"
  "IT Consultant," etc., not real staff). None of this belongs on a
  Rule 36–compliant site regardless, so it wasn't carried over.
- **One thing I couldn't confirm**: your live site doesn't name an individual
  advocate anywhere — no "Kalinga Mohapatra," just "Keshari Law Firm"
  generically. I've kept Adv. Kalinga Mohapatra as the named founder
  throughout, matching the client agreement on file, but worth a quick
  confirmation that this is the correct public-facing name and spelling.

## Photos

I can't download image files from a URL — only read page text — so the real
photos from your old site (logo, advocate portrait) aren't pulled in yet.
Elegant placeholder frames are in their place. Two ways to finish this:

1. **Send me the image files directly** in chat and I'll wire them in with
   correct sizing and alt text.
2. **Add them yourself**: drop files in a new `images/` folder, then replace
   a placeholder block like this —
   ```html
   <div class="portrait-frame" aria-hidden="true">
     <span class="monogram">KM</span>
     <span class="caption">Professional portrait to be added</span>
   </div>
   ```
   with:
   ```html
   <img class="portrait-photo" src="images/kalinga-mohapatra.jpg" alt="Adv. Kalinga Mohapatra, Founder of Keshari Law Firm">
   ```
   The `.portrait-photo` CSS class is already set up in `styles.css` — it'll
   match the sizing and rounded corners of the placeholder it replaces.

The custom line-art seal mark (used as the logo/favicon) is a deliberate
design choice, not a placeholder — happy to swap in your real logo instead if
you'd prefer it over the custom mark.

## Before Going Live — Still Placeholder

| Placeholder | Found in |
|---|---|
| `[University Name]` | about.html, team.html, JSON-LD |
| Bar Council enrolment **number** (state is filled in as Odisha; the number itself isn't published anywhere I could find) | about.html, team.html, JSON-LD |
| `https://formspree.io/f/YOUR_FORM_ID` | contact.html — the form won't submit anywhere until replaced |
| `assets/og-image.jpg` | referenced in every page's share tags but not generated |

## Editing Content

**Small text edits:** edit the HTML files directly.

**Sitewide changes** (phone, footer, nav): edit `build.py`, then run
`python3 regenerate_all.py`. This rewrites every generated page — including
all 6 articles — from the `gen_part*.py` / `gen_blog.py` scripts, so shared
chrome stays identical across every page. `index.html` is hand-authored and
untouched by this script.

**Adding a 7th article:** open `gen_blog.py`, copy one `render_article(...)`
block, and add a matching entry to the `ARTICLES` list in `gen_part3.py` so
it appears on the Insights page.

## Deployment (GitHub Pages)

`index.html` must sit at the repository root. If pushing `css/` and `js/` via
GitHub's web upload, drag the **folders** in (not just the files inside them)
— uploading files individually can flatten them to the repo root and break
the stylesheet/script paths. Once live, submit `sitemap.xml` in Google
Search Console.

## Design System

- **Palette:** Off-White `#F8F9FA` background · Forest Green `#1B4332`
  primary · Champagne Gold `#D4AF37` accent (dividers, icons, borders, button
  fills only — never body text) · Onyx `#353535` text.
- **Type:** Cormorant Garamond (headings) + Inter (body), Google Fonts with
  system-font fallbacks.
- **Signature motif:** a custom line-art scales-of-justice seal — the
  favicon, brand mark, and (inside a ringed seal) the section dividers.
- **Interaction:** the entry disclaimer and mobile nav are pure CSS
  (checkbox pattern), no JavaScript dependency. No load-in or scroll
  animations — QA found both JS- and animation-triggered reveal effects can
  leave content stuck at `opacity:0` if the trigger never fires, a real risk
  for search crawlers, so motion is limited to hover/toggle states only.

## BCI Rule 36 Compliance Notes

- No testimonials, ratings, superlatives, success-rate or case-count claims,
  or unverified awards anywhere in the copy — including content that existed
  on the old site (see "What Changed" above).
- No comparative claims against other advocates or firms.
- Entry disclaimer (CSS-driven, no localStorage) plus a full
  `/disclaimer.html`.
- The 6 blog articles are educational/general-information content, each
  closing with a disclaimer that it isn't legal advice — matches the BCI-
  allowed "Educational Content" and "Legal Resources" categories rather than
  drifting into promotional territory.
- Legal/policy pages are solid standard templates but not a substitute for
  review by qualified counsel before publishing.
