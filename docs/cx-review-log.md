# CX review log

Runs of the `cx-reviewer` agent (.claude/agents/cx-reviewer.md). Newest first.

## 2026-12-09 · run 3 (website only, not pushed)

Restore point before the run: `185ecd4`. Branch `bot/cx` only; no push, no deployment (owner releases later). Personas walked: consulting engineer, owner/operator, contractor, buyer/distributor, first-time phone visitor; Canada check. Pages: overview, eight product pages, BIOFLEX sizing tool, configurator, contact, academy, both courses, 404 at 1440 / 1024 / 820 / 390 / 360 px. Full write-up: `docs/cx-review-2026-12-09.md`.

### Changed (presentation only)

| # | Page | What a visitor now sees differently | Commit |
|---|------|-------------------------------------|--------|
| 1 | All | A jump to a section no longer hides its heading under the compact header; contact step 2 with the state list is visible after picking a product | `217ca24` |
| 2 | All, phones | Compact header shows Products, Configurator, Academy, Contact in full | `39818ca` |
| 3 | CALPEX, CASAFLEX, ARMOPEX | Pressure and temperature chart readable on phones | `cd22742` |
| 4 | CASAFLEX, CALPEX, ARMOPEX | No sideways scrolling between about 940 and 1200 px | `184ba85` |
| 5 | All, touch | Buttons and standalone links 44 px high | `a24bd62` |
| 6 | Contact | List date in US format | `0d3f117` |
| 7 | Product pages, sizing tool, CAS course | Meta description present | `4db9053` |
| 8 | All | Lazy pictures reserve their space (width and height set by the build); jumps land on the heading | `e8081e0` |
| 9 | BIOFLEX | Complete system and sizing tool teaser at full width on phones and tablets | `769990e` |

Checks after the last change, all five widths: no console or page errors, no HTTP 4xx, `scrollWidth == clientWidth` on 16 pages, 660 internal links and anchors resolve, build prints `0 files referenced in data/ are not in site/`, `test_cfg.py` ISSUES 0 (run against port 8773).

### Second pass the same day (owner: implement everything)

Commits `e2eb4f9` (hero buttons, quote contact line, distributor button, INDUCON quote, support link, SECON-X note, Central Time), `1780d07` (chart unit switch and open table, installation section, heading levels), `3466243` (contact list always active), `c85d509` and `581c26e` (phone Menu button, contact styles in the head), `ce0de28` (WebP hero pictures, library-free picture sizes). Not implemented for lack of content: lead times, references. Status table in `docs/cx-review-2026-12-09.md`, section 3b.

### Proposals for the owner (first pass)

Ranked list in the first version of `docs/cx-review-2026-12-09.md` (see git history), now replaced by the status table. Top five: quote button that works without a mail program; "Find your distributor" on SECON-X and FLEXWELL-HL; °C and bar on the charts; typical lead time; references per product.

Fixed since run 1 by other sessions, not listed again: °C and bar on overview cards, quote button in the hero, "How it ships", service life and warranty, training block, leak detection on the cards, "Get the spec" in the hero.

### Not checked

Live deployment, real phones, Safari, Firefox, external links, document and video content, test flows of the academy, keyboard-only walk. FLEXWELL-HL page height varies by up to 30 px between loads (before and after), cause open.

## 2026-12-06 · run 2 (document review)

Scope: USP Page, Product Information, Technical Data Sheet(s) and Guide Specification (PDF and Word) of PREMANT, CASAFLEX, CALPEX, ARMOPEX, BIOFLEX, SECON-X, FLEXWELL-HL and INDUCON: 21 PDFs with 72 pages and 2 Word files. All pages read as text and viewed on contact sheets at 60 dpi; conversions recomputed by script and by hand. Only the two Guide Specifications with a .docx in the repo (PREMANT, CASAFLEX) can be regenerated; every other PDF has no source in the repo.

### Changed (one commit each)

