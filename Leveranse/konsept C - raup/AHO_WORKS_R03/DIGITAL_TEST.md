# R03 / faktisk utførte digitale kontrollar
- Windows core.autocrlf=true endra tekstfilbyte. I isolert klone vart 13 originalfiler skrivne frå git cat-file; R02 STEP/DXF og STL/DXF returnerte deretter 0. Ikkje endre historiske filer; køyr kontroller_git.py for byte-stabil kontroll.
- Lokal OpenSCAD: 12 separate STL-eksportar. Alle lukka, éin samanhengande komponent, positivt volum. To nye QR-dummyar 18,7×69,2 og 18,9×69,4. Ingen fysisk print eller passform.
- Lokal CadQuery/OpenCascade: ballast rekonstruert frå avlesne topp-/botnkonturar; direkte spline-ekstrudering forkasta etter integrasjonsavvik. Fasettert STEP round-trip og STL-nett bestått. Ny DXF-kontur, 5 lukka banar. Lokale kandidatar og PDF-ar er leverte som nedlastbar verkstadpakke i samtalen; binære eksportar er ikkje på denne greina.
- Fot: avlesen botnflate med trimma spline, linjer og boge; 4580 punkt. Fire nominelle fotkonvoluttar eksporterte til gyldig STEP lokalt. Ingen full volumkontroll mot chassis. 
- Tekstleg A4-produktark og to-siders verkstadkort vart eksporterte til PDF og visuelt kontrollerte lokalt. Biletbasert HTML bevart; fjernrendering av denne gav ikkje PDF.
- Fjern CAD-køyring hang ved oppstart og vart avbroten. Ingen full ny samanstillings- eller kollisjonsanalyse. Ingen fysisk prøve, sertifisering, innkjøps- eller produksjonsfrigjeving.
