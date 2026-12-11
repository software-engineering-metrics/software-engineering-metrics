# Pravila stila (zajednička, provediva)

Kućni stil na jednom mjestu. Stavke označene s "(test)" provodi `tests/validate.py`; kršenje ruši izgradnju. Cjelovita narativna verzija je `spec/conventions.md` u korijenu repozitorija.

## Stroga pravila

- **Bez dugih crta (em-dash).** Nikad ne koristite dugu crtu (U+2014). Koristite zarez, dvotočku, zagrade ili dvije rečenice. Kratke crtice (en-dash) dopuštene su samo u brojčanim rasponima kao što su `1–9` ili `2.1–2.8`. (test)
- **Bez otrcanih fraza.** Ne koristite "not only ... but also", "but also" ni "load-bearing". Izbjegavajte "It's important to note", "In today's fast-paced world", "It's crucial to consider", "It appears that", "One could argue" i formulu "it's not just X, it's Y". (test, za prve tri)
- **Definirajte pojmove pri prvoj uporabi.** Proširite akronime i definirajte žargon prvi put kad ih tema koristi, na primjer "mean time to recovery (MTTR)."
- **Povežite ključne pojmove na Wikipediju** pri prvom spomenu, jednom po temi, samo u prozi. Oblik: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Nikad u naslovima, tablicama, kodu ni odjeljku referenci. (oblik poveznice je test)
- **Samo stvarne reference.** Autor i naslov stvarnih djela. Bez izmišljenih naslova, autora ili URL-ova.
- **Imenujte vektor igranja.** Tema obitelji metrika navodi kako se metrika igra i koja zaštitna ograda to hvata (tema 1.2).

## Glas

- Topao, izravan, ohrabrujući. Obraćajte se čitatelju s "vi". Kratke rečenice, jednostavne riječi. Počnite s bitnim.
- S mišljenjem i praktičan. Neutralan prema dobavljačima. Proizvode imenujte samo kao činjenične primjere.

## Struktura (test)

- Sadržajne teme koriste točan redoslijed odjeljaka iz [`predlozak-teme.md`](chapter-template.md).
- Prvi naslov je `# N.M Title` (točkasti broj teme) i podudara se s prefiksom `PP-CC` datoteke s vodećim nulama.
- Numeriranje unutar svakog dijela je neprekinuto i počinje od N.0.

## Nakon uređivanja

- Ako ste promijenili skup tema, ažurirajte `spec/structure.md` i pokrenite `just nav`.
- Uvijek pokrenite `just test`.
