# Testovanie: overovacia sada

## Spustenie

```sh
just test
# alebo
python3 tests/validate.py
```

Beží odkiaľkoľvek a potrebuje len Python 3 (žiadne balíky tretích strán, žiadnu
sieť). Pre každú kontrolu vypíše jeden riadok a pri zlyhaní ktorejkoľvek skončí
nenulovým kódom, takže funguje v CI aj ako pre-commit hook.

## Čo kontroluje

- **Očakávaný počet tém** (konštanta na začiatku skriptu).
- **Súvislé číslovanie** v každej časti od N.0.
- **H1 zodpovedá desatinnému číslu v názve súboru** pri každej téme.
- **Nadpisy H1 zodpovedajú `spec/structure.md`** znak po znaku, nie len
  úvodným číslom.
- **Povinné časti** sú v každej obsahovej téme (časti 1 až 8, téma N.1 a vyššie)
  **presne v poradí šablóny**.
- **Minimálny počet slov** každej obsahovej témy (1 500 slov) s povolenými
  zámernými výnimkami v skripte.
- **Žiadne dlhé pomlčky** v žiadnom Markdown súbore.
- **En-dash len medzi číslicami**, takže „2.1–2.8“ prejde a všetko iné zlyhá.
- **Žiadne zakázané frázy** („not only“, „but also“, „load-bearing“).
- **Všetky vnútorné odkazy `.md` sa vyriešia.**
- **Krížové odkazy v próze ukazujú na skutočné témy**: odkaz na číslo témy bez
  zodpovedajúceho súboru na disku zlyhá, s rovnakým vzorom, aký používa
  automatické prepájanie tém na publikovanom webe.
- **Odkazy na Wikipédiu majú správny tvar** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` zodpovedá súborom na disku** v oboch smeroch.
- **README, domovská stránka a stránka obsahu odkazujú na každú tému.**

## Keď kontrola zlyhá

Chybový riadok menuje súbor a problém. Bežné opravy:

- Nájdená dlhá pomlčka: preformulujte vetu tak, aby ju nepotrebovala. Nestačí
  ju len zmazať.
- Chýbajúca časť: doplňte chýbajúcu časť `##` zo šablóny témy.
- Nesúlad štruktúry: pridali či premenovali ste tému bez aktualizácie
  `spec/structure.md` alebo naopak. Zosúlaďte ich.
- Nefunkčný odkaz: opravte cestu alebo ju po premenovaní aktualizujte.
- Medzera v číslovaní: prečíslujte tak, aby časť bola súvislá od N.0.

## Nad rámec overovacej sady

- `just spell` spustí
  [codespell](https://github.com/codespell-project/codespell) nad repozitárom.
  Konfigurácia vrátane zoznamu falošne pozitívnych výnimiek je sekcia
  `[tool.codespell]` v `pyproject.toml`.
- `just stats` vypíše Markdown správu (počty slov po témach, tenké témy,
  odkazy na Wikipédiu, položky odkazov) z `tools/stats.py`.

## Priebežná integrácia

- `.github/workflows/test.yml` beží pri každom pull requeste a pri pushoch
  do iných vetiev než main: overovacia sada a codespell. Tento repozitár
  nestavia ani nenasadzuje web; vykresľovanie prebieha v samostatnom repozitári
  `software-engineering-metrics.github.io`.
- `.github/workflows/links.yml` raz týždenne kontroluje externé odkazy
  nástrojom [lychee](https://github.com/lycheeverse/lychee) (vzory na
  ignorovanie v `.lycheeignore`) a výsledky drží v jedinom issue „Link
  checker report“. Externé odkazy sú z cesty PR zámerne vynechané.

## Čo testy nepokrývajú

Sada kontroluje štruktúru a štýl, nie pravdivosť. Nevie povedať, či je odkaz
skutočný alebo či je próza presná. Citácie a fakty overujte ručne alebo
výskumným prechodom. Existencia odkazov na Wikipédiu (na rozdiel od ich tvaru)
tiež potrebuje sieťovú kontrolu, ktorú sada zámerne vynecháva, aby mohla bežať
offline.
