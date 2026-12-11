# Autorstvo: pisanje i uređivanje tema

## Prije pisanja

- Pročitajte [pravila stila](style-rules.md) i `spec/conventions.md` u korijenu repozitorija.
- Provjerite `spec/structure.md` u korijenu repozitorija da vidite gdje tema pripada i koji broj treba imati.

## Pisanje nove teme

1. Odaberite dio i sljedeći slobodni decimalni broj u tom dijelu. Numeriranje je neprekinuto, pa nova tema obično dobiva sljedeći broj nakon posljednje u svom dijelu.
2. Stvorite `locales/en-gb-oxendict/topics/PP-CC-slug.md` (prefiks s vodećim nulama, odvojen crticama, na primjer `02-01-...`) iz [predloška teme](chapter-template.md). Pišite oxfordskim pravopisom (vidi `spec/oxford-spelling.md`); nikad izravno ne uređujte ostale tri lokalizacije.
3. Pišite prema predlošku. Svaka sadržajna tema treba sve svoje odjeljke: pregled, ključna načela, preporuke, kompromise (s tablicom), pitanja za raspravu, pogled po sektorima (startup, malo poduzeće, veliko poduzeće, vlada), primjere (jedan iz poduzeća i jedan vladin), poslovni argument, anti-obrasce, petorazinski model zrelosti, ideje za raspravu, ključne zaključke i reference.
4. Imenujte vektor igranja. Svaka obitelj metrika treba izričit odgovor na "kako tim može učiniti da ovaj broj izgleda dobro bez poboljšanja onoga što mjeri i koja zaštitna ograda to hvata" (vidi temu 1.2).
5. Definirajte pojmove pri prvoj uporabi. Dodajte Wikipedijine poveznice na ključne pojmove pri prvom spomenu, samo u prozi.
6. Uputite na srodne teme decimalnim brojem, na primjer "(tema 2.1)."
7. Dodajte temu u `spec/structure.md`.
8. Ako uvod dijela (N.0) navodi svoje teme, dodajte tamo stavku.
9. Pokrenite `python3 tools/localize.py` da izvedete temu u `en-001`, `en-gb` i `en-us`.
10. Pokrenite `just nav`, zatim `just test`.

## Uređivanje postojeće teme

- Zadržite redoslijed odjeljaka i naslove netaknutima. Testovi provjeravaju da sadržajne teme još imaju svaki potreban odjeljak.
- Sačuvajte umetnute definicije, Wikipedijine poveznice, tablice i popis referenci osim ako se uređivanje ne odnosi specifično na njih.
- Ne uvodite duge crte (em-dash) ni zabranjene fraze. Ako preoblikujete, preoblikujte rečenicu umjesto umetanja crte.
- Nakon toga pokrenite `python3 tools/localize.py` da ponovno izvedete `en-001`, `en-gb` i `en-us` iz uređenog izvora `en-gb-oxendict`.

## Preimenovanje ili ponovno numeriranje

- Preimenujte datoteku u `locales/en-gb-oxendict/`, ažurirajte njezin naslov `# N.M Title`, ažurirajte `spec/structure.md` i ažurirajte svako upućivanje koje pokazuje na stari broj.
- Pokrenite `python3 tools/localize.py` da preimenujete datoteku i u ostale tri lokalizacije (izvodi sve četiri iz istih relativnih putova).
- Pokrenite `just nav` i `just test`. Testovi će označiti nepodudaranje između H1 i naziva datoteke, prazninu u numeriranju, lokalizaciju koja je odlutala od izvora ili neispravnu poveznicu.

## Podsjetnik o tonu

Pišite kao iskusan kolega koji želi da čitatelj uspije. Toplo, jednostavno, izravno i korisno. Kratke rečenice. Bez punila.
