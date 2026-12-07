# RAUP · Teknisk spesifikasjon
**R02 / 2026-12-07** · AHO Works 11.12.2026 · Konsept C · Ikkje frigjeven til produksjon

## 1. Variantregister og styrande prinsipp
Evidens: K = kjeldekode/prosjektert; G = direkte digital entitets-/vertexavlesing; R = tidlegare rapport; L = leverandørdata (R01-kjelde, ikkje ny leverandørstadfesting); V = revisjonsmål; U = uavklart. CAD viser modellert geometri, ikkje nødvendigvis toleransar, komponentytelse eller fysisk passform. Leverandørdata gjeld ein spesifikk del, ikkje den ferdige lampa. Alle måltal er mm om anna ikkje er oppgjeve.

| ID | Skal / konstruksjon | Lys og energi | Optikk | Stode |
|---|---|---|---|---|
| SVART-TUPP | P01, P02, P03 av pressa eggekartong; B01 avtakbar botn med to B02-feste | Føreslått Häfele Loox5 2093 833.72.055, 12 V DC, 1 W, 2700 K; ekstern 12 V/20 W forsyning + Mesh 833.74.650 | Ombrukt monitorark, CAD 0,30, råemne ca. 170 × 222 | Hovudvariant for framføring; verkstadstatus frå HOVUDROLLE, ikkje ny fysisk kontroll |
| H200-P | PLA-skal 2,5 nominelt; PETG-chassis/klips som første prøve | 1S 18650-modell; USB-C + 5 V regulering og 1-kanals dimming, 2700 K mål | Flat printa transparent PETG 0,80 | Mekanisk prototyp; elektrisk frigjeving sperra |
| H200-F | Støypt papirmasseskal 2,5 nominelt; aluminiumschassis som mål | Same elektriske utviklingskrav som H200-P | Boga 1,0 optisk film/plate etter DXF | Material- og produksjonskonsept; sperra |
| H200-TW | H200-geometrien som utgangspunkt | To kanalar 2200/3500 K, Ra >90 som mål; 4,05 V ladegrense berre utviklingsmål | Må spesifiserast og validerast separat | Ikkje frigjeven; nytt skjema, LED og drivar naudsynt |
| H240+ | Parametrisk grein ved H ≥240 | Modell Ø21,2 × 70,5 (21700); PCB-parameter 38 ×18 ×5,8; LED-berar 16 ×7 | Ikkje del av H200 eller Svart | Utanfor R02 |

Alias: S-TUPP = SVART-TUPP; H200-A = einskildkanalsfamilien H200-P/F; H200-B = H200-TW. P/F er føreslåtte material-/optikkpar, ikkje ufråvikelege fysiske koplingar. D1 = 07-F (1,0), D2 = 07-P (0,80); krysskombinasjon krev eigen prøve og variantmerking. D1/D2 er alternative, ikkje to lag.

