# Pisanje: pisanje in urejanje tem

## Preden pišete

- Preberite [slogovna pravila](style-rules.md) in `spec/conventions.md` v
  korenu repozitorija.
- Preverite `spec/structure.md` v korenu repozitorija, kam tema sodi in kakšno
  številko naj ima.

## Pisanje nove teme

1. Izberite del in naslednjo prosto decimalno številko v njem. Oštevilčenje je
   neprekinjeno, zato nova tema navadno dobi naslednjo številko za zadnjo v
   svojem delu.
2. Ustvarite `locales/en-gb-oxendict/topics/PP-CC-slug.md` (predpona z
   vodilnimi ničlami in vezaji, na primer `02-01-...`) iz
   [predloge teme](chapter-template.md). Napišite jo v oxfordskem pravopisu
   (glejte `spec/oxford-spelling.md`); drugih treh različic nikoli ne urejajte
   neposredno.
3. Pišite po predlogi. Vsaka vsebinska tema potrebuje vse svoje razdelke:
   pregled, ključna načela, priporočila, kompromise (s tabelo), vprašanja za
   razpravo, pogled po sektorjih (startup, malo podjetje, veliko podjetje, javna
   uprava), primere (enega za veliko podjetje in enega za javno upravo),
   poslovno utemeljitev, protivzorce, petstopenjski model zrelosti, ideje za
   razpravo, ključne ugotovitve in vire.
4. Imenujte vzvod izigravanja. Vsaka družina metrik potrebuje izrecen odgovor na
   »kako ekipa naredi to številko lepo, ne da bi izboljšala, kar meri, in katero
   varovalo to ujame« (glejte temo 1.2).
5. Izraze definirajte ob prvi rabi. Ključnim pojmom ob prvi omembi dodajte
   povezave na Wikipedijo, le v prozi.
6. Na sorodne teme se sklicujte z decimalkami, na primer »(tema 2.1)«.
7. Temo dodajte v `spec/structure.md`.
8. Če uvod v del (N.0) našteva teme, tam dodajte alinejo.
9. Zaženite `python3 tools/localize.py`, da temo izpeljete v `en-001`,
   `en-gb` in `en-us`.
10. Zaženite `just nav`, nato `just test`.

## Urejanje obstoječe teme

- Ohranite vrstni red razdelkov in naslove. Testi preverjajo, da imajo vsebinske
  teme še vedno vsak zahtevani razdelek.
- Ohranite vrstične definicije, povezave na Wikipedijo, tabele in seznam virov,
  razen če se ureditev nanaša prav nanje.
- Ne uvajajte dolgih pomišljajev ali prepovedanih fraz. Če preoblikujete poved,
  jo preubesedite namesto vrivanja pomišljaja.
- Nato zaženite `python3 tools/localize.py`, da iz urejenega vira `en-gb-oxendict`
  znova izpeljete `en-001`, `en-gb` in `en-us`.

## Preimenovanje ali preštevilčenje

- Preimenujte datoteko v `locales/en-gb-oxendict/`, posodobite njen naslov
  `# N.M Title`, posodobite `spec/structure.md` in vsak navzkrižni sklic na
  staro številko.
- Zaženite `python3 tools/localize.py`, da datoteko preimenuje tudi v drugih
  treh različicah (vse štiri izpelje iz istih relativnih poti).
- Zaženite `just nav` in `just test`. Testi bodo opozorili na neskladje med
  naslovom H1 in imenom datoteke, vrzel v oštevilčenju, različico, ki se je
  odmaknila od vira, ali prekinjeno povezavo.

## Opomnik o tonu

Pišite kot izkušen sodelavec, ki želi, da bralec uspe. Toplo, preprosto,
neposredno in koristno. Kratke povedi. Brez mašil.
