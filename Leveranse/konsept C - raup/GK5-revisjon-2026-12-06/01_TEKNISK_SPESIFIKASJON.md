# Raup — teknisk spesifikasjon
Rev. GK5-01 / 06.12.2026. Eining mm dersom ikkje anna er oppgjeve.

**Evidens:** K = kjeldekode/dokumentert design; G = direkte avlesing av eksport (avgrensa STEP-entitetar eller DXF-kuttkontur, ikkje full B-rep-køyring); R = eksisterande digital rapport, ikkje uavhengig rekna på nytt; V = valt revisjonsmål, ikkje påvist fysisk; U = uavklart. Ingen fysisk måling er utført i denne revisjonen.

## 1 / S-TUPP — hovudprosjekt
Styrande kjelder: [HOVUDROLLE](../raup-svart/HOVUDROLLE.md), [Verkstad](../raup-svart/delar/Verkstad.md), [Materialinnkjop](../raup-svart/former/Materialinnkjop.csv), [Raup-tupp.step](../raup-svart/delar/Raup-tupp.step). Den store STEP-samanstillinga er identifisert, men ikkje lasta inn i ein CAD-kjerne under revisjonen.

| Felt | Spesifikasjon / status |
|---|---|
| Skal | P01 pressa resirkulert eggekartong, P02 samanhengande returvegg, P03 hylle under leppa; P02/P03 siktar mot 3 mm tørre. K |
| Form | D01-R2 / D02 med tre M6-stag; D03 og D04 forming. 3 % krymp føresett, må målast. K |
| Leppa | Nominelt 44 mm over bord i montert posisjon; 0,9 mm mellombels støtte under P02 ved tørrmontering, ikkje oppgjeven som endeleg bordklaring. K |
| Botn | B01 avtakbar botnplate; to B02 limsko, to B04 skivehaldarar, E04 kabelbru, M01 nedre filmlist. To F01 M3 × 8 i N01-mutterar; to Ø1,5 × 12 rustfrie sikringspinnar. K |
| Ballast/føter | Åtte stålskiver Ø30 × Ø10,5 × 2,5; tre føter Ø12 × 2. K |
| Skjerm | Ombrukt optisk monitorark, CAD-nominelt 0,30 mm; om lag 170 × 222 som råemne + prøvestrimmel; faktisk kontur etter M01/tupp og fysisk tilpassing. K |
| Lys | Innkjøpskandidat Häfele Loox5 2093, 833.72.055, 12 V / 1 W / 2700 K, fabrikkleidning. K (innkjøpsliste; datablad, kjøpt del og merking ikkje stadfesta) |
| Straum/styring | Føreslege komplett Häfele Loox5 12 V / 20 W modell B, 833.74.650, med Connect Mesh-fordelar og nettleidning; kompatibilitet må stadfestast. K/U |
| Materiale botn | PETG etter materiallista, PLA til straumlaus prøvemontering; TPU G02/G02b/G03, PA12 SLS S02/E03. K; temperatur/hald U |
| Drift | Kabeldriven, ikkje batterivariant. Dimming planlagd via kompatibel styring. Ingen dokumentert lysstraum, levetid, driftstid, IP-grad, totalvekt eller godkjend elektrisk klasse. |
| Mål | Leppemål over; totalmål må takast frå korrekt tupp-STEP og ferdig tørka samanstilling, ikkje frå H200. U |

HOVUDROLLE rapporterer D01-R2 og D02 ferdig printa, andre delar som neste / planlagt; dette er kjeldestatus, ikkje uavhengig fysisk inspeksjon. D03/D04 og D01-R2 har eigne digitale kontrollar ([kontroll](../raup-svart/former/Kontroll.json), [R2](../raup-svart/former/D01-R2/Kontroll.json)). Verkstad.md viser til P02-formingskloss.stl som ikkje finst i den inspiserte mappa; avklar rett fil med D03 før produksjon.

## 2 / H200-A — separat batterikonsept
Styrande mekanisk kjelde: [raup_geometri.py](../cad/raup_geometri.py), [raup_produksjon.py](../cad/raup_produksjon.py), [CAD-rapport](../kontroll/raup_CAD_verifisering.json). Elektriske verdiar er eit val for vidare utvikling, ikkje stadfesta kompatibilitet.

