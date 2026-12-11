# Kaastöö

Täname, et aitate seda raamatut paremaks teha. Igas suuruses kaastööd on teretulnud, trükivea parandamisest uue teema kirjutamiseni.

## Põhireeglid

Raamat järgib ranget majastiili. Olulisim:

- Mitte ühtegi em-kriipsu. Kasutage koma, koolonit, sulge või kahte lauset.
- Mitte mingit tüüpfraseoloogiat („not only ... but also", „load-bearing" jms).
- Soe, lihtne, otsene kirjutamine. Pöörduge lugeja poole sõnaga „teie". Lühikesed laused.
- Defineerige terminid esmakordsel kasutamisel. Linkige põhimõisted Wikipediale esmamainimisel.
- Ainult päris viited.
- Iga mõõdikuperekonna teema nimetab oma mängimise vektori ja kaitsemõõdiku.

Täielikud reeglid on hoidla juurkausta failis `spec/conventions.md` ja lühiversioon on [stiilireeglid](stiilireeglid.md). Testid jõustavad mehaanilised osad.

## Seadistamine

Teil on vaja Python 3 ja tööriista [just](https://github.com/casey/just). See hoidla sisaldab raamatu sisu ja spetsifikatsiooni ning SvelteKiti saiti (`software-engineering-metrics.github.io/`), mis teisendab selle avaldatud veebisaidiks.

```sh
just         # list tasks
just test    # run the validation suite
just nav     # regenerate the generated navigation files
just stats   # topic and word counts
```

## Muudatuse tegemine

1. Lugege asjakohast juhendit: teemade jaoks [kirjutamine](kirjutamine.md), genereeritud failide jaoks [navigeerimine](navigeerimine.md), testide jaoks [testimine](testimine.md).
2. Tehke väikseim muudatus, mis töö ära teeb.
3. Kui lisasite, eemaldasite, nimetasite ümber või nummerdasite ümber teema, uuendage hoidla juurkausta faili `spec/structure.md` ja käivitage `just nav`.
4. Käivitage `just test`. See peab läbima.
5. Lisage [muudatuste logisse](../projekt/muudatuste-logi.md) jaotise **Unreleased** alla üherealine kirje.

## Millega tegeleda

- Parandage vigu, ebaselgeid lõike või aegunud viiteid.
- Parandage näiteid, eriti konkreetseid ettevõtte ja valitsuse näiteid.
- Kontrollige viiteid päris allikate vastu.
- Täitke lünki teema katvuses malli lõhkumata.

## Mida vältida

- Ärge muutke genereeritud faile käsitsi (`README.md`, iga lokaadi `index.md`, `front-matter/table-of-contents.md` ja `topics/09-07-index.md`). Muutke teemasid ja käivitage selle asemel `just nav`.
- Ärge muutke `en-001`, `en-gb` ega `en-us` otse; need tuletatakse lokaadist `en-gb-oxendict` skriptiga `tools/localize.py`.
- Ärge lisage teemat ilma ka faili `spec/structure.md` uuendamata.
- Ärge lisage em-kriipse ega keelatud fraase; testid ebaõnnestuvad.

## Probleemidest teatamine

Avage pileti, mis kirjeldab probleemi, faili ja teemat ning vajaduse korral õiget allikat või viidet. Väikseid konkreetseid teateid on kõige lihtsam lahendada.
