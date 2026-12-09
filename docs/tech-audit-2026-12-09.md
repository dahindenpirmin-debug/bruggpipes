# Technisches Audit bruggpipes-us, 9. Dezember 2026

Agent: tech-site-auditor (`.claude/agents/tech-site-auditor.md`), Branch `bot/tech`. Nichts gepusht, nichts deployt.

## Vorgehen und Grenzen

- Geprüft: alle 18 HTML-Seiten in `site/` (Text extrahiert), `data/products.json`, `data/groups/*.json`, `src/*.html`, Konfigurator-Skripte, BIOFLEX-Sizing-Tool sowie der Text aller 74 PDF unter `site/**/docs` (pdftotext).
- Alle Paare metrisch/imperial in Seiten und PDF per Skript nachgerechnet (Temperatur, Länge, Druck, Gewicht, Volumen, Drehmoment, Kraft). Echte Abweichungen stehen unten; die übrigen Treffer waren Brüche (z. B. «3/16 in (5 mm)») oder die dokumentierte Regel «Minimalwerte aufrunden, Maximalwerte abrunden».
- Referenz bruggpipes.com: gelesen über WebFetch (die Shell erreicht die Domain nicht). WebFetch liefert eine Zusammenfassung durch ein kleines Modell, nicht den Originaltext. Bei ARMOPEX hat es nachweislich Zahlen falsch gelesen (Rohrdurchmesser 49.8 statt 50 usw.; mit der lokalen Kopie desselben Katalogs widerlegt). **Jeder Referenzwert, der nur über WebFetch gelesen wurde, ist in der Spalte «Quelle» mit (WF) markiert und vor einer Korrektur am Original-PDF zu bestätigen.** Werte mit (lokal) stammen aus der identischen Ausgabe des BRUGG-Originals im Repo.
- Schweregrad: A = Sicherheit oder falscher Grenzwert, B = falsche Zahl, C = Formulierung, fehlender Wert, Randnotiz.
- Bereits entschiedene oder am 7.12.2026 protokollierte Punkte (Garantie, ARMOPEX 185 °F / 174 psi, ISOBRUGG, ARMOPEX-TDS-Fehler, CASAFLEX DUO 160 °C, SECON-X/FLEXWELL-HL Garantietext) sind nicht erneut gezählt.

## Übersicht

| Produktgruppe | A | B | C | selbst korrigiert |
|---|---|---|---|---|
| PREMANT | 1 | 0 | 3 | 0 |
| CASAFLEX | 0 | 1 | 3 | 0 |
| CALPEX | 1 | 6 | 4 | 2 |
| ARMOPEX | 1 | 3 | 3 | 1 |
| BIOFLEX | 0 | 1 | 4 | 0 |
| SECON-X | 0 | 0 | 2 | 0 |
| FLEXWELL-HL | 1 | 3 | 2 | 0 |
| INDUCON | 0 | 1 | 2 | 0 |
| Übersichtsseite | 0 | 3 | 2 | 0 |
| Konfigurator | 1 | 1 | 1 | 0 |
| Kontaktseite | 0 | 0 | 0 | 0 |
| Academy | 0 | 0 | 0 | 0 |
| **Total** | **5** | **19** | **26** | **3** |

## PREMANT

