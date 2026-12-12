# Testēšana: validācijas komplekts

## Palaidiet to

```sh
just test
# or
python3 tests/validate.py
```

Tas darbojas no jebkuras vietas un prasa tikai Python 3 (bez trešo pušu pakotnēm, bez tīkla). Tas izdrukā vienu rindu par katru pārbaudi un iziet ar nenulles kodu, ja kāda pārbaude neizdodas, tāpēc tas darbojas CI un kā pre-commit āķis.

## Ko tas pārbauda

- **Gaidāmo tēmu skaitu** (konstante skripta augšā).
- **Nepārtrauktu numerāciju** katrā daļā, sākot ar N.0.
- **H1 atbilst faila nosaukuma** decimālskaitlim katrai tēmai.
- **H1 nosaukumi atbilst `spec/structure.md`** rakstzīmi pa rakstzīmei, ne tikai sākuma decimālskaitlim.
- **Nepieciešamās sadaļas** ir klāt katrā satura tēmā (1. līdz 8. daļa, tēma N.1 un augstāk), **precīzi veidnes secībā**.
- **Minimālo vārdu skaitu** katrai satura tēmai (1500 vārdi), ar skriptā iekļautu atļauto sarakstu apzinātiem izņēmumiem.
- **Nekādu domuzīmju (em-dash)** nevienā Markdown failā.
- **Īsās domuzīmes (en-dash) tikai starp cipariem**, tāpēc „2.1–2.8“ iziet, bet viss pārējais neiziet.
- **Nekādu aizliegto frāžu** („not only“, „but also“, „load-bearing“).
- **Visas iekšējās `.md` saites atrisinās.**
- **Prozas savstarpējās atsauces norāda uz īstām tēmām**: atsauce uz tēmas numuru bez atbilstoša faila diskā neizdodas, izmantojot to pašu atsauces šablonu, ko izmanto publicētās vietnes tēmu saišu automātiskā veidošana.
- **Vikipēdijas saites ir pareizi veidotas** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` atbilst failiem diskā**, abos virzienos.
- **README, sākumlapa un satura lapa saista katru tēmu.**

## Kad pārbaude neizdodas

Neveiksmīgā rinda nosauc failu un problēmu. Biežākie labojumi:

- Atrasta domuzīme (em-dash): pārformulējiet teikumu, lai noņemtu to. Nedzēsiet to vienkārši.
- Trūkst sadaļas: pievienojiet trūkstošo `##` sadaļu no tēmas veidnes.
- Struktūras neatbilstība: jūs pievienojāt vai pārdēvējāt tēmu, neatjauninot `spec/structure.md`, vai otrādi. Saskaņojiet tos.
- Bojāta saite: labojiet ceļu vai atjauniniet to pēc pārdēvēšanas.
- Numerācijas plaisa: pārnumurējiet, lai daļa būtu nepārtraukta no N.0.

## Ārpus validācijas komplekta

- `just spell` palaiž [codespell](https://github.com/codespell-project/codespell) pār repozitoriju. Konfigurācija, ieskaitot viltus pozitīvo ignorēšanas sarakstu, ir sadaļa `[tool.codespell]` failā `pyproject.toml`.
- `just stats` izdrukā Markdown pārskatu (vārdu skaits pa tēmām, plānās tēmas, Vikipēdijas saites, avotu ieraksti) no `tools/stats.py`.

## Nepārtrauktā integrācija

- `.github/workflows/test.yml` darbojas katram izmaiņu pieprasījumam un push uz zariem, kas nav main: validācijas komplekts un codespell. Šis repozitorijs vietni nebūvē un neizvieto; atveidošana notiek atsevišķajā `software-engineering-metrics.github.io` repozitorijā.
- `.github/workflows/links.yml` reizi nedēļā pārbauda ārējās saites ar [lychee](https://github.com/lycheeverse/lychee) (ignorēšanas šabloni failā `.lycheeignore`) un glabā rezultātus vienā „Link checker report“ problēmā. Ārējās saites ar nolūku netiek iekļautas izmaiņu pieprasījuma ceļā.

## Ko testi neaptver

Komplekts pārbauda struktūru un stilu, nevis patiesumu. Tas nevar pateikt, vai atsauce ir īsta vai vai teksts ir precīzs. Pārbaudiet citātus un faktus ar roku vai ar pētniecības caurskatu. Vikipēdijas saites esamībai (atšķirībā no saites formas) arī vajag tīkla pārbaudi, ko komplekts apzināti atstāj ārpus, lai tas varētu darboties bezsaistē.
