# Par šo projektu

Grāmatas projekta dokumentācija: kā tā ir salikta, kā to būvēt un pārbaudīt un kur atrodas patiesības avots. Par pašu grāmatu skatiet [satura rādītāju](../index.md).

## Projekta karte

- **Grāmata:** publicēta daudzās lokalizācijās zem `locales/`; skatiet [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Šī lokalizācija, `en-gb-oxendict/topics/` (63 faili), `en-gb-oxendict/front-matter/` un pielikumi 9. daļā ir ar roku rakstītais avots; `en-001`, `en-gb` un `en-us` ir atvasināti no tā.
- **Patiesības avots:** `spec/` repozitorija saknē (netiek publicēts vietnē). Struktūra ir deklarēta `spec/structure.md`, rakstīšanas noteikumi `spec/conventions.md` un pareizrakstība `spec/oxford-spelling.md`. Viss pārējais tiek būvēts, lai atbilstu.
- **Rīki:** `tools/localize.py` atvasina pārējās trīs lokalizācijas; `tools/gen_nav.py` ģenerē navigāciju; `tests/validate.py` nodrošina specifikāciju; `justfile` tos sasaista.
- **Norādījumi līdzdalībniekiem:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) repozitorija saknē un ceļveži [līdzdalības sadaļā](../lidzdaliba/parskats.md).

## Būvēšana un pārbaude

Validācijas komplekts darbojas ar Python 3 bez citām atkarībām un bez piekļuves tīklam. Uzdevumi tiek palaisti ar [just](https://github.com/casey/just).

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

Šis repozitorijs satur grāmatas saturu un specifikāciju. To atveido par vietni atsevišķais [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io) repozitorijs.

## Kā te darbojas specifikācijas vadīta izstrāde

Specifikācija nāk pirmā. `spec/structure.md` norāda, kuras tēmas pastāv un kā tās ir numurētas. `spec/conventions.md` norāda, kā tās jāraksta. Tēmas tiek veidotas, lai apmierinātu abus. `tools/gen_nav.py` atvasina navigāciju no tēmām, un `tests/validate.py` pārbauda rezultātu atpakaļ pret specifikāciju. Ja tēmas un specifikācija kādreiz nesaskan, testi neizdodas, kas ir signāls tās saskaņot.

Tas novērš novirzīšanos: izmaiņa ir „pabeigta“ tikai tad, kad specifikācija, tēmas, ģenerētā navigācija un testi visi saskan.

## Zināmi dizaina lēmumi

- **Plakanas, ar decimālskaitļiem numurētas tēmas.** Faili ir `locales/<locale>/topics/PP-CC-slug.md`, tas pats slug katrā lokalizācijā. Daļa ir vesels skaitlis; tēma ir decimālskaitlis; N.0 ir daļas ievads. Tas saglabā stabilus identifikatorus un ļauj rīkiem kārtot un grupēt bez direktoriju koka.
- **Viena ar roku rakstīta lokalizācija, trīs atvasinātas.** `en-gb-oxendict` ir Oksfordas pareizrakstība, lielākās daļas starptautisko standartu institūciju mājas stils (skatiet `spec/oxford-spelling.md`); `en-001`, `en-gb` un `en-us` ir mehāniski atvasinātas no tās, tāpēc tulkojums nekad nenovirzās no avota.
- **Ģenerēta navigācija.** Satura rādītājs, satura lapa un priekšmetu rādītājs tiek ģenerēti, tāpēc tie nekad nenovirzās no tēmām.
- **Bezsaistes testi bez atkarībām.** Komplekts izmanto tikai standarta bibliotēku, tāpēc darbojas jebkur, ieskaitot CI un pre-commit āķus.
- **Savstarpējās atsauces paliek vienkāršs teksts.** Proza atsaucas uz tēmām pēc decimālskaitļa („skatiet tēmu 2.1“), kā to prasa specifikācija; atveidojošā vietne ir atbildīga par šo atsauču pārvēršanu saitēs.
- **Nekādu domuzīmju (em-dash), pēc noteikuma un pēc testa.** Apzināta stila izvēle, ko nodrošina, lai tā paliktu patiesa, grāmatai augot.
- **Katra metriku saime nosauc savu manipulācijas vektoru.** Tas ir vienīgais veidnes noteikums, kuram nav ekvivalenta māsas projektā `software-engineering-guide`: tas pastāv tāpēc, ka visas šīs grāmatas priekšmets ir mērīšana, tāpēc pašas mērīšanas riskam jābūt pirmšķirīgam, nevis netiešam.

## Papildu lasāmviela

- [Autorēšana](../lidzdaliba/autoresana.md) : tēmu rakstīšana un labošana.
- [Navigācija](../lidzdaliba/navigacija.md) : kā darbojas ģenerētie faili.
- [Testēšana](../lidzdaliba/testesana.md) : ko testi pārbauda un kā labot kļūmes.
- [Piemēri](../piemeri/parskats.md) : nelieli, konkrēti piemēri.
- [Izmaiņu žurnāls](izmainu-zurnals.md) : nozīmīgu izmaiņu vēsture.
