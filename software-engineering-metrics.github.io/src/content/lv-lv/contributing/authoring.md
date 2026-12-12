# Autorēšana: tēmu rakstīšana un labošana

## Pirms rakstāt

- Izlasiet [stila noteikumus](style-rules.md) un `spec/conventions.md` repozitorija saknē.
- Pārbaudiet `spec/structure.md` repozitorija saknē, lai redzētu, kur tēma iederas un kāds numurs tai jābūt.

## Jaunas tēmas rakstīšana

1. Izvēlieties daļu un nākamo brīvo decimālskaitli tajā daļā. Numerācija ir nepārtraukta, tāpēc jauna tēma parasti ņem nākamo numuru pēc pēdējās savā daļā.
2. Izveidojiet `locales/en-gb-oxendict/topics/PP-CC-slug.md` (ar nullēm papildināts, ar domuzīmēm atdalīts prefikss, piemēram, `02-01-...`) no [tēmas veidnes](chapter-template.md). Rakstiet Oksfordas pareizrakstībā (skatiet `spec/oxford-spelling.md`); nekad nelabojiet pārējās trīs lokalizācijas tieši.
3. Rakstiet pēc veidnes. Katrai satura tēmai vajag visas tās sadaļas: pārskats, galvenie principi, ieteikumi, kompromisi (ar tabulu), diskusiju jautājumi, nozaru skatījums (jaunuzņēmums, mazs uzņēmums, liels uzņēmums, valsts sektors), piemēri (viens uzņēmuma un viens valsts sektora), biznesa pamatojums, antimodeļi, piecu līmeņu brieduma modelis, diskusijas idejas, galvenie secinājumi un avoti.
4. Nosauciet manipulācijas vektoru. Katrai metriku saimei vajag skaidru atbildi uz jautājumu „kā komanda panāk, lai šis skaitlis izskatās labi, neuzlabojot to, ko tas mēra, un kāda aizsargbarjera to pieķer“ (skatiet tēmu 1.2).
5. Definējiet terminus pirmajā lietojumā. Pievienojiet Vikipēdijas saites galvenajiem jēdzieniem pirmajā pieminēšanā, tikai tekstā.
6. Atsaucieties uz saistītām tēmām pēc decimālskaitļa, piemēram, „(tēma 2.1)“.
7. Pievienojiet tēmu `spec/structure.md`.
8. Ja daļas ievads (N.0) uzskaita savas tēmas, pievienojiet tur aizzīmi.
9. Palaidiet `python3 tools/localize.py`, lai atvasinātu tēmu uz `en-001`, `en-gb` un `en-us`.
10. Palaidiet `just nav`, tad `just test`.

## Esošas tēmas labošana

- Saglabājiet sadaļu secību un virsrakstus neskartus. Testi pārbauda, ka satura tēmām joprojām ir visas nepieciešamās sadaļas.
- Saglabājiet iekļautās definīcijas, Vikipēdijas saites, tabulas un avotu sarakstu, ja vien labojums nav konkrēti par tiem.
- Neievadiet domuzīmes vai aizliegtos formulējumus. Ja pārfrāzējat, pārrakstiet, nevis ieliekat domuzīmi.
- Pēc tam palaidiet `python3 tools/localize.py`, lai no labotā `en-gb-oxendict` avota atkārtoti atvasinātu `en-001`, `en-gb` un `en-us`.

## Pārdēvēšana vai pārnumurēšana

- Pārdēvējiet failu `locales/en-gb-oxendict/`, atjauniniet tā `# N.M Title` virsrakstu, atjauniniet `spec/structure.md` un atjauniniet katru savstarpējo atsauci, kas norāda uz veco numuru.
- Palaidiet `python3 tools/localize.py`, lai pārdēvētu failu arī pārējās trīs lokalizācijās (tas atvasina visas četras no tiem pašiem relatīvajiem ceļiem).
- Palaidiet `just nav` un `just test`. Testi norādīs uz neatbilstību starp H1 un faila nosaukumu, numerācijas plaisu, no avota novirzījušos lokalizāciju vai bojātu saiti.

## Toņa atgādinājums

Rakstiet kā pieredzējis kolēģis, kas vēlas, lai lasītājs gūtu panākumus. Silti, vienkārši, tieši un noderīgi. Īsi teikumi. Bez pildvielas.