| Pos | Revidert spesifikasjon |
|---|---|
| 01 | Nominell H200, 2,5 mm skalvegg; PLA-prototyp eller planlagd støypa fiber. Rapport har lokalt minimum 1,17 mm ved z=81,5, så ikkje jamt 2,5 mm overalt. Rapportert skal ca. 143,3 × 126,4 × 145,7; STEP-kontrollrad 143,81 × 126,97 × 146,13. Nominell høgd 200, rapportert zmax 201,26; mål frå bord med føter fysisk. K/R |
| 02 | Chassis ca. 134,27 × 125,0 × 11,43 (R), registerklaring 0,40 radialt, diffusorfotspor 1,40. Print PETG eller PLA til passprøve, planlagd serie i aluminium. K |
| 03 | S235 ballast nominelt 5,0; direkte STEP-vertex z 3,8–8,8 = 5,0 (G), tidlegare rapport 5,46 (R, inkonsistent). DXF inneheld to faktiske Ø3,4 KUTT_1_1-sirklar, sjølv om merking/manual seier tre; STEP har to r=1,7-sylinderflater. IKKJE frigje plate eller skrue-BOM før faktisk holmønster er samordna med chassis. G/U |
| 04 | 1S 18650, nominell CAD-kropp Ø18,4 × 65,2 (r=9,2; lokal akselengd 65,2 frå STEP-vertexar, G). Vuggekutt r=9,55, lengd 67,2 i kode; ingen garanti for ende-/fjørkontaktar. Det historiske filnamnet raup_batteri_21700.step/STL er eit felles ID, ikkje celletype. 3,6 V / 3500 mAh / 12,6 Wh er planmål. V |
| 05 | Drivarens nominelle PCB-parameter 32 × 14 × 4,8; faktisk eksport med USB-C-modell ca. 32,55 × 14 × 4,70 i lokalt koordinatsystem, og ca. 21,33 × 34,44 × 4,70 globalt rotert. Rapport 21,33 × 34,44 × 5,0 er ikkje alternativt kretskortmål. Reserver i tillegg plass til kabelplugg, kontaktar, isolasjon og monteringsklaring; verifiser fysisk. G/K/R |
| 06 | LED-berar aluminium 12 × 5,5 × 107,4 (R). Kode: 8,2 breitt spor, kuttevolum 1,4 djupt og plassert 0,2 inn frå front → nominelt 0,9 faktisk innskjering; kuttlengd led_h minus 12, ca. 95,4. Manualens 100 mm aktive stripe må kontrollerast mot sporlengd, loddepads og klipplengder; ikkje tving 100 mm inn. K/U |
| 06B | Revisjonsmål H200-A: éin fast 2700 K varmkvit 5 V COB-kanal, breidd 8, mål CRI ≥95 dersom dokumentert; 100 mm og ~2,2 W er kandidatverdiar, ikkje måling. H200-B er alternativ 2200/3500 K, CRI >90, frå eldre CAD-BOM. Ikkje påstå tokanals drift for H200-A. V/U |
| 07 D1 | Bøygd 1,0 mm CAD-monitorfilm; avvikla DXF KUTT_1_1 faktisk omkrinsbreidd 139,543 og høgd 194,0 (z=6–200), ikkje 189,0. Bruk kuttkontur, ikkje rektangel. Rapport Rmin 37,2, klaring 1,38. Ombruk 0,8–1,0 berre etter prøve; alternativ optisk PC etter material-ID og varmeprøve. G/R |
| 07 D2 | Flat printvariant 0,80 mm (STEP z=0–0,8; kjelda 4 × 0,20); nominell ~139,6 × 194,0. Bruk raup_diffusor_flat.step, raup_diffusor_flat_P1S.stl eller AMS3-3MF. Transparent PETG/PLA er kandidat; optisk funksjon, bøying, kviting og temperatur U. K/G |
| 08 | Filmklips nominelt 1,60 spor, mjuk foring etter prøve. D1/D2 har nominell total klaring i fotsporet 0,40/0,60 før toleransar. Ikkje legg fleire ark ukritisk i same spor. K |
| Feste | Magnet/friksjon, gjengeinnsatsar og 4 føter er forslag frå manual; kontroller faktisk holmønster og innfesting. U |