| # | Document / place | Change | Commit |
|---|------------------|--------|--------|
| 1 | PREMANT Guide Specification (Word + PDF), page 2 and 3 | 2.3.D monitoring wire "1.5 mm² (0.0023 in²)"; 2.4.G "PN 16 (232 psi)"; 2.4.H "PN 16 (232 psi) [PN 25 (362 psi)]". Regenerated, still 4 pages | `bbca889` |
| 2 | SECON-X Data Sheet download name (`data/groups/secon-x.json`, `src/secon-x.html`) | `3_SEC_Data Sheet_2025.pdf` → `3_SEC_Data Sheet_2022 Feb.pdf` (rule needs year and month; edition mark on the sheet is US 02/22) | `6dee6e7` |
| 3 | Academy INDUCON course (`data/academy/inducon.json`) | Note of the Technical Data Sheet "4 pages · draft" → "4 pages" | `e2ab0bf` |

Checks after the changes at 1440 / 820 / 390: no console or page errors, no HTTP 4xx, `scrollWidth == clientWidth` on 14 pages, 105 internal links resolve, build prints `0 files referenced in data/ are not in site/`.

### Findings that need a new PDF (no source in the repo)

Project rules

- SECON-X Data Sheet, pages 1 and 2: the published file is a printer's proof (slug "93828_bruca SECONX 1 Proof" and crop marks visible). Page 2 footer carries two street addresses (Rome GA, Wunstorf) and bruggpipe.com. Typo "vauum". Temperature "–13 °F to +122 °F" without °C.
- FLEXWELL-HL Data Sheet, page 2: footer with two street addresses and pipesystems.com. Page 1 typos: "316lL", "interstital" (twice), "can operated as a suction or pressure systems".
- CASAFLEX USP Page and Product Information (all pages): footer has only "bruggpipes.com"; email and phone are missing, pattern differs from PREMANT / ARMOPEX / INDUCON.
- TDS of PREMANT, PREMANT Joints, CASAFLEX, CALPEX, ARMOPEX: contact footer on the last page only.
- Metric values without imperial: PREMANT TDS p.2 wire cross-sections 1.5 / 0.5 / 0.8 mm², p.3 "fines ≤ 0.25 mm", p.5 and p.6 soil 1.2 W/mK, jacket 0.4 W/mK, foam 0.0270 / 0.0260 W/mK; PREMANT Joints TDS p.4 column "Reduced to D, mm"; PREMANT USP / Product Information "100s of km"; CASAFLEX Product Information p.2 "λ ≤ 0.025 W/m·K" and "1.2 W/m·K"; CASAFLEX TDS p.3 "300 kN"; CALPEX TDS p.1 carrier pipe density "932-935 kg/m3" and "0.38 W/mK", p.2 "2x 40 mm"; CALPEX Product Information p.4 "75–160 mm", "76–126 mm", "76–202 mm"; BIOFLEX USP "100 kW"; INDUCON TDS p.1 "About 2 kW ... 5.5 kW" (electrical, no conversion needed).
- US spelling: ARMOPEX TDS p.1 "Aluminium foil" → "Aluminum foil", "fulfils" → "fulfills". CALPEX TDS p.1 line breaks "hea-ting", "techno-logy".
- Layout: INDUCON TDS p.3 and p.4 start with table rows without their header (coil tool table, DUO table).

Wrong or loose conversions

