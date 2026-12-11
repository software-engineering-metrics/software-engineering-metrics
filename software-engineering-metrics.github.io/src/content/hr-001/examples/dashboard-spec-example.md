# Primjer: specifikacija nadzorne ploče za nadzornu ploču metrika isporuke

Razrađena specifikacija nadzorne ploče, prema [temi 8.1, Oblikovanje inženjerske nadzorne ploče metrika](../chapters/08-01-oblikovanje-inzenjerske-nadzorne-ploce-metrika.md). Poanta je oblik: imenovana publika, mali broj pločica, iskren standard vizualizacije i navedeni ritam osvježavanja.

## Publika

Inženjersko vodstvo i tim platforme, pregledava se na dvotjednom pregledu isporuke. Nije namijenjena vrednovanju učinka pojedinaca.

## Pločice (redoslijedom prikaza)

1. **Učestalost postavljanja**, zadnja 4 tjedna, po timu. Linijski grafikon, tjedni intervali, os počinje od nule.
2. **Lead time za promjene**, medijan i 90. percentil, zadnja 4 tjedna. Stupčasti grafikon s prikazane obje serije, a ne samo medijan.
3. **Stopa neuspjeha promjena**, zadnja 4 tjedna, s dogovorenom definicijom "neuspjeha" tima povezanom s pločice.
4. **Vrijeme oporavka od neuspjelog postavljanja**, medijan, zadnja 4 tjedna.
5. **Preostali proračun pogrešaka**, tekući kvartal, po usluzi, kao postotak.

## Pravila vizualizacije

- Svaki grafikon trenda prikazuje najmanje osam podatkovnih točaka, nikad jednu snimku.
- Osi počinju od nule osim ako je iznimka dokumentirana na pločici.
- Postavljanja, incidenti i praznici označeni su na vremenskoj crti da čitatelj može razlikovati stvaran pomak od šuma.
- Bez dvostrukih osi, bez 3-D efekata, bez selektivno biranih vremenskih razdoblja.

## Ritam osvježavanja

Pločice iz cjevovoda (učestalost postavljanja, lead time) osvježavaju se svaki sat. Pločice iz incidenata (stopa neuspjeha promjena, vrijeme oporavka) osvježavaju se pri zatvaranju postmortema. Nadzorna ploča navodi vlastito vrijeme zadnjeg osvježavanja.

## Što ova nadzorna ploča namjerno isključuje

Brojeve commitova pojedinaca, brojeve pull requestova pojedinaca i linije koda. To su metrike aktivnosti s dobro dokumentiranom poviješću igranja i mjerenja truda umjesto ishoda (tema 3.4).
