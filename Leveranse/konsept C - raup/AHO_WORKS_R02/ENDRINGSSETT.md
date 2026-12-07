# R02 / revisjonsspor
Kontroll 7.12.2026: main b767d53a4d345d3e64dced95eb1b0da2bf4ec17b; PR #13 fabf2e6387eb1f3eea303bb1027f1fcac8bc796e; PR #14 0b0bd310f92ca47f471d5404ed9df317c72c9797. Begge opne, same base, berre nye filer. PR #12 endrar Sveip, ikkje Raup. Andre synlege greiner har eldre hovudcommit enn #13/#14. Ingen original er endra.
| Tema | #13 GK5-01 | #14 R01 | R02-avgjerd |
|---|---|---|---|
| Variant | S-TUPP, H200-A/B, H240+ | SVART-TUPP, H200-P/F/TW, H240+ | R01-ID med eksplisitt alias og valfrie D1/D2-par |
| STEP | Direkte entitetskontroll, ballast 2 hol | Avgrensa STEP, STL og DXF | Begge metodar og målesett; nye STEP-/DXF-funn og sperre |
| Ballast | 2 hol mot 3 | 5 mm, STL-spenn | Bevar begge; påvist manglande eksport av utsparingar, ny CAD-plan |
| Fot | 4 føter frå manual | SJ5312 leverandøravvik | STEP berre 1 identifisert r5.2 flate; ingen fotfrigjeving |
| Leverandør | Kandidatar | P1835J, Adafruit, SJ5312, Häfele | Alle kjelder og mål bevarte; ingen ny innkjøpsfrigjeving |
| Produktark | To separate ark | Tupp Markdown og A4 HTML | Tupp A4/MD og eige H200-ark |
| Prøver | T01–T07, E01–E05 | V01–V12, SCAD | V01–V12 + V06B, skjerpa mekanikk; variantspesifikk tom logg, SCAD-utviding |
| Skript | STEP/DXF | STL/DXF og JSON | To separate kontrollskript, pinna filhashar og direkte entitetsnotat |
## Spor
- #13: https://github.com/lukketsvane/GK5-modul_2/pull/13
- #14: https://github.com/lukketsvane/GK5-modul_2/pull/14
- T01→V01/V03/V05; T02→V02; T03→V03/V06; T04→V05; T05→V04; T06→V06B; T07→V07; E01→V08; E02→V09; E03→V10; E04→V11; E05→V06/V08. Originale prøveplanar og historiske loggar blir liggjande i dei respektive PR-ane, ikkje overskrivne.
- CAD_MALING.json er identisk med R01-målesettet; kontroller_cad.py er same algoritme med oppdatert køyringssti. kontroller_step_dxf.py byggjer på GK5-01 med nye radius-, kuttlag- og hashkontrollar. Ingen ny full CAD-kjerne, slicer eller fysisk køyring.
- Endringssettet legg berre til denne mappa. CAD-endringane i BALLAST_OG_FOT.md er spesifisert, ikkje implementert.
