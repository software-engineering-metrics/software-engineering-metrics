# Navigācija: kā darbojas ģenerētie faili

Katrai lokalizācijai četri navigācijas artefakti tiek ģenerēti no šīs lokalizācijas tēmām, nevis rakstīti ar roku (plus `README.md`, kas tiek ģenerēts vienreiz atsauces lokalizācijai `en-gb-oxendict`):

- `README.md` (satura rādītājs repozitorija sākumlapā; tikai atsauces lokalizācijai)
- `locales/<locale>/index.md` (publicētās vietnes sākumlapa)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (priekšmetu rādītājs, ar saitēm)

Tos veido [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Nelabojiet tos ar roku, jo nākamā ģenerēšana pārrakstīs jūsu izmaiņas.

## Kad ģenerēt atkārtoti

Palaidiet `just nav` (vai `python3 tools/gen_nav.py`) vienmēr, kad jūs:

- pievienojat, noņemat, pārdēvējat vai pārnumurējat tēmu, vai
- maināt tēmas `# N.M Title` virsrakstu (satura rādītājs to izmanto).

Ja kaut ko mainījāt zem `locales/en-gb-oxendict/`, vispirms palaidiet `python3 tools/localize.py`, lai pārējo trīs lokalizāciju tēmas (un to ģenerētie nosaukumi) būtu atjauninātas, pirms `gen_nav.py` tās nolasa; skatiet [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kā tas darbojas

Katrai lokalizācijai `gen_nav.py` nolasa katru failu `locales/<locale>/topics/*.md`, kārto pēc decimālā numura, grupē pa daļām un:

- veido pa daļām sakārtotu satura rādītāju no katras tēmas H1 nosaukuma,
- ieraksta to failos `locales/<locale>/index.md` un `locales/<locale>/front-matter/table-of-contents.md` (un, tikai atsauces lokalizācijai, `README.md`),
- skenē būtiskās tēmas (1. līdz 8. daļa) pēc fiksēta galveno terminu saraksta un ieraksta priekšmetu rādītāju failā `locales/<locale>/topics/09-07-index.md`.

Kopīgais šablona teksts (ievada rindkopa, „Kā lasīt šo grāmatu“, „Caurviju tēmas“ un daļu nosaukumi) tiek lokalizēts tāpat kā tēmu teksts, ar `tools/localize.py` lokalizācijas funkcijām, lai ģenerētās lapas katrā lokalizācijā lasītos dabiski.

Daļu nosaukumi atrodas vārdnīcā `PART_TITLES` skripta sākumā. Ģenerators izmanto kola stila daļu virsrakstus („2. daļa: Piegāde un plūsmas metrikas“), nekad domuzīmes.

## Ko tas neskar

Specifikācija repozitorija saknē (`spec/index.md`, `spec/structure.md` un tās pavadoņi) ir ar roku rakstīts patiesības avots. Ģenerators to nerakstā, un tā nav daļa no publicētās vietnes. Ja mainiet struktūru, atjauniniet `spec/structure.md` pats, tad palaidiet `just nav` atvasinātajiem failiem un `just test`, lai apstiprinātu, ka viss sakrīt.
