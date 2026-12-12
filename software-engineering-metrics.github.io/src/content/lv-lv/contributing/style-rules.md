# Stila noteikumi (kopīgi, izpildāmi)

Mājas stils vienuviet. Vienumus, kas atzīmēti ar „(test)“, nodrošina `tests/validate.py`; pārkāpums sabojā būvējumu. Pilnā aprakstošā versija ir `spec/conventions.md` repozitorija saknē.

## Stingrie noteikumi

- **Nekādu domuzīmju (em-dash).** Nekad nelietojiet garo domuzīmi (U+2014). Izmantojiet komatu, kolu, iekavas vai divus teikumus. Īsās domuzīmes (en-dash, U+2013) ir atļautas tikai skaitļu diapazonos, piemēram, `1–9` vai `2.1–2.8`. (test)
- **Nekādu štampu formulējumu.** Nelietojiet „not only ... but also“, „but also“ vai „load-bearing“. Izvairieties no „It's important to note“, „In today's fast-paced world“, „It's crucial to consider“, „It appears that“, „One could argue“ un formulas „it's not just X, it's Y“. (test, pirmajiem trim)
- **Definējiet terminus pirmajā lietojumā.** Izskaidrojiet akronīmus un definējiet žargonu pirmajā reizē katrā tēmā, piemēram, „vidējais atkopšanas laiks (MTTR)“.
- **Saistiet galvenos jēdzienus ar Vikipēdiju** pirmajā pieminēšanā, vienu reizi tēmā, tikai tekstā. Forma: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Nekad virsrakstos, tabulās, kodā vai avotu sadaļā. (saites forma ir tests)
- **Tikai īsti avoti.** Patiesu darbu autors un nosaukums. Bez izdomātiem nosaukumiem, autoriem vai URL.
- **Nosauciet manipulācijas vektoru.** Metriku saimes tēma norāda, kā metrika tiek manipulēta un kāda aizsargbarjera to pieķer (tēma 1.2).

## Balss

- Silta, tieša, iedrošinoša. Uzrunājiet lasītāju. Īsi teikumi, vienkārši vārdi. Sāciet ar galveno.
- Ar viedokli un praktiska. Neitrāla pret piegādātājiem. Produktu nosaukumus lietojiet tikai kā faktu piemērus.

## Struktūra (test)

- Satura tēmas izmanto precīzu sadaļu secību no [`temas-veidne.md`](chapter-template.md).
- Pirmais virsraksts ir `# N.M Title` (decimālais tēmas numurs), un tas atbilst faila ar nullēm papildinātajam `PP-CC` prefiksam.
- Numerācija katrā daļā ir nepārtraukta un sākas ar N.0.

## Pēc labošanas

- Ja mainījāt tēmu kopu, atjauniniet `spec/structure.md` un palaidiet `just nav`.
- Vienmēr palaidiet `just test`.
