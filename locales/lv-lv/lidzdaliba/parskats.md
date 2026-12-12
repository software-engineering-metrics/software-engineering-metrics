# Līdzdalība

Paldies, ka palīdzat uzlabot šo grāmatu. Jebkura apjoma ieguldījumi ir gaidīti, sākot ar drukas kļūdas labošanu līdz jaunas tēmas rakstīšanai.

## Pamatnoteikumi

Grāmata seko stingram mājas stilam. Būtiskākais:

- Nekādu domuzīmju (em-dash). Izmantojiet komatu, kolu, iekavas vai divus teikumus.
- Nekādu štampu formulējumu („not only ... but also“, „load-bearing“ un tamlīdzīgi).
- Silta, vienkārša, tieša rakstība. Uzrunājiet lasītāju. Īsi teikumi.
- Definējiet terminus pirmajā lietojumā. Pirmajā pieminēšanā saistiet galvenos jēdzienus ar Vikipēdiju.
- Tikai īsti avoti.
- Katra metriku saimes tēma nosauc savu manipulācijas vektoru un aizsargbarjeru.

Pilnie noteikumi ir failā `spec/conventions.md` repozitorija saknē, un īsā versija ir [stila noteikumi](stila-noteikumi.md). Testi nodrošina mehāniskās daļas.

## Sagatavošana

Jums vajag Python 3 un [just](https://github.com/casey/just). Šis repozitorijs satur grāmatas saturu un specifikāciju, kā arī SvelteKit vietni (`software-engineering-metrics.github.io/`), kas to atveido publicētajā tīmekļa vietnē.

```sh
just         # list tasks
just test    # run the validation suite
just nav     # regenerate the generated navigation files
just stats   # topic and word counts
```

## Izmaiņu veikšana

1. Izlasiet attiecīgo ceļvedi: [autorēšana](autoresana.md) tēmām, [navigācija](navigacija.md) ģenerētajiem failiem, [testēšana](testesana.md) testiem.
2. Veiciet mazāko izmaiņu, kas padara darbu.
3. Ja jūs pievienojāt, noņēmāt, pārdēvējāt vai pārnumurējāt tēmu, atjauniniet `spec/structure.md` repozitorija saknē un palaidiet `just nav`.
4. Palaidiet `just test`. Tam jāiziet.
5. Pievienojiet vienas rindas ierakstu [izmaiņu žurnālā](../projekts/izmainu-zurnals.md) sadaļā **Unreleased**.

## Pie kā strādāt

- Labojiet kļūdas, neskaidras vietas vai novecojušas atsauces.
- Uzlabojiet piemērus, īpaši konkrētus uzņēmumu un valsts sektora piemērus.
- Pārbaudiet atsauces pret īstiem avotiem.
- Aizpildiet tēmas aptveruma plaisas, nelaužot veidni.

## Ko izvairīties darīt

- Nelabojiet ģenerētos failus ar roku (`README.md`, katras lokalizācijas `index.md`, `front-matter/table-of-contents.md` un `topics/09-07-index.md`). Tā vietā mainiet tēmas un palaidiet `just nav`.
- Nelabojiet `en-001`, `en-gb` vai `en-us` tieši; tie tiek atvasināti no `en-gb-oxendict` ar `tools/localize.py`.
- Nepievienojiet tēmu, vienlaikus neatjauninot `spec/structure.md`.
- Neievadiet domuzīmes vai aizliegtos formulējumus; testi neizies.

## Problēmu ziņošana

Atveriet problēmu (issue), aprakstot problēmu, failu un tēmu, un, kur tas ir būtiski, pareizo avotu vai atsauci. Nelielus, konkrētus ziņojumus ir visvieglāk apstrādāt.