## 2. Svart / Tupp — framføringsvarianten
Kjelder: [HOVUDROLLE](../raup-svart/HOVUDROLLE.md), [Verkstad](../raup-svart/delar/Verkstad.md), [innkjøp](../raup-svart/former/Materialinnkjop.csv), [formkontroll](../raup-svart/former/Kontroll.json), [D01-R2](../raup-svart/former/D01-R2/Kontroll.json), [printlogg](../raup-svart/print/Raup-svart-hovudprosjekt-A2-PLA.json).
- Form: P01 hovudskal, P02 returvegg, P03 underside av fri leppe. P02/P03 mål 3 mm tørre; leppe 44 mm over bordet. D01-R2-stempel og D02-matrise føreset 3 % krymp. D01-R2 har 6 mm fot, ikkje tidlegare 8 mm. D03/D04 formar retur/rand; D03 har halv rygg 6 mm, D04 formar 76,6 ×6,1 mm rand. Tre M6-stag. Verkstad viser til P02-formingskloss.stl som GK5-01 ikkje fann; stadfest rett fil/revisjon mot D03 før pressing. 0,9 mm mellombels støtte under P02 er ikkje endeleg bordklaring. D01-R2/D02 er oppgjevne som ferdig printa i kjelda; resten ikkje stadfesta her.
- Botn: B01-tupp med B02 ×2, B04 ×2, E04 kabelbru, M01 nedre filmlist, S02/E03 PA12, G02/G02b/G03 TPU. Åtte ballastskiver Ø30 × Ø10,5 × 2,5 og tre føter Ø12 ×2 er planlagde. To F01 M3 ×8 med N01-mutterar og to F04 rustfrie sikringspinnar Ø1,5 ×12; dei to skruane frigjer botnen ved fråkopla straum. Ikkje bland med H200 sine planlagde føter, ballastplate, USB-C eller batterivugge.
- Optikk: 0,30 mm er CAD-verdien; mål faktisk monitorark minst tre stader og identifiser materialet. Bruk verkstadmal; råemnet er ikkje ferdig utskjering. Ingen laserskjering av ukjend polymer.
- Lys: 833.72.055 er katalogført spot i sølvfarga utføring, 2700 K, 1 W, 12 V, Ra >90, nominelt 70 lm frå spotten (ikkje lampelysstraum), Ø39 ×19, monteringshol Ø35. Kontroll av E03 mot faktisk spot og variant/finish krevst. 833.74.650 er 20 W forsyningssett med Connect Mesh-fordelar; 20 W er forsyningskapasitet, ikkje lampas effekt. Leverandørdata frå katalog 2022, stadfest aktuell del og dokument før kjøp. Ekstern original forsyning; ikkje modifiser nettdelen.
- Totalhøgd, breidd, masse, lux, dimmeområde, overflatetemperatur og levetid: ikkje fastsette for denne varianten. Mål det fysiske eksemplaret. H200-tal skal ikkje overførast.

