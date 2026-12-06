# RAUP — GK5 / revidert dokumentasjon

**Rev. GK5-01 · 6. desember 2026 · framføring 7. desember 2026.** Dokumentrevisjon, ikkje produktgodkjenning. Kjeldene er frå main, commit b767d53a4d345d3e64dced95eb1b0da2bf4ec17b.

Dette tillegget er styrande for GK5. Originalane, CAD, produksjonsfiler og rapportar er bevarte uendra. Ved motstrid skal ein bruke variantspesifikasjonen her; ved uavklarte mål skal ein ikkje bestille, produsere eller spenningssetje på grunnlag av dette dokumentet åleine.

## Les i denne rekkjefølgja

- [Produktark — Raup Svart, hovudprosjekt](02_PRODUKTARK.md)
- [Produktark — H200-A, separat batterikonsept](02B_PRODUKTARK_H200.md)
- [Teknisk spesifikasjon og kjeldekritikk](01_TEKNISK_SPESIFIKASJON.md)
- [Variantdelt stykk- og innkjøpsliste](04_STYKKLISTE.csv)
- [Fysiske prøver og avgjerdspunkt](03_FYSISKE_PROVER.md)
- [Tom prøvelogg](05_PROVELOGG.csv)
- [Reproduserbar kjeldekontroll](06_kontroller_kjelder.py)

## Variantlås
| ID | Rolle | Kjelde | Status |
|---|---|---|---|
| S-TUPP | Raup Svart, hovudprosjekt til GK5 | [HOVUDROLLE](../raup-svart/HOVUDROLLE.md), [Verkstad](../raup-svart/delar/Verkstad.md), [Raup-tupp.step](../raup-svart/delar/Raup-tupp.step) | Dokumentert design og verkstadplan; faktisk ferdig montert lampe ikkje stadfesta |
| H200-A | Parametrisk 200 mm batterikonsept, enkel 2700 K kanal | [geometri](../cad/raup_geometri.py), [monteringsmanual](../INNKJOPSPLAN_OG_MONTERING.md), [CAD-samanstilling](../cad/raup_assembly.step) | Utviklingsvariant; elektrisk løysing uavklart |
| H200-B | Alternativ 2200/3500 K tokanals lys | [gammal CAD-BOM](../kontroll/raup_BOM.csv) | Berre tekstleg alternativ; ikkje godkjend elektrisk konstruksjon |
| H240+ | Parametrisk større variant | geometri, vilkår total_height_mm >= 240 | Kjeldekodegrein; inga stadfesting av eksport eller pasning |

H200-A har to alternative diffusorar D1 og D2, ikkje to lag som automatisk skal monterast saman. H200-B og H240+ skal ikkje framstillast som ferdige produkt.

## Før framføringa
Vis S-TUPP, dokumenter kva som faktisk er bygd og hald H200 som separat utviklingsspor. Dersom trygg funksjonsprøve ikkje er gjennomført, vis ei straumlaus samanstilling. Ingen av desse filene utgjer CE-merking, samsvarsfråsegn, laboratorierapport eller sertifikat.