- CALPEX Guide Specification p.2, 1.3.C.3.a: "160 psi at 73.4 °F (1,055 kPa at 23 °C)" → 1,103 kPa (the section says SI values govern; 1,055 kPa is 153 psi).
- CALPEX USP ("3.07 to 7.20 in (76 to 182 mm)") and Product Information p.2 and p.3 (3.07 (76), 3.66 (91), 4.45 (111), 5.03 (126), 5.63 (142), 6.42 (162), 7.20 (182)): inch values of the real jacket OD beside the nominal type number. TDS and Guide Specification give 78 / 93 / 113 / 128 / 143 / 163 / 183 mm.
- CALPEX TDS p.4 and p.5 and Guide Specification p.7 and p.8, minimum bending radius rounded down: 1.6 ft (0.50 m) → 1.7; 1.8 (0.55) → 1.9; 2.1 (0.65) → 2.2; 2.6 (0.80) → 2.7; 3.6 (1.10) → 3.7; 3.9 (1.20) → 4.0. The website already shows the rounded-up values.
- CALPEX TDS p.4: type 1.00"/3.66" weight "0.8 lb/ft (1.3 kg/m)" → 0.9 (same 1.3 kg/m is 0.9 in the next row). Jacket OD "5.03 (128)" → 5.04 (TDS, Guide Specification, Product Information; ARMOPEX has 5.04). Jacket wall "0.08 (1.90)" → 0.07, "0.10 (2.70)" → 0.11.
- ARMOPEX TDS p.3: jacket wall 63/126 "0.10 (2.70)" → 0.11 (Product Information p.4 has 0.11).
- BIOFLEX USP, Installation Manual and website: "70 psi (5 bar)"; 5 bar is 72.5 psi, 70 psi is 4.8 bar.
- PREMANT Product Information p.4: water content NPS 32 "40.02" gal/ft, TDS p.4 "40.01".
- SECON-X Data Sheet p.2: OD 2 in pipe "2.9 / 75" (2.95), bending radius 3 in "41 / 1050" (41.3; website rounds up to 42).

### Value mismatches and content questions for the factory

- INDUCON casing range: PREMANT Joints TDS p.1 and p.2 "3.54 to 27.95 in (90 to 710 mm)", welding band 20 mm only, equipment "approx. 33 lb (15 kg)", "operated with a standard power generator". INDUCON TDS, INDUCON USP and the website: 90 to 1,200 mm, band 20 and 30, generator 19.8 lb (9 kg), frequency converter needed in North America. The Joints TDS looks outdated (source: brochure February 2025).
- INDUCON USP "DUO 2 × 1–6 in (DN 25–150)": the TDS p.4 excludes DUO DN 125.
- CALPEX coil lengths: TDS p.4 and p.5 "Max. Coil Length" (2,300 / 1,400 / 985 / 700 / 350 / 300 / 120 ft, coil OD 96 in) against Product Information p.2 and p.3 "Longest coil, flatbed" for the same 96 in coil (2,850 / 1,650 / 1,200 / 800 / 400 / 350 / 140 ft). Which is the standard coil?
- CALPEX Guide Specification p.2: "Continuous operating temperature 176 °F (80 °C)" and "203 °F (95 °C), fluctuating"; USP, Product Information and TDS only give "max. 203 °F". Guide Specification p.4: foam "0.0216 W/(m·K)" for jackets above 143 mm; the TDS gives ≤ 0.0199 for all sizes. Guide Specification p.4 and Product Information p.4: electrofusion couplers "75 to 160 mm", range ends at 140 mm.
- CALPEX TDS p.4: bending radius 1.50"/3.66" is 1.8 ft (0.55 m) but 1.00" and 1.25" in the same jacket are 2.3 ft (0.70 m); 2.00"/4.45" is 2.0 ft (0.60 m) but 1.50"/4.45" is 2.5 ft (0.75 m).
- CASAFLEX type 127/202: jacket OD "8.27 in (210 mm)" in TDS p.4, Product Information p.3 and Guide Specification p.7, but "7.95 (202)" in the TDS trench table p.3 and "8.0 in 202 mm" in the Product Information trench table p.3.
- CASAFLEX Guide Specification: 2.4.C / 2.5.B "compact press-type fitting" is not in the TDS or Product Information. 1.7 warranty "[one year] from delivery" differs from the agreed wording (standard, per the BRUGG Pipes General Terms and Conditions); CALPEX Guide Specification 1.7 has "[___] years from the date of shipment"; PREMANT has no warranty article. The specifier note says "US customary units govern", while the CASAFLEX TDS and the PREMANT and CALPEX specifications say metric / SI values govern.
- PREMANT: Product Information p.4 lists NPS 36 and 40 as range ("22 sizes"), TDS p.4 says "NPS 36 and 40 on request". DUO water content per pipe (TDS p.6, Product Information p.5) differs from UNO for the same steel pipe (NPS 1¼: 0.082 against 0.088 gal/ft; 1½: 0.111 / 0.118; 2: 0.184 / 0.188; 2½: 0.308 / 0.312; 6: 1.63 / 1.62). Guide Specification 2.6.A expansion pads "closed-cell crosslinked polyethylene foam", TDS p.2 "PE particle foam".
- SECON-X Data Sheet p.2: size "SEC 3"" has "Nominal ID 4" / 100"; overview card says "Pressure: 145 psig, Sizes: 1" to 3"" although the 3 in size is rated 50 psig (the product page says so).
- ARMOPEX overview card "Sizes: 1¼" to 5"": the largest carrier pipe is 4.61 in OD / 4.02 in ID; fittings are listed "1¼ in to 4 in".
- Download names: FLEXWELL-HL data sheet is stage 4 (`4_FSR_Data Sheet_2021 Mar`), SECON-X data sheet stage 3. Which stage number is right for a data sheet?
- Claims without a source in the document: "Top 3 manufacturer" (PREMANT USP, Product Information); "BRUGG is the only supplier with the full portfolio" (CALPEX Product Information p.4); "Best-in-class insulation ... Winner of the Danish Technological Institute test ... seven years in a row" (CALPEX USP); "UV-resistant for 20 years" (CALPEX TDS p.1); "1,000+ digesters", "8 h against about 80 h" (BIOFLEX USP).
- No Guide Specification exists for ARMOPEX, BIOFLEX, SECON-X, FLEXWELL-HL and INDUCON; no Word file for CALPEX in the repo ("Word file on request"). BIOFLEX, SECON-X and FLEXWELL-HL have no Product Information and no TDS in the project layout.