## 3. H200 — kjeldekontrollerte grensesnitt
Kjelder: [geometri](../cad/raup_geometri.py#L65-L88), [komponentar](../cad/raup_geometri.py#L797-L1018), [produksjon](../cad/raup_produksjon.py#L568-L581), [CAD-rapport](../kontroll/raup_CAD_verifisering.json), [manual](../INNKJOPSPLAN_OG_MONTERING.md), [historisk BOM](../kontroll/raup_BOM.csv), [innkjøp](../kontroll/raup_innkjopsliste.csv). Sjå CAD_MALING.json og kontroller_cad.py for R01 sin direkte STL/DXF-kontroll og CAD_ENTITETAR_R02.json for nye entitetsfunn.

| Del | Styrande R02-data | Merknad |
|---|---|---|
| 01 skal | H200 nominell totalhøgd 200; skalvegg mål 2,5; skal ca. 143 ×126 ×146 | CAD-rapport har lokal min. 1,17 i eitt snitt; rapportert zmax 201,26 mot diffusor-STL zmax 199,998. Faktisk høgd inkl. føter og vegg må målast. |
| 02 chassis | ca. 134,27 ×125,0 ×11,43 (rapport); registerklaring 0,40; diffusorspor 1,40 | PETG prototyp, aluminium framtidig; produksjonsprosess og passform ikkje frigjeven. |
| 03 ballast | S235JR 5,0, STL 109,23 ×112,92 ×5,00; historisk DXF berre til kontroll, ikkje skjering | Rapport har 108,43 ×113,38 ×5,46, ulik avgrensingsmetode/versjon må avklarast. STEP-vertex z 3,8–8,8; to r=1,7 flater. DXF har berre 2 Ø3,4 hol mot 3 i etiketten og manualen; dessutan er konturen eksportert før tre piedestallutsparingar. **STOPP: ikkje bruk DXF til skjering.** Sjå [ballast- og fotavvik](BALLAST_OG_FOT.md). Masse og fysisk tipping må målast. Ikkje bruk blyhagl. |
| 04 celle | CAD-lokalt Ø18,4 ×65,2; STEP r=9,2, akselengd 65,2; 22° rotasjon. Vuggekutt r=9,55 og lengd 67,2; kontaktrom ikkje påvist | Historisk filnamn raup_batteri_21700 er ikkje delenummer. Vernet celle og kontaktar må veljast og prøvast. |
| 05 PCB | Kort 32 ×14 ×1,6; STL inkl. kontakt og komponentar 32,55 ×14 ×4,70 lokalt; globalt 21,33 ×34,44 ×4,70 | 76° rotasjon. Rapportens 5,0 og manualens 4,8 er ikkje innkjøpsmål. Konvolutten er berre ein geometrisk modell, ikkje tilgjengeleg fri plass. Mål pluggar, loddepunkt, isolasjon, festing og kabelbøyeradius. |
| 06 LED-berar | 12 ×5,5 ×107,407; spor 8,2 breitt, effektiv djupn 0,9, lengd ca. 95,407 | 100 mm stripelengd i manualen passar ikkje rett i sporet. Vel dokumentert kappesteg og total montert lengd ≤95,4 minus kontakt-/kabelmargin, eller revider berar og chassis. 5 V / 2700 K / Ra ≥95 er mål, ikkje målt. |
| 07-F diffusor | 1,0 nominelt; DXF-kontur 139,543 ×194,000 (u 0–139,543, z 6–200); minste R 37,2 i rapport | Boga STL 103,789 ×45,937 ×193,994. 139,5 ×189 og rapportens B-rep-boks 106,33 ×48,46 ×196,52 er ikkje skjereformat. |
| 07-P diffusor | Flat STL 139,578 ×194,002 ×0,800, fire lag 0,20 | Transparent PETG som prøveval. 0,8/1,4 gir nominelt 0,30 klaring per side. 1,0/1,4 gir 0,20. Prøv faktisk bøy, kvitning, sprekk, hald og lys. |
| 08 filmklips | 1,60 mm nominelt spor; PETG/PA12 | Mjuk foring reduserer fri breidd; mål tjukkleik inkl. foring før bruk. |
| 12 føter | Fire planlagde Ø10,4 ×0,6 lommer (manual), men STEP har berre éi r=5,2 sylinderflate og kode har geometrisk vilkår | SJ5312 Ø12,7 ×3,5–3,6 passar ikkje nominell lomme. **STOPP:** stadfest faktisk antal/posisjon med CAD-kjerne, vel fot og revider understell; ingen 1,4 mm garantert skuggefuge. |

1,0- og 0,8-variantane har omtrent same flate kontur, men er ikkje same del. For 0,8 er nominell ytterfibertøying t/(2R) ≈1,08 %, for 1,0 ≈1,34 %. Reknestykket seier ikkje at materialet toler bøying. Svart sitt 0,30-ark har eiga form.

### 3.1 Elektrisk arkitektur — sperra for spenningssetjing
- 1S Li-ion med dokumentert celle/vern, temperaturkontroll, korrekt ladesystem, straumavgrensing, kortslutningsvern, polaritet, isolasjon mot stål og sikker mekanisk innfesting. Ingen uverna laus celle som direkte erstatning. Kontroll av verna celles lengd (inkl. pol) og kontaktvandring før CAD-revisjon. P1835J leverandør Ø18,6 ×69,1 (±0,2) er 3,9 mm lengre nominelt enn CAD og krev ny passform. Samsung 35E er ikkje dokumentert som ekvivalent verna pakke.
- H200-P/F: systemkrav 5 V LED med regulert utgang frå 1S gjennom eigna omformar, einskild kanal/dimming; kabeldrift/lading under bruk berre med dokumentert straumsti og temperatur. 4,05 V er ikkje godkjend ladegrense i R02. Adafruit 4755 har 38,1 ×33,02 mm kort og lastutgang ≤4,4 V; ikkje direkte erstatning. TP4056-/touchkort utan verifisert skjema, vern, straumsti og 5 V-regulering er ikkje frigjeve. Eksakt komponent, skjema, monteringskonvolutt, firmware, kabelplan og innkjøp står opne. H200-TW krev eiga tokanals løysing og optisk/elektrisk test.
- Historisk nominell 12,6 Wh (=3,6 V ×3,5 Ah) er eit overslag for modellert celleklasse, ikkje verifisert batteri. Ved 2,2 W er ideell øvre reknegrense 5,73 t utan tap, ikkje oppgjeven driftstid. LED-lengd og faktisk effekt må avklarast. 220 lm, 25–40 t, «flimmerfri» og ladegrense skal ikkje stå på produktarket.

## 4. Digital kontroll og avgrensingar
R01: direkte STL-vertexmåling med invers rotasjon for batteri (22°) og PCB (76°); DXF KUTT_1_1-polyline målt i filkoordinatar. STEP batterifil inneheld sylinder med radius 9,2; STEP-enheiter er mm. R02 har lese STEP-entitetar direkte for celle, PCB, flat diffusor, ballast og chassis samt DXF-kuttlag for begge konturar. STEP-vertexspenn er ikkje full B-rep-boks (t.d. batteriet sin diameter kjem frå sylinder, ikkje vertexspenn). R01 sine STL-målingar er bevarte uendra som historisk målesett; køyr begge kontrollskript frå repo. Full STEP-samanstilling er ikkje køyrd på nytt med CAD-kjerne. Tidlegare rapport seier 28 par, ingen registrerte kollisjonar, 489,6/594,8 g og 52,0/46,6° velteterskel i to modellscenario. Rapporten nyttar aluminium i begge scenario, ikkje printa PETG-chassis, og dekkjer ikkje reelle kontaktar, ledningar, plugg, føter, vern og avvikande diffusor. Dermed er ingen av tala fysisk dokumentasjon eller godkjend tryggleiks-/samsvarsprøve. Historisk temperaturauke 37 K ved 5 W er ein modell, ikkje måling. Rapporter òg veggavvik, masse og dei motstridande filboksane, ikkje «produksjonsklar». Slicetid og historiske kostnadsoverslag 476/335 kr er ikkje nye prisar eller komplett kostnad; innkjøp står på vent.

## 5. Leverandørkjelder (frå R01, datert 2026-12-07; ikkje ny ekstern stadfesting i R02)
- [Keeppower P1835J](https://www.keeppower.com/product/qr-code-protected-keeppower-p1835j-18650-3-7v-3500mah-battery-compliant-with-eu-battery-regulation-eu-2023-1542/): verna celle; kontroller spesifikk revisjon, dimensjon og dokumentasjon.
- [Adafruit 4755](https://www.adafruit.com/product/4755) og [fab-teikning s.25](https://www.mouser.com/datasheet/2/737/adafruit_bq24074_universal_usb_dc_solar_charger_br-2489958.pdf#page=25): 1,50 ×1,30 tommar PCB, maks 4,4 V last.
- [3M SJ5312](https://www.3mnorge.no/3M/no_NO/p/d/b5005035189/): Ø12,7 og høgd 3,5–3,6.
- [Häfele Loox5 katalog, spot s.101](https://m.manuals.plus/m/5b4de75edbc073037c0302f9c15718354b1e8088c7bc6c4f4fe4817609439be3.pdf#page=103) (tekstlesing; sidebilete ikkje tilgjengeleg) og [forsyningssett 833.74.650](https://store.tesoroenmaderas.com/inet/storefront/getpdf.php?recid=7348): katalogkopiar, ikkje fysisk delkontroll.

## 6. Frigjeving
Bruk [prøveplanen](FYSISKE_PROVER.md) og [avgjerdskortet](AHO_WORKS.md). Før sal: avklar gjeldande regelverk og relevante standardar med kvalifisert fagperson, mellom anna armaturtryggleik (EN IEC 60598-serien der relevant), EMC, batteri og materialkrav. Dokumenter teknisk fil, risikovurdering, aktuelle prøver og eventuell samsvarserklæring. Inga CE-merking, sertifisering eller godkjenning blir hevda for Raup.

**Styring av vidare CAD:** [BALLAST_OG_FOT.md](BALLAST_OG_FOT.md) er bindande sperre for H200. Originalane ligg urørte; det er ikkje laga ny skjerefil eller endra geometrien i R02.
