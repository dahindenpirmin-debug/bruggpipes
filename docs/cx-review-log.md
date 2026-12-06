# CX review log

Runs of the `cx-reviewer` agent (.claude/agents/cx-reviewer.md). Newest first.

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