Referenz: Katalog PREMANT UNO, Ausgabe 15.06.2026 (identisch mit `site/premant/docs/catalog-uno.pdf`; auf bruggpipes.com als [PRE_GB_BRG_juni26.pdf](https://www.bruggpipes.com/fileadmin/user_upload/downloads_en/premant/PRE_GB_BRG_juni26.pdf)), Katalog DUO 6.2.2018, [Planning Guide 13.04.2026](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/01-nah-und-fernwaerme/premant/dokumentation/Planungshandbuch_EN_13apr26_final.pdf), [Produktseite EN](https://www.bruggpipes.com/en/premant/). Auf bruggpipes.com/us gibt es keine PREMANT-Seite.

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| P1 | `site/premant/index.html` Operating data und Kennzahlen; `data/products.json` premant/uno `limits.pPsi` | 362 psi (25 bar) für alle 22 Grössen, Fussnote «not valid for all temperature and diameter combinations» | Bei 120 °C: 40 bar DN 20–300, 25 bar DN 350–500, 16 bar DN 600–800 | Katalog PRE 6.115, Spalte «Max. operating pressure» (lokal); gleich in unserem TDS S. 1, Guide Spec 2.x B und Product Information | A | Auf der Seite die drei Stufen nennen (580 / 362 / 232 psi). In `products.json` `rowLimits` mit 232 psi für 24" bis 32" setzen; DN 900 und DN 1000 vom Werk bestätigen lassen (nicht in PRE 6.115). Siehe auch K1. |
| P2 | Range-Tabelle, DN 25, Water content | 0.64 l/m (0.052 gal/ft) | 0.67 l/m gedruckt; rechnerisch aus 33.7 × 2.6 mm: 0.638 l/m | Katalog PRE 6.115 (lokal) | C | Unser Wert ist rechnerisch richtig. Frage ans Werk: Druckfehler im Katalog? |
| P3 | Range-Tabelle, DN 900 und DN 1000 (Gewicht 279 / 337 kg/m, Längen «20 / 39 ft» und «20 ft») | wie links | nicht in PRE 6.115 (Tabelle endet bei DN 800) | Katalog PRE 6.115 (lokal) | C | Quelle für DN 900/1000 im TDS nennen oder vom Werk bestätigen lassen. Nicht verifizierbar. |
| P4 | Seite und `data/groups/premant.json`: DUO «2 × ¾" to 2 × 8"» (DN 20–200) | DN 20 bis DN 200 | «DN 20 to DN 250» | [bruggpipes.com/en/premant](https://www.bruggpipes.com/en/premant/) (WF); DUO-Katalog 2018 endet bei DN 200 (lokal) | C | Frage ans Werk: Wird DUO DN 250 geliefert? Der DUO-Katalog auf bruggpipes.com ist von 2018. |

Geprüft und in Ordnung: Dauertemperatur 144 °C / DUO 130 °C, Normen, alle Stahlrohr- und Mantelmasse UNO und DUO, Gewichte Serie 1, Standardlängen je DN, Grabenbreite 112 cm für D 160 (Planning Guide 0.400), Hebegurte 10–15 cm, Traverse 4 m, Flächenpressung 0.4 N/mm² (58 psi), Dichtheitsprüfung UNLINCON 0.3 bar (4.4 psi), Lebensdauer 30 Jahre bei 144 °C nach EN 253.

## CASAFLEX

Referenz: [Katalog CASAFLEX US, 18.12.2024](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/01-nah-und-fernwaerme/casaflex/casaflex-uno/casflex-uno-global/dokumentation/CFL_Catalogue_US_dez24.pdf), [Montageanleitung UNO PN 16, Jan. 2026](https://www.bruggpipes.com/fileadmin/user_upload/downloads/nah-und-fernwaerme/Montageanleitungen/CFL_MA_DN20-DN80_PN_16_jan26.pdf), [Produktseite US](https://www.bruggpipes.com/us/casaflex/).

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| C1 | Range-Tabelle und TDS S. 4: max. Ringlängen | z. B. 30/111: 225 m Standard, 320 m breit; 75/162 und 98/162: 88 / 115 m; 127/202: 34 / 48 m | Katalog: 30/111 205 / 290 / 360 / 500 m; 75/162 55 / 100 / 145 / 190 m; 127/202 – / 40 / – / 75 m (Ringe Ø 2800 × 800 bis Ø 3000 × 1600 mm) | Katalog CFL 4.115 (WF) | B | Unsere Werte stammen laut TDS aus der «coil length table July 29, 2026» für Ringe Ø 2560 mm im 40' HC. Auffällig: Der kleinere NA-Ring (2560 × 1150) fasst bei 30/111 und 75/162 mehr als der Katalogring 2800 × 800. Vom Werk schriftlich bestätigen lassen. |
| C2 | Range-Tabelle, CFL 127/202, Jacket | 8.27 in (210 mm), Typname «/202» | Katalog druckt D = 210 in CFL 4.115, aber 202 in der Grabentabelle CFL 4.505 | Katalog (WF) | C | Frage ans Werk: Aussendurchmesser 202 oder 210 mm? Davon hängen Graben- und Kernbohrmasse ab. |
| C3 | `site/casaflex/docs/usp-cost-calculation.pdf` Z. 46, 58, 66 | 375 ft (115 m) | 375 ft = 114.3 m; Seite: 375 ft (114 m) | eigene Seite, Rechnung | C | Im PDF 114 m schreiben (Korrektur im Produkt-Chat). |
| C4 | Seite, Abschnitt Installation | kein Hinweis auf tiefe Temperaturen | Unter 5 °C (41 °F) Ring warm lagern oder Mantel vorwärmen | Montageanleitung PN 16, S. 3 (WF) | C | Einen Satz im Installationsabschnitt ergänzen. |

Geprüft und in Ordnung: 150 °C / 180 °C / PN 16 und PN 25, Lebensdauer und Spitzenregel (2 × 1 h pro Jahr), Werkstoffe, alle Durchmesser, Gewichte, Biegeradien UNO und DUO, U-Werte und Wärmeverlusttabelle, Grabentabelle, PIR 0.025 W/mK, 60+60/182 mit 130 °C, alle Umrechnungen.

## CALPEX

Referenz: [TDS CALPEX PUR-KING Febr. 2026](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/01-nah-und-fernwaerme/calpex-pur-king/calpex-pur-king-duo/dokumentation/technical_Data_Sheet_CALPEX_PUR-KING_Febr26.pdf), [Montageanleitung CALPEX Dez. 2026](https://www.bruggpipes.com/fileadmin/user_upload/downloads/nah-und-fernwaerme/Montageanleitungen/CPX_D-E-F-I_neu_dez26_1.pdf), [Produktseite US](https://www.bruggpipes.com/us/calpex-pur-king/). Unser TDS trägt das Datum 6.12.2026; das Projektdokument «CALPEX corrections December 2026» konnte ich hier nicht lesen. Abweichungen zum veröffentlichten TDS können also gewollt sein.

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| X1 | Range-Tabellen, TDS S. 4–5, Guide Spec, USP («1.5 ft smallest bending radius») | Min. Biegeradius z. B. 0.75"/3.07": 1.5 ft (0.45 m); 2.00"/4.45": 2.0 ft (0.60 m); 25/76: 0.45 m; 63/126: 0.65 m; 90/162: 1.00 m; 110/162: 1.10 m | 0.75"/3.07": 2.4 ft (0.7 m); 2.00"/4.45": 3.0 ft (0.9 m); 25/76: 1.6 ft (0.5 m); 63/126: 3.3 ft (1.0 m); 90/162 und 110/162: 4.0 ft (1.2 m); nur 125/182 und 140/202 gleich (1.4 m) | TDS Febr. 2026, Assortment (WF, zweimal gleich gelesen) | A | Unsere Radien sind fast durchwegs kleiner als im veröffentlichten US-TDS. Unsere Installationsanleitung markiert die SDR-9-Werte selbst als «to be confirmed by BRUGG engineering». Schriftliche Bestätigung vom Werk einholen; bis dahin die Werte des veröffentlichten TDS als sichere Seite betrachten. |
| X2 | Range-Tabellen, TDS: Gewichte kleine Typen | 0.75"/3.07" 0.6 lb/ft (0.9 kg/m); 1.25"/3.07" 0.7 (1.1); 1.50"/3.66" 1.0 (1.5); 25/76 0.6 (0.9) | 0.8 (1.2); 0.9 (1.4); 1.3 (2.0); 0.8 (1.2) | TDS Febr. 2026 (WF) | B | Klären, welche Gewichte gelten. Betrifft Ringgewichte und Lkw-Auslastung. Die DUO-SDR-9-Gewichte im veröffentlichten TDS (0.3 bis 1.8 lb/ft) sind offensichtlich falsch; unsere DUO-Werte sind plausibel. |
| X3 | `data/products.json` und Seite, Typ 1.00"/3.66"; auch `manual-01.pdf` | Biegeradius 2.3 ft (0.70 m) | 2.2 ft (0.65 m) im eigenen TDS und Guide Spec vom 6.12.2026 | `site/calpex/docs/technical-data-sheet.pdf` S. 4 | B | Nicht korrigiert, weil unklar: Der TDS-Hinweis S. 3 sagt, dünneres Mediumrohr im gleichen Mantel habe den grösseren Radius; 0.65 m (1.00") gegen 0.70 m (1.25") widerspricht dem. Einen Wert festlegen und in TDS, Guide Spec, Seite und Anleitung gleichziehen. |
| X4 | `data/products.json`, Typ 1.00"/3.66", Weight | 0.8 lb/ft (1.3 kg/m) | 1.3 kg/m = 0.87 lb/ft, im TDS 0.9 | Rechnung, eigenes TDS | B | **Korrigiert** auf 0.9 lb/ft (Commit b33c64c). |
| X5 | `data/products.json`, Jacket OD der Typen 2x1.25"/5.03", 63/126, 40+40/126 | 5.03 in (128 mm) | 128 mm = 5.04 in; TDS und Guide Spec schreiben 5.04 | Rechnung | C | **Korrigiert** auf 5.04 in (Commit b33c64c); Typbezeichnung «/5.03"» unverändert. In `manual-01.pdf` steht noch 5.03 (128). |
| X6 | `site/calpex/docs/manual-01.pdf`, Tabelle «Minimum bend radius» | 1.6 ft (0.50 m), 1.8 (0.55), 2.1 (0.65), 2.6 (0.80), 3.6 (1.10), 3.9 (1.20) | TDS und Seite: 1.7 / 1.9 / 2.2 / 2.7 / 3.7 / 4.0 ft (aufgerundet) | eigenes TDS S. 3 «feet are rounded up» | B | In der Anleitung sind die Fusswerte abgerundet und liegen damit unter dem metrischen Minimum. Anleitung auf TDS-Stand 6.12.2026 bringen (zitiert noch «revision November 16, 2026»). |
| X7 | Seite, TDS, `products.json` `pressureByTempF` | 80 psi bei 200 °F (SDR 9), 65 psi bei 200 °F (SDR 11); max. 203 °F | 80 psi @203 °F, 65 psi @203 °F | TDS Febr. 2026, Design (WF) | B | Unsere Angabe ist die vorsichtigere, lässt aber zwischen 200 und 203 °F keinen Nennwert. Festlegen, ob 200 °F (ASTM-Stufe) oder 203 °F gilt, und die Abweichung zum veröffentlichten TDS dem Werk melden. |
| X8 | `manual-01.pdf` Schritte «Cold weather» und «Press fitting» | «If possible, store the coil in a heated building»; keine Temperaturgrenze für Pressfittings; keine Regel unter 50 °F | Ringe mind. 24 h im beheizten Raum lagern; unter +10 °C Mantel im Biegebereich handwarm vorwärmen; Pressfittings nur zwischen −10 °C und +45 °C; unter 0 °C Mantel vor dem Schneiden auf 20–30 °C vorwärmen | Montageanleitung Dez. 2026, S. 4, 7–9, 11 (WF) | B | Die vier Regeln mit °F in die US-Anleitung und ins Video aufnehmen, nach Prüfung am Original. |
| X9 | Seite System-Tabelle, TDS, Guide Spec | Geschlossene Zellen ≥ 88 % | ≥ 90 % | TDS Febr. 2026 (WF); ARMOPEX-Katalog nennt für denselben Schaum ≥ 88 % (lokal) | C | Frage ans Werk. |
| X10 | TDS S. 3, `manual-01.pdf`: Grabenbreite DUO | 11.81 bis 15.75 in (30 bis 40 cm) | 19.69 bis 29.53 in (50 bis 75 cm), gleich wie UNO | TDS Febr. 2026 (WF) | C | Vermutlich Kopierfehler im veröffentlichten TDS (unsere Werte entsprechen der DUO-Logik von CASAFLEX). Dem Werk melden. |
| X11 | Seite Fusszeile der Tabellen, `products.json` `source`, `manual-01.pdf` | «Values from the CALPEX PUR-KING Technical Data Sheet, November 16, 2026» | TDS im Download ist vom 6. Dezember 2026 | `site/calpex/docs/technical-data-sheet.pdf` | C | Nach Klärung von X3 Datum nachführen. |

Geprüft und in Ordnung: Rohrmasse SDR 9 und SDR 11, Druckstufen bei 73 und 180 °F, Kurzzeitwerte, Werkstoffdaten, λ ≤ 0.0199 W/mK, Kernbohrungen, Wandöffnungen, Graben UNO, Sandbett und Überdeckung, Abisolierlängen X/Y, Schäumbedingungen (5 °C, 15–45 °C, 90 %), Drehmomente der Ringraumdichtungen 5 / 7 Nm, Druckprüfung (1.1 × MDP, 0.6 bar, 0.2 bar), Ringlängen und Umrechnungen.

## ARMOPEX

Referenz: Katalog APX, 18.05.2026 (identisch mit `site/armopex/docs/catalog.pdf`; [bruggpipes.com](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/01-nah-und-fernwaerme/armopex/dokumentation/APX_18mai26_EN_1226.pdf)), [TDS ARMOPEX Febr. 2026](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/01-nah-und-fernwaerme/armopex/dokumentation/technical_datasheet_ARMOPEX_Febr26.pdf), [Montageanleitung Aug. 2026](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/01-nah-und-fernwaerme/armopex/montageanleitungen/ARMOPEX_MA_D-E-F-I_Aug26.pdf), [Produktseite US](https://www.bruggpipes.com/us/armopex/).

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| R1 | Range-Tabelle, alle Dokumente | Min. Biegeradius 0.55 / 0.60 / 0.65 / 0.75 / 1.00 / 1.10 / 1.40 m | Katalog: gleich. US-TDS Febr. 2026: 2.6 ft (0.8 m) / 3.0 (0.9) / 3.3 (1.0) / 3.5 (1.1) / 4.0 (1.2) / 4.0 (1.2) / 4.5 (1.4) | Katalog APX 9.115 (lokal); TDS Febr. 2026 (WF) | A | Zwei BRUGG-Quellen widersprechen sich; wir verwenden die kleineren Werte der neueren. Vom Werk bestätigen lassen, welche Radien für die in den USA gefertigten Rohre gelten. |
| R2 | `src/armopex.html` Z. 128, Kachel «Why ARMOPEX» | 2.7 ft (0.8 m); «from 2.7 ft in size 40/91» | 1.9 ft (0.55 m) in der Range-Tabelle derselben Seite, USP, Product Information, Anleitung | eigene Seite, Katalog APX 9.115 | B | **Korrigiert** auf 1.9 ft (0.55 m) (Commit 7e13a9a). Falls das Werk bei R1 die TDS-Werte bestätigt, sind Tabelle und alle Dokumente zu ändern. |
| R3 | Seite «Pressure and temperature», Einleitung | «allows more than the system rating at every temperature» | Eigene Tabelle: 50 Jahre bei 185 °F = 171 psi (11.8 bar), unter 174 psi (12 bar) | Katalog APX 9.110 (lokal) | B | Satz ändern, z. B. «… for a service life of 30 years». |
| R4 | Seite («Male thread 1¼ in to 4 in»), TDS Z. 198, Product Information, Guide Spec 2.x C, Übersichtskarte | Anschlussgrössen 1¼" bis 4" für Typen 40/91 bis 125/182 | 40 → 1¼", 50 → 1½", 63 → 2", 75 → 2½", 90 → 3", 110 → 4", 125 → 5" | Katalog APX 9.370 (lokal) | B | «1¼ in to 5 in» schreiben oder 125/182 ausnehmen, falls 5" in Nordamerika nicht geliefert wird. |
| R5 | Seite Operating data und «Service life» | 30 Jahre (TR4) | Katalog APX 9.100 «over 50 years», APX 9.110 «at least 30 years»; US-Seite «over 50 years» | Katalog (lokal), [Produktseite US](https://www.bruggpipes.com/us/armopex/) (WF) | C | Unsere Angabe ist die vorsichtige. Frage ans Werk, welche Aussage gilt. |
| R6 | Range-Tabelle, 40/91 Max. coil length | 1,400 ft (427 m) | 400 m | Katalog APX 9.115 (lokal) | C | Als NA-Ring deklariert, liegt aber 6.8 % über der Kataloglänge (Toleranz ±5 %); vom Werk Joliet bestätigen lassen. |
| R7 | Seite Installation, Schritt 1 | «Mark the jacket 10¼ in (26 cm) from the end» | 23 cm + 3 cm, Beispiel für 90/162 | Montageanleitung S. 6 (WF), eigene US-Anleitung S. 6 | C | «(example 90/162)» ergänzen oder klären, ob das Mass für alle Grössen gilt. |

Geprüft und in Ordnung: Rohrmasse, Volumen, Gewichte, R-Werte (aus den U-Werten des Katalogs), zulässige Drücke 10 / 30 / 50 Jahre mit allen psi-Umrechnungen, Sicherheitsfaktoren, Profil TR4, Grabentabelle, Sandbett, Überdeckung, Montageschritte der Klemmverbindung.

## BIOFLEX

Referenz: [Broschüre Biogas Technology 12/2025](https://www.bruggpipes.com/fileadmin/user_upload/BIOGAS_A5_24S_EN_dez25.pdf), [Produktseite US](https://www.bruggpipes.com/us/biogas-digester-heating-bioflex/). Auf bruggpipes.com gibt es weder Datenblatt noch US-Montageanleitung für BIOFLEX.

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| B1 | `site/bioflex/docs/installation-manual.pdf`; Seite Range (Artikel 1014623, 3001102) | Keine Montageschritte für den Dichtungseinsatz WD 85-94 | M8 max. 10 Nm (7.4 ft·lb), im Uhrzeigersinn in mehreren Durchgängen, nach zwei Stunden nachziehen | Broschüre S. 15 / BGT 1.706 (WF) | B | Wir verkaufen die Variante «BRUGG complete» mit Dichtungseinsatz, die Anleitung deckt nur «wall seal by the client». Schritt mit Drehmoment ergänzen. |
| B2 | Seite, TDS, USP | «Up to 50 % more heat transfer surface» | Broschüre: «up to 50 %». US-Seite: 40 % an einer Stelle, «up to 150 %» und «150 % higher direct heat transfer» an anderer | Broschüre S. 5 (WF); Produktseite US (WF) | C | Unser Wert entspricht der Broschüre. Dem Marketing die Widersprüche auf bruggpipes.com/us melden. |
| B3 | Seite Kennzahl | «1,000+ digesters» | US-Seite nennt «over 600 digesters» und «1000+ digesters» | Produktseite US (WF) | C | Eine Zahl vom Werk bestätigen lassen. |
| B4 | TDS S. 3 Installation layout | Erste und letzte Halterung max. 12 in (0.3 m) vom Abschluss | Erste und letzte Halterung 1.3 m ab Kernbohrungsmitte; Halterabstand ca. 1.00 m | Broschüre BGT 1.700 (WF) | C | Andere Bezugspunkte (US Installation Guide gegen europäische Broschüre). Klären, ob beide Regeln für die NPT-Ausführung stimmen. |
| B5 | TDS S. 3 Operating limits | Max. Betriebsdruck, max. Temperatur, min. Biegeradius: «on request» | nirgends auf bruggpipes.com angegeben | Broschüre, Produktseite (WF) | C | Grenzwerte vom Werk einholen; ohne sie fehlt dem Submittal die wichtigste Angabe. |

Geprüft und in Ordnung: 60 / 66 mm, DN 50, 1.4404 / 1.4301, 70 mm Versatz Typ B, Kernbohrung 150 mm, Halterabstand 1.0 m, Prüfdruck 5 bar, 65 W/(m·K) = 37.6 BTU/(h·ft·°F), 100 kW = 341,000 BTU/h, alle Längenumrechnungen, Konstanten des Sizing-Tools gegen das eigene TDS. Nicht verifizierbar auf bruggpipes.com: Gewicht 1.08 kg/m, Wanddicke 0.5 mm, Ringlänge 150 m, Installationszeiten 8 / 80 / 120 h.

## SECON-X

Referenz: [Data Sheet 2025](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/03-industrie/07-secon-x/dokumentation/SECON-X_Data_Sheet_2025.pdf), [Produktseite US](https://www.bruggpipes.com/us/secon-x-fuel-pipe-with-monitoring/).

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| S1 | `site/secon-x/docs/product-information.pdf` Z. 178, Guide Spec Tabellenfuss | 0.67 gal/ft (8.4 l/m) | Seite: 0.68 gal/ft (8.4 × 0.0805 = 0.676) | eigene Seite | C | In Product Information und Guide Spec 0.68 schreiben, wie auf der Seite begründet. |
| S2 | Seite, Fusszeile der Tabelle | «SECON-X Data Sheet (edition mark US 02/22)» | Datei auf bruggpipes.com heisst «Data_Sheet_2025»; Werte gleich | Data Sheet 2025 (WF) | C | Prüfen, ob die Ausgabe 2025 im Download liegt, und die Ausgabe gleich benennen. |

Geprüft und in Ordnung: alle Durchmesser, Biegeradien, Gewichte, Volumen, 145 / 50 psig, Sekundärrohr 50 / 5 psig, Vakuum −0.6 bar, −13 bis +122 °F, 316L, PA/LDPE, UL 971A, EN 15940, Sandbett 10 cm und Korn < 2 mm (Technical Details, lokal).

## FLEXWELL-HL

Referenz: [Data Sheet 2025](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/03-industrie/04-flexwell-hl/dokumentation/FLEXWELL_Data_Sheet_2025.pdf), [Installation Instructions US, 16.03.2022](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/03-industrie/04-flexwell-hl/montageanleitung/FLEXWELL_HL_MA_US_16mrz22.pdf), [Produktseite US](https://www.bruggpipes.com/us/flexwell-hl/).

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| F1 | Seite Operating data, TDS, Product Information, USP, Guide Spec, Übersichtskarte | −58 °F bis +140 °F (−50 °C bis +60 °C) | Data Sheet und US-Seite: gleich. Installation Instructions: Betriebstemperatur −13 °F bis +122 °F | Installation Instructions S. 8 (WF) | A | BRUGG-Quellen widersprechen sich beim Temperaturbereich. Vom Werk klären lassen, bevor der Bereich in Submittals verwendet wird. |
| F2 | Range-Tabelle, Gewicht | 2.0 / 2.6 / 6.1 lb/ft (2.9 / 3.8 / 9.0 kg/m) für HL 48/71, 60/83, 98/134 | Data Sheet: gleich. US-Seite: 3.8 / 4.8 / 11 kg/m | Produktseite US (WF) | B | Frage ans Werk, welche Gewichte gelten. |
| F3 | Range-Tabelle, HL 48/71, Min. bending radius | 26 in (650 mm) | Data Sheet: 26 in. Installation Instructions: 24 in; empfohlener Radius im Erdreich 40 / 47 / 59 / 80 in | Installation Instructions S. 8 (WF) | B | Unser Wert ist der grössere. Den empfohlenen Verlegeradius im Erdreich aufnehmen. |
| F4 | Seite Downloads; Guide Spec, Specifier Note Z. 190 («Trench dimensions, bedding material, cover and support spacing are not given») | keine Montageanleitung, keine Verlegewerte | Gefälle mind. 1/8 in pro ft; Sand 4 in unter, 6 in über dem Rohr (bei Verkehr 8 in, Korn < 2 mm); Schellenabstand horizontal 47 / 60 / 65 / 70 in, vertikal 55 / 70 / 70 / 80 in; Drehmoment Fitting 22 / 33 / 37 lb·ft; Prüfung Primärrohr max. 100 ± 10 psig, Zwischenraum max. 6 ± 1 psig; Lagerung ≤ 120 °F | Installation Instructions S. 4–15 (WF) | B | Anleitung in die Downloads aufnehmen, Werte nach Prüfung am Original in Guide Spec und Schulungsteil 2 übernehmen. |
| F5 | Seite Operating data, LPG | «Up to 360 psig (25 bar)» | 25 bar = 362.6 psi; die US-Seite druckt 360 | Produktseite US (WF) | C | So belassen (Zitat) oder 362 psi wie bei CASAFLEX und PREMANT. |
| F6 | Seite, Fusszeilen | «FLEXWELL-HL Data Sheet, US 03/21» | Datei auf bruggpipes.com: «Data_Sheet_2025»; Werte gleich | Data Sheet 2025 (WF) | C | Ausgabe prüfen und gleich benennen. |

Geprüft und in Ordnung: Durchmesser, Volumen, Biegeradien HL 30/48, 60/83, 98/134, 145 psig, Vakuum −8.7 psi, 2 h nach UL 1369, 3,000 ft (914 m), 17 ft Tidenhub, 316L, LDPE, EN 15940.

## INDUCON

Referenz: Betriebsanleitung INDUCON vom 14.01.2026 (BRUGG-Original im Repo, `site/inducon/docs/operating-instructions.pdf`), [Produktseite EN](https://www.bruggpipes.com/en/inducon/), [Broschüre](https://www.bruggpipes.com/fileadmin/user_upload/bilder/produkte/01-nah-und-fernwaerme/05-premant/muffen/Inducon_en.pdf). Seite und Broschüre auf bruggpipes.com enthalten keine Zahlen.

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| I1 | Seite «Power on North American job sites», TDS Z. 77, US-Anleitung Z. 69, Academy | 60 Hz liegt ausserhalb der Spezifikation 50 Hz ± 3 %; Frequenzumformer nötig | Technische Daten: 230 V AC / 50 ± 3 % Hz. CE-Konformitätserklärung derselben Anleitung: «supply 220 – 240 V AC, 50/60 Hz» | Betriebsanleitung Z. 81 und CE-Erklärung (lokal) | B | Die Anleitung widerspricht sich. Vom Werk schriftlich klären lassen, ob der WG-2.0 an 60 Hz läuft; das entscheidet, ob der Frequenzumformer (ca. 165 lb) nötig ist. |
| I2 | Seite PREMANT, INDUCON-Block | «230 V, run from a power generator with a 16 A outlet» | INDUCON-Seite nennt zusätzlich 50 Hz und das 60-Hz-Thema | eigene INDUCON-Seite | C | Auf der PREMANT-Seite auf den Abschnitt «Power on North American job sites» verweisen. |
| I3 | Seite «Three ways to close a joint» | «about 10 % more installation time» | keine Angabe | [Produktseite EN](https://www.bruggpipes.com/en/inducon/), Broschüre (WF) | C | Quelle nennen oder streichen. Nicht verifizierbar. |

Geprüft und in Ordnung gegen die Betriebsanleitung: 9 kg (19.8 lb), 215 × 250 × 440 mm, 25–100 kHz, 150–270 V, 35–50 °C, 0.2 bar über 3 Minuten, 5.5 kW und 16 A, EN 489-1:2019, FW 603, Mantelrohr 90–1200 mm.

## Übersichtsseite

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| O1 | `data/groups/armopex.json` Z. 191, Karte ARMOPEX | Sizes 1¼" to 4" · 40 to 125 mm | 125 mm hat 5" Gewinde | Katalog APX 9.370 (lokal) | B | Wie R4. |
| O2 | Karte SECON-X | Sizes 1" to 3" · DN 25 to DN 80; Pressure 145 psig | 3"-Rohr hat Nennweite 4" (DN 100) und 50 psig | Data Sheet 2025 (WF), eigene Produktseite | B | «DN 25 to DN 100» und «145 psig (3": 50 psig)». |
| O3 | Finder-Karte CALPEX | «203 °F continuous» | Eigenes TDS: dauernd 176 °F (80 °C), maximal 203 °F gleitend | TDS S. 1 | B | Am 7.12.2026 gemeldet, steht noch. «176 °F continuous, 203 °F maximum». |
| O4 | Karte CALPEX | Sizes ¾" to 5½" · 25 to 140 mm | ¾" ASTM entspricht 22 mm; 25–140 mm ist die metrische Reihe | TDS | C | «¾" to 2" ASTM; 25 to 140 mm metric». |
| O5 | Finder-Karte ISOBRUGG | 752 °F, bis 928 psi (PN 64), ¾" bis 40" | auf bruggpipes.com/us nicht gefunden | – | C | Umrechnungen stimmen (400 °C, 64 bar). Werte nicht verifizierbar; Quelle hinterlegen. |

## Konfigurator

| Nr. | Stelle bei uns | Unser Wert | Referenzwert | Quelle | Grad | Vorschlag |
|---|---|---|---|---|---|---|
| K1 | `data/products.json` premant/uno: `limits.pPsi` 362, keine `rowLimits`; `configurator.js` `pLimitPsi` | Der Konfigurator schlägt PREMANT 24" bis 40" bis 362 psi vor | 16 bar (232 psi) für DN 600–800 bei 120 °C | Katalog PRE 6.115 (lokal) | A | `rowLimits` für 24", 28", 32" (und nach Werksbestätigung 36", 40") mit `pPsi` 232. |
| K2 | `data/products.json` calpex: `tContF` 203; `src/bioflex-sizing.html` `if(tin>95)` | CALPEX wird bis 203 °F Vorlauf dauernd vorgeschlagen | Dauernd 176 °F (80 °C), maximal 203 °F gleitend | eigenes TDS S. 1 | B | `tContF` 176 und `tPeakF` 203, oder Hinweis im Ergebnis ab 176 °F. |
| K3 | `data/products.json` shipping/armopex | Lkw-Zahl nach CALPEX-Ladeliste | keine ARMOPEX-Ladeliste | Hinweistext «to be confirmed» | C | Ladeliste vom Werk Joliet bestätigen lassen. |

Geprüft und in Ordnung: Einheitenfaktoren (psi, MBH, gpm, Pa/m in psi/100 ft), Stoffwerte Wasser, Reibungsformel, Grenzwerte CASAFLEX (4" mit 232 psi, 2 × 2" mit 266 °F) und ARMOPEX, Zuordnung der Manteldurchmesser zur Ladeliste (Toleranz 0.03 in, deckt 5.03 / 5.04).

## Kontaktseite und Academy

Kontaktseite: keine technischen Abweichungen; Telefonnummern und Zuständigkeiten gemäss Vorgaben. Academy: Bibliothek und INDUCON-Kurs stimmen mit den Produktseiten überein. Der CAS-Kurs wurde nur auf Umrechnungen geprüft (keine Fehler); für seine Inhalte gibt es keine öffentliche BRUGG-Referenz.

## Selbst korrigiert auf `bot/tech`

| Commit | Produktgruppe | Änderung |
|---|---|---|
| b33c64c | CALPEX | `data/products.json`: Gewicht 1.00"/3.66" 0.8 → 0.9 lb/ft; Manteldurchmesser 128 mm 5.03 → 5.04 in (3 Typen). Build erfolgreich. |
| 7e13a9a | ARMOPEX | `src/armopex.html`: Kachel Biegeradius 2.7 ft (0.8 m) → 1.9 ft (0.55 m), wie Tabelle und Katalog. Build erfolgreich. |

## Nicht gelesen oder nicht verifiziert

- [SECON-X Installation Recommendations](https://www.bruggpipes.com/fileadmin/user_upload/downloads/produkte/03-industrie/07-secon-x/montageanleitung/secon-x-installation-recommendations.pdf): PDF ohne maschinenlesbaren Text (Scan). Nicht verifiziert.
- CASAFLEX Montageanleitungen [PN 25](https://www.bruggpipes.com/fileadmin/user_upload/downloads/nah-und-fernwaerme/Montageanleitungen/CFL_MA_DN20-DN80_PN_25_jan26.pdf), [DN 100](https://www.bruggpipes.com/fileadmin/user_upload/downloads/nah-und-fernwaerme/Montageanleitungen/CFL_MA_DN100_D-E_jan26.pdf), [DUO](https://www.bruggpipes.com/fileadmin/user_upload/downloads/nah-und-fernwaerme/Montageanleitungen/CFL_D-E_neu_Aug24.pdf): nicht abgerufen.
- CALPEX Zubehöranleitungen (Muffen, Schalen, Verteilschacht, Presswerkzeug, Elektroschweissmuffe usw.): unsere `manual-02` bis `manual-11` nur auf Umrechnungen geprüft, nicht gegen die Originale.
- ARMOPEX Whitepaper, alle Zertifikate und EPD, UL-Zertifikat SECON-X/FLEXWELL-HL, PREMANT-Flyer, [UNLINCON Rev. C](https://www.bruggpipes.com/fileadmin/user_upload/bilder/produkte/01-nah-und-fernwaerme/05-premant/PRE_Unvernetzte_Schrumpfmuffe_UNLINCON_Mar26_Rev_C.pdf): nicht abgerufen.
- Deutsche Seiten (/de/): nicht abgerufen; US- und EN-Quellen reichten für die Vergleiche.
- Videos: Beschreibungen und Laufzeiten nur gegen die Seiten abgeglichen, Tonspur nicht geprüft.
- Projektdokumente «CALPEX corrections December 2026» und «PREMANT corrections December 2026»: in dieser Sitzung nicht lesbar.

## Status nach Umsetzung (9. Dezember 2026, Auftrag «setze alles um»)

Umgesetzt wurde, was ein als Text lesbares Original belegt (Quellen «lokal» oder eigenes TDS / Guide Spec). Was nur auf WebFetch (WF) oder auf zwei widersprüchlichen BRUGG-Quellen beruht, bleibt offen. PDF unter `site/<produkt>/docs` wurden nicht verändert; dafür gibt es keine Quelldateien im Repo.

| Nr. | Status | Was |
|---|---|---|
| P1, K1 | umgesetzt (10fb3ba) | Seite, Übersichtskarte, Finder: «232 to 580 psi» mit Fussnote der drei Stufen. Konfigurator: 580 psi bis 12", 362 psi 14" bis 20", 232 psi 24" bis 32". 36" und 40": unser TDS nennt keinen Druck («confirmed per project»), darum «on request» und im Konfigurator nicht vorgeschlagen, mit Hinweis «contact BRUGG Pipes». |
| P2, P3, P4 | offen (Werk) | Wasserinhalt DN 25 im Katalog, Daten DN 900 / 1000, DUO DN 250. |
| I2 | umgesetzt (1925aa7) | PREMANT-Seite, INDUCON-Block: «230 V, 50 Hz», Verweis auf den Abschnitt zur Stromversorgung. |
| C1, C2 | offen (Werk) | Ringlängen, Mantel 202 / 210 mm. |
| C3 | Produkt-Chat | Kostenvergleich-PDF 115 m → 114 m. |
| C4 | offen (Werk) | Hinweis unter 5 °C beruht nur auf (WF). |
| X1, X2, X7, X9, X10 | offen (Werk) | Biegeradien, Gewichte, 200 / 203 °F, 88 / 90 %, Graben DUO: nur (WF) gegen unser TDS. |
| X3 | offen (Owner) | 1.00"/3.66": 0.65 oder 0.70 m. |
| X4, X5 | umgesetzt (b33c64c) | 0.9 lb/ft; 5.04 in. |
| X6 | Produkt-Chat | Fusswerte in `manual-01.pdf` aufrunden. Die Seite selbst rundet bereits auf. |
| X8 | offen (Werk) | Kälte- und Pressfitting-Regeln beruhen nur auf (WF). Im Prompt als Prüfauftrag erwähnt. |
| X11 | offen | Datumszeile folgt nach Entscheid X3. |
| K2, O3 | umgesetzt (4762ad4) | CALPEX dauernd 176 °F (80 °C), maximal 203 °F (95 °C): Finder-Karte, Übersichtskarte, Konfigurator (`tContF` 176, `tPeakF` 203), BIOFLEX-Sizing-Tool (Grenze 80 °C) und BIOFLEX-Seite. Neu nimmt der Konfigurator die Druckstufe bei der Spitzentemperatur, wenn eine eingegeben ist. |
| O4 | umgesetzt (9b2b969) | CALPEX-Karte: «¾" to 2" ASTM» / «25 to 140 mm metric». |
| R1 | offen (Werk) | Biegeradien Katalog gegen US-TDS. |
| R2 | umgesetzt (7e13a9a) | Kachel 1.9 ft (0.55 m). |
| R3 | umgesetzt (9c6f8cf) | Satz neu: «Permissible pressure of the reinforced carrier pipe, from the ARMOPEX catalog. The system is rated at 174 psi (12 bar), 185 °F (85 °C) continuous. For 50 years at 185 °F the table gives 171 psi (11.8 bar).» |
| R4, O1 | offen (Owner) | 5"-Anschluss für 125/182 in Nordamerika? |
| R5, R6, R7 | offen (Werk) | Lebensdauer 30 / 50 Jahre, Ringlänge 427 m, Abisoliermass je Grösse. |
| B1 bis B5 | offen (Werk) | BIOFLEX unverändert. |
| S1 | Produkt-Chat | 0.67 → 0.68 gal/ft in Product Information und Guide Spec. |
| S2, F6 | offen | Ausgabestand der Datenblätter (lokal US 02/22 und US 03/21; bruggpipes.com «2025»). |
| O2 | umgesetzt (35c1ae9) | SECON-X-Karte: «145 psig (3": 50 psig)» / «10 bar (3": 3.5 bar)», «DN 25 to DN 100»; Finder «145 psig (3 in: 50 psig)». |
| F1 bis F5 | offen (Werk) | FLEXWELL-HL unverändert. |
| I1, I3 | offen (Werk) | 60 Hz, «10 % more installation time». |
| O5, K3 | offen | ISOBRUGG-Werte, ARMOPEX-Ladeliste. |

Konfigurator-Prüfung nach den Änderungen: `tools/check_calc.js` unverändert in Ordnung; `tools/test_cfg.py` (auf Port 8771 ausgeführt) ohne Fehler (ISSUES 0). Zusatzfälle: 180 °F Vorlauf schliesst CALPEX aus («supply temperature above 176 °F (80 °C)»); 170 °F mit Spitze 200 °F und 90 psi schliesst CALPEX wegen der Druckstufe aus; PREMANT UNO bei 300 psi bis 20", bei 400 psi bis 12", ohne Druckangabe bis 32".

Folge, die der Owner kennen sollte: Der Finder steht beim Start auf 180 °F. CALPEX erscheint dort jetzt als «Short-term peak only», nicht mehr als «Suitable».

## Prompts für die Produkt-Chats

**CALPEX**

> Bitte korrigiere in der CALPEX Installation Manual «General Installation» (manual-01, Stand 16.11.2026) die Tabelle «Minimum bend radius»: Die Fusswerte müssen aus dem metrischen Wert aufgerundet sein, wie im TDS vom 6.12.2026 («feet are rounded up»). Neu: 0.50 m = 1.7 ft (statt 1.6), 0.55 m = 1.9 ft (statt 1.8), 0.65 m = 2.2 ft (statt 2.1), 0.80 m = 2.7 ft (statt 2.6), 1.10 m = 3.7 ft (statt 3.6), 1.20 m = 4.0 ft (statt 3.9). Manteldurchmesser 128 mm = 5.04 in (statt 5.03) in Graben- und Radiustabelle. Stand in Kopf- und Quellenzeile auf das TDS vom 6.12.2026 nachführen. Typ 1.00"/3.66": Die Anleitung nennt 0.70 m, TDS und Guide Spec 0.65 m; diesen Wert erst ändern, wenn Pirmin entschieden hat. Prüfe ausserdem am Original der BRUGG-Montageanleitung CPX (Dez. 2026), ob diese Regeln fehlen, und ergänze sie mit °F: Ringe mindestens 24 h im beheizten Raum lagern; unter +10 °C Mantel im Biegebereich handwarm vorwärmen; Pressfittings nur zwischen −10 °C und +45 °C; unter 0 °C Mantel vor dem Schneiden auf 20 bis 30 °C vorwärmen.

**CASAFLEX**

> Bitte korrigiere im Dokument «USP 1.1 Cost Calculation» (CASAFLEX) an allen drei Stellen «375 ft (115 m)» auf «375 ft (114 m)»; 375 ft sind 114.3 m, die Produktseite schreibt 114 m.

**SECON-X**

> Bitte korrigiere in der SECON-X Product Information (Tabelle der Grössen) und in der Guide Specification (Fusszeile der Tabelle) das Volumen des Primärrohrs der Grösse 3": 8.4 l/m sind 0.68 gal/ft (statt 0.67), wie auf der Produktseite begründet.

**BIOFLEX**

> Bitte passe im BIOFLEX Technical Data Sheet (5.12.2026), Abschnitt «Connection to the heat source», die CALPEX-Zeile an das CALPEX-TDS an: «176 °F (80 °C) continuous, maximum 203 °F (95 °C)» statt «Up to 203 °F (95 °C)».

**PREMANT, ARMOPEX, FLEXWELL-HL, INDUCON:** keine Dokumentkorrektur aus diesem Audit; die offenen Punkte warten auf Antworten des Werks.

## Offene Fragen an den Owner

1. **PREMANT (P1, K1):** Drei Druckstufen sind umgesetzt. Offen: Welche Druckstufe gilt für DN 900 und DN 1000?
2. **CALPEX Biegeradien (X1):** Sind die kleineren Radien in unserem TDS vom 6.12.2026 vom Werk freigegeben? Das veröffentlichte TDS Febr. 2026 nennt deutlich grössere.
3. **CALPEX 1.00"/3.66" (X3):** 0.65 m oder 0.70 m?
4. **CALPEX Gewichte (X2), 200 gegen 203 °F (X7), 88 gegen 90 % (X9):** Welche Werte gelten, und soll das veröffentlichte TDS korrigiert werden?
5. **ARMOPEX Biegeradien (R1):** Katalog Mai 2026 (0.55 m) oder US-TDS Febr. 2026 (0.8 m)?
6. **ARMOPEX 125/182 (R4):** Wird der 5"-Anschluss in Nordamerika geliefert?
7. **FLEXWELL-HL Temperaturbereich (F1):** −58 bis +140 °F oder −13 bis +122 °F? Und welche Gewichte (F2)?
8. **FLEXWELL-HL Montageanleitung (F4):** Soll die US-Anleitung von 2022 in die Downloads und ihre Werte in die Guide Specification?
9. **INDUCON 60 Hz (I1):** Bestätigt das Werk den Betrieb an 60 Hz gemäss CE-Erklärung?
10. **BIOFLEX (B1, B5):** Montageschritt Dichtungseinsatz mit 10 Nm ergänzen? Welche Betriebsgrenzen (Druck, Temperatur, Biegeradius) dürfen wir nennen?
11. **CASAFLEX Ringlängen (C1) und Mantel 202 / 210 mm (C2):** Bestätigung vom Werk.
12. **CALPEX im Konfigurator (K2, O3):** umgesetzt (176 °F dauernd, 203 °F maximal).
