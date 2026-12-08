# RAUP R04 / H200 — teknisk delta
## CAD
- Original samanstillingsblob 8f574cd0911e608bcc93704c2f49594ab9504197 frå main b767d53a4d345d3e64dced95eb1b0da2bf4ec17b. Åtte gyldige solidar, 28/28 par utan påvist volumoverlapp. Separat skal må flyttast +3 mm Z for å svare til montert posisjon. Falskt utslag ca. 735 mm³ ved separate eksportar er ikkje montert kollisjon.
- Ny 5 mm fasettert ballast: to Ø3,4 hol, to rektangulære utsparingar. STEP ny import bestått, volum 17 233,85396 mm³, ca. 135,3 g ved 7,85 g/cm³. 7/7 par utan påvist overlapp. Original splinevolum integrerer inkonsistent; triangulert original 17 232,68 mm³, ny 17 233,86. Boolean-differansane original minus ny 1,124 og ny minus original 0,619 mm³ (adaptive tal). Bruk kontur og geometri, ikkje historisk integrasjonstal.
- B-rep common, 0,01 mm³ rapporteringsterskel, ikkje produksjonstoleranse. Ingen overlapp er ikkje bevis på innføringsveg, hald eller fysisk passform.
## Batteri
- Sentrert QR P1835J maks dummy Ø18,9 ×69,4: ingen volumoverlapp, men 0,10 mm til chassis og 0,685 mm til skal. Sentrert 73,4 mm kontaktrom treff skalet med 0,032 mm³, 75,4 mm med 1,331 mm³. Testa M3-spiss z=12,7 treff sentrert celle ved hol 1 med 2,43 mm³.
- Sju plasseringar av Ø18,9 ×73,4 mm konvolutt testa. Beste av desse etter minste avstand er lokal (+0,5;−0,5;+1,5) mm relativt til sentrert modell, akse 22 grader. Ingen påvist overlapp mot dei testa delane eller skaft 1. Nominell minste avstand: skal 0,525 mm, chassis 1,185 mm, skaft 1,052 mm. Kontaktrom 2 mm per ende er hypotese; ikkje godkjend kontaktløysing.
- Avtakbart 209,65 mm³ prøveinnlegg er gyldig solid og utan påvist volumoverlapp mot dummy eller andre delar. Ikkje låst eller materialgodkjent. Berre straumlaus prøving med dummy; ikkje live celle.
## PCB og feste
- Adafruit 4755 forenkla kortboks 38,1 ×33,02 ×1,6 i modellert plassering treff skalet: 140,864 mm³, tessellert 140,896. Avvist som direkte erstatning. Vel dokumentert kompakt 5 V arkitektur eller ny mekanisk revisjon. Historisk PCB er plasshaldar.
- To M3-aksar har nominell gjennomgang; Ø7 ×0,5 skiver har 29,405 mm² ringstøtte kvar og mutterkonvolutt Ø6,4 ×2,4 går klar i testa posisjon. Tredje chassisposisjon ubrukt. Faktisk skruehovud, lengd, låsing, kantavstand, isolasjon og tiltrekking må avklarast. Socketkonvolutt treff sentrert celle ved begge hol: monter ballast før celle/dummy. Ikkje godkjend fastener-stack.
- Fire pålimte SJ5302 Ø7,9 ×2,2 har full modellert støtte; 0,05 mm testskivevolum 2,450835 mm³ kvar, ingen volumoverlapp med skal/chassis. Ingen nye lommer. Fysisk heft, planheit og tipping står att. Modellert høgd inkl. nominelle føter 202,2 mm, ikkje fysisk mål.
## Frigjeving
R04 lukkar digital kollisjonskontroll av original montert modell og ny ballast. Kontaktar, feste, faktisk elektronikk, innføringsveg, toleransar, fysisk stabilitet, varme og lys er ikkje validerte. Ingen laserskjering av stål eller spenningssetjing frå R04 åleine. Tupp er uendra.
