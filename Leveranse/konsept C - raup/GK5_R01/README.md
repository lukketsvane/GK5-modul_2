# RAUP · GK5 · R01
**7. desember 2026 — teknisk dokumentrevisjon, ikkje produksjonsfrigjeving.**

Start her. Denne mappa supplerer dei historiske dokumenta utan å endre dei. Ho er styrande for framføring og planlegging frå R01. Gamle manualar, CAD, stykk- og innkjøpslister er kjelder, ikkje frigjevne innkjøpsgrunnlag.

| Dokument | Bruk |
|---|---|
| [Teknisk spesifikasjon](TEKNISK_SPESIFIKASJON.md) | Variantval, korrigerte mål, avvik og kjelder |
| [Produktark](PRODUKTARK.md) / [A4-utgåve](PRODUKTARK_A4.html) | Framføring; opne HTML lokalt og skriv ut A4, 100 % |
| [Revidert stykkliste](BOM_R01.csv) | Variantspesifikke delar, sperrer og status |
| [Fysisk prøveplan](FYSISKE_PROVER.md) | Verkstad, testmetodar og frigjevingskriterium |
| [Prøvelogg](PROVELOGG.csv) | Tomme målefelt; ingen fysisk test er registrert som utført |
| [CAD-målingar](CAD_MALING.json) / [måleskript](kontroller_cad.py) | Attførbar kontroll av eksisterande STL og DXF |
| [Passformprøver](PASSFORMPROVER.scad) | Straumlause, parametriske prøveemne; må kalibrerast før bruk |

## Kva er hovudvarianten?
Raup Svart / Tupp (pressa eggekartong, kabeldriven 12 V spot) er dokumentert som hovudprosjekt i [HOVUDROLLE](../raup-svart/HOVUDROLLE.md). R01 vel difor denne som hovudvariant for GK5. Dette er ei dokumentavgjerd, ikkje ei stadfesting av kva som faktisk er bygd eller vil bli vist. H200-P (print), H200-F (fiber) og H200-TW (to lyskanalar) er separate utviklingsspor; 21700 er ein større parametrisk modell, ikkje ein H200-del.

**Stopp:** Ingen batteridrift, ladefunksjon, flimmerfridom, lysutbyte, tryggleik eller samsvar er fysisk validert i denne revisjonen. Framfør utan straum om relevant prøve ikkje er dokumentert; ved lysdemonstrasjon må komplett lågvoltssystem vere kontrollert av kvalifisert person. Ikkje kjøp eller monter sperra delar.

Kjeldegrunnlag: main ved commit `b767d53a4d345d3e64dced95eb1b0da2bf4ec17b`. Ingen originalfil er endra.