### Not checked

- Catalogs, installation manuals, submittal documents, cost calculation sheets, brochures, SECON-X Technical Details, operating instructions (outside the four document types).
- The values against the factory catalogs; standards texts (ASTM, EN, CEN/TS) themselves.
- Pages only at 60 dpi on contact sheets: layout level, not every character; the text layer was read in full.
- The live Netlify deployment, real phones, Safari and Firefox.

## 2026-12-06 · run 1

Restore point before the run: `c718d77`. Personas walked: consulting engineer, owner/operator, contractor, buyer/distributor, first-time phone visitor; Canada check. Pages: overview, PREMANT, CASAFLEX, CALPEX, ARMOPEX, BIOFLEX, BIOFLEX sizing tool, SECON-X, FLEXWELL-HL, INDUCON, configurator, academy, both course pages, at 1440 / 820 / 390 px.

### Changed (presentation only, one commit each)

| # | Page | What a visitor now sees differently | Commit |
|---|------|-------------------------------------|--------|
| 1 | Overview | Phone/tablet: CAD / BIM text full width with the button below, no longer two squeezed columns | `9e7c6d7` |
| 2 | All product pages | Metric values in the size tables are dark grey (7.9:1) instead of light steel (3.1:1) | `d602133` |
| 3 | Product and course pages | Download buttons show the file size, line up, and carry the document name for screen readers | `e24aa4a` |
| 4 | BIOFLEX sizing tool | Phone: "Design values" readable in full, no cut-off at the right edge | `7a678fa` |
| 5 | All pages | Phone: header about 60 px shorter (smaller logo, phone and email on one line; bruggpipes.com link stays in the footer) | `69a84f2` |
| 6 | Overview | Quick links under the product cards (Videos, Sizes, Downloads) are 44 px tap targets | `5bfd305` |
| 7 | Product pages, academy, footer | Touch: small Video / Manual (PDF) buttons, academy filter buttons and footer links are 44 px high | `4f6e183` |
| 8 | Product pages | Phone: data of an opened pipe part reads label above value | `a360b4e` |
| 9 | Product pages, academy | Phone: "On this page" bar shows more section names and fades at the right edge (scroll hint) | `80bf5b0` |
| 10 | All pages | Pictures below the first section load when scrolled near (less mobile data); logos and the pipe picture with numbered parts stay eager | `f0cf525`, follow-up `3c94f87` |
| 11 | Overview | Touch: service buttons, view switch and "Open product page" buttons are 44 px high | `8d461d3` |
| 12 | Overview, academy | Red category labels darker red (#B03626 on #FBEDEA, 5.4:1 instead of 4.35:1) | `5718c08` |

Checks after the last change, at 1440 / 820 / 390: no console or page errors, no HTTP 4xx, `scrollWidth == clientWidth` on all 14 pages, 78 internal links and anchors resolve, build prints `0 files referenced in data/ are not in site/`, `tools/test_cfg.py` ISSUES 0, text contrast scan clean. Two merges of `origin/main` during the run (other sessions changed the overview hero and finder and added pressure/temperature charts); the only conflict was the generated `site/index.html`, resolved by rebuilding.

### Proposals for the owner (content or structure, not changed)

| Proposal | Persona | Effort |
|----------|---------|--------|
| Overview product cards: show °C and bar beside °F and psi (15 × °F, 0 × °C on the overview) | Canada, engineer | S |
| One "Request a quote" action on every product page (prefilled email or short form) instead of only the contact block at the bottom | Buyer | M |
| Per product a short "How it ships" block: coil/bar lengths, truck, unloading equipment, typical lead time | Buyer, contractor | M (needs factory data) |
| References (projects with place, size, year) and service life / warranty statement per product; only CASAFLEX mentions a reference project | Owner/operator | M |
| "Who trains my crew / who do I call" block on the product pages with a named contact or region | Owner/operator, contractor | S |
| Leak detection: say on the overview cards which systems have it (today only on three product pages) | Owner/operator, engineer | S |
| Guide specification as the second hero button on product pages ("Get the spec") | Engineer | S |
| Sizing tool on phones: package and layout tables still scroll sideways; turn rows into stacked cards | Contractor, phone | M |
| Smaller hero pictures (CASAFLEX 732 KB, trench 564 KB, INDUCON 555 KB, ARMOPEX 516 KB): WebP or responsive sizes | Phone | S |
| Academy library: page count on every manual (some have it, some not) | Contractor | S |
| PREMANT overview card and hero line "Rigid district heating pipe from a top manufacturer": replace by a factual line as on the other cards | Engineer | S (wording decision) |

### Content questions for factory / marketing

- Several public documents are labelled "draft" (PREMANT Technical Data Sheet, Joints, Guide Specification, Installation Manual; academy manual). Are they released for customers?
- CALPEX: overview shows 203 °F continuous, but pressure "100 psi at 180 °F" and the page lists 80 psi at 200 °F. Which pressure belongs to 203 °F?
- BIOFLEX sizing tool: "Pipe per digester volume 7.3 cm per m³" is metric only. Is there a US figure (in per cu ft or ft per 1,000 gal)?
- PREMANT catalogs UNO / DUO are metric only and one UNLINCON manual is German / English. Is a US edition planned, or should the note say so more clearly?
- ARMOPEX screw fitting video "Ukrainian narration, detailed": keep on the US site?
- Standards for Canada (CSA, provincial approvals) are not mentioned on any product page. Which apply?
- Service life and warranty terms per system: is there a figure that may be published?

### Not checked

- The live Netlify deployment after the pushes (only the local build was tested), real phones, Safari and Firefox.
- Content of the PDFs, DOCX and videos; whether technical values are correct.
- Full configurator run through all five steps in the browser (only step 1 viewed; `test_cfg.py` passes).
- The INDUCON certification test flow and the admin area.
- External links (bruggpipes.com, CAD / BIM library, social media): blocked from the review environment.
- Keyboard-only walk through every page and screen-reader output (only focus styles and accessible names sampled).
- Extra check, not fixed: `/academy/inducon/` has a second `<h1>` inside the print-only certificate.