### Elektrisk grensesnitt — frigjevingsstopp
5 V LED-stripe kan ikkje føresetjast å fungere korrekt frå éi 3,6 V Li-ion-celle eller ein TP4056-ladar. Vel dokumentert, kompatibel 1S-vern/lading og straumveg, regulert 5 V utgang med tilstrekkeleg straum, og éin kanal dimming. Ladarsluttspenning og ladestraum må passe den konkrete cella; den eldre BOM-en si 4,05 V-grense er eit alternativt krav, ikkje stadfesta funksjon i eit generisk ladarkort. Avklar om bruk under lading er tillate; ikkje anta at TP4056 har load-sharing. Berre kvalifisert person skal byggje eller prøve elektrisk løysing. Keeppower P1835J (verna kandidat) og Samsung 35E (ikkje automatisk same vern/omslag/lengd) er ikkje mekanisk eller elektrisk utskiftbare utan kontroll. Bruk dokumentert verna celle/kompatibelt vern; ikkje test med laus ubeskytta celle eller kortslutning. Inga bestillingsfrigjeving for PCB, LED eller celle.

Driftstid frå 12,6 Wh / 2,2 W = 5,73 t ideelt dersom effekten er total batterilast; ved 0,3–0,5 W = 25,2–42 t ideelt. Dette er ikkje målt og inkluderer ikkje ukjent omformartap, styring, ladeslutt eller aldring. 220 lm er eit tidlegare stripeestimat, ikkje lysstraum ut av lampa. PWM >4 kHz, flimmerfriheit, CRI og berøringsstyring er ikkje stadfesta.

### Digital rapport — avgrensing
Rapporten oppgjev 28 testa par / null volumoverlapp for åtte idealiserte delar; ikkje verifikasjon av kabel, kontaktar, COTS, skruepasning eller nye variantar. Modellert veltevinkel 52,0° (papir) / 46,6° (PLA) med same aluminiumstettleik for chassis i begge rekningane. Ikkje overfør til printchassis eller S-TUPP. Massar 489,6/594,8 g og temperaturauke 37 K ved 5 W er historiske modelltal med uavklarte føresetnader, ikkje produktdata. Tidlegare prisar 476/335 kr er estimat, ikkje stadfesta tilbod eller kostnad for S-TUPP. Inga påstand om standardbestått, tryggleik, CE eller produksjonsklarheit.

## 3 / H200-B og H240+
H200-B: eksplisitt alternativ tokanals lys 2200/3500 K med CRI >90 og mogleg 4,05 V ladeslutt som dokumentert i den gamle CAD-BOM-en; krev eige elektrisk skjema, to lyskanalar, optisk blanding, kontrollstrategi og ny verifisering. Ikkje bruk produktarket til H200-A for B.

H240+: ved total_height_mm ≥ 240 vel kjeldekoden r=10,6, lengd 70,5 og PCB-parameter 38 × 18 × 5,8; LED-berarbreidd 16 og djupn 7. Desse er parameter for anna storleik; ingen identifisert godkjend H240+-eksport i denne leveransen. H200 sitt historiske 21700-filnamn skal stå urørt, og ny variant-ID skal nyttast i vidare eksport.

## 4 / Sporbar kjeldekontroll
- [geometri](../cad/raup_geometri.py): linje 75–87; 620–735; 780–835; 929–984; 1555–1599.
- [produksjon](../cad/raup_produksjon.py): 322–336 (DXF); 548–581 (materialtekst, tettleik, varme, variantvilkår); 636–681 (rapport).
- Direkte avlesne eksportar: [celle-STEP](../cad/raup_batteri_21700.step), [PCB-STEP](../cad/raup_drivar_pcb.step), [flat-STEP](../cad/raup_diffusor_flat.step), [ballast-STEP](../cad/raup_ballast.step), [diffusor-DXF](../produksjon/raup_diffusor_1til1.dxf), [ballast-DXF](../produksjon/raup_ballast_1til1.dxf). Metoden les avgrensa entitetar; han er ikkje full geometrisk toleranse-/kollisjonsanalyse.
- Historiske konfliktkjelder: [manual](../INNKJOPSPLAN_OG_MONTERING.md), [les meg](../LES_MEG_RAUP.md), [BOM](../kontroll/raup_BOM.csv), [innkjøpsliste](../kontroll/raup_innkjopsliste.csv), [digital rapport](../kontroll/raup_CAD_verifisering.json).
- Ingen CAD, DXF eller originalrapport er endra i revisjonen. Ny CAD-eksport skal ha ny fil-ID og ny verifikasjon dersom endringar vert gjennomførte.
