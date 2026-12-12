# Primer: specifikacija nadzorne plošče za metrike dostave

Izdelana specifikacija nadzorne plošče po
[temi 8.1, Zasnova nadzorne plošče inženirskih metrik](../chapters/08-01-zasnova-nadzorne-plosce-inzenirskih-metrik.md).
Bistvo je oblika: imenovano občinstvo, malo ploščic, pošten standard prikaza in
naveden ritem osveževanja.

## Občinstvo

Inženirsko vodstvo in ekipa platforme, pregled na dvotedenskem pregledu dostave.
Ni namenjena ocenjevanju uspešnosti posameznikov.

## Ploščice (v vrstnem redu prikaza)

1. **Pogostost uvajanja**, zadnji 4 tedni, po ekipah. Črtni graf s tedenskimi
   razredi, os se začne pri ničli.
2. **Lead time za spremembe**, mediana in 90. percentil, zadnji 4 tedni.
   Stolpčni graf z obema serijama, ne le mediano.
3. **Stopnja neuspešnih sprememb**, zadnji 4 tedni, z dogovorjeno definicijo
   »odpovedi« ekipe, povezano s ploščico.
4. **Čas okrevanja po neuspelem uvajanju**, mediana, zadnji 4 tedni.
5. **Preostali proračun napak**, tekoče četrtletje, po storitvah, v odstotkih.

## Pravila prikaza

- Vsak graf trenda kaže vsaj osem podatkovnih točk, nikoli enega posnetka.
- Osi se začnejo pri ničli, razen če je navedena izjema dokumentirana na
  ploščici.
- Uvajanja, incidenti in prazniki so označeni na časovnici, da bralec loči
  pravi premik od šuma.
- Brez dvojnih osi, brez 3-D učinkov, brez izbranih datumskih razponov.

## Ritem osveževanja

Ploščice iz cevovoda (pogostost uvajanja, lead time) se osvežujejo vsako uro.
Ploščice iz incidentov (stopnja neuspešnih sprememb, čas okrevanja) ob zaključku
pregleda po dogodku. Plošča navaja čas svoje zadnje osvežitve.

## Kaj ta plošča namerno izključuje

Števila commitov in pull requestov posameznikov ter vrstice kode. To so metrike
dejavnosti z dobro dokumentirano zgodovino izigravanja in merjenja truda
namesto izida (tema 3.4).
