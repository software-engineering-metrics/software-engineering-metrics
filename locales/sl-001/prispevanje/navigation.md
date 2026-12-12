# Navigacija: kako delujejo ustvarjene datoteke

Za vsako različico se iz tem te različice ustvarijo štirje navigacijski
izdelki, ki niso napisani ročno (poleg `README.md`, ustvarjenega enkrat za
referenčno različico `en-gb-oxendict`):

- `README.md` (kazalo na domači strani repozitorija; le referenčna različica)
- `locales/<locale>/index.md` (domača stran objavljenega spletišča)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (stvarno kazalo s povezavami)

Ustvari jih
[`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py).
Ne urejajte jih ročno, ker bo naslednja ustvaritev vašo spremembo prepisala.

## Kdaj znova ustvariti

Zaženite `just nav` (ali `python3 tools/gen_nav.py`), kadar:

- dodate, odstranite, preimenujete ali preštevilčite temo ali
- spremenite naslov teme `# N.M Title` (kazalo ga uporablja).

Če ste kaj spremenili pod `locales/en-gb-oxendict/`, najprej zaženite
`python3 tools/localize.py`, da so teme drugih treh različic (in njihovi
ustvarjeni naslovi) posodobljene, preden jih `gen_nav.py` prebere; glejte
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kako deluje

Za vsako različico `gen_nav.py` prebere vse datoteke
`locales/<locale>/topics/*.md`, jih razvrsti po decimalni številki, združi po
delih in:

- iz naslovov H1 vsake teme zgradi kazalo po delih,
- ga zapiše v `locales/<locale>/index.md` in
  `locales/<locale>/front-matter/table-of-contents.md` (in le za referenčno
  različico v `README.md`),
- vsebinske teme (deli 1 do 8) preišče po stalnem seznamu ključnih izrazov in
  stvarno kazalo zapiše v `locales/<locale>/topics/09-07-index.md`.

Skupno ustaljeno besedilo (uvodni odstavek, »How to read this book«, »Cross-cutting
themes« in naslovi delov) je lokalizirano enako kot proza tem, prek lokalnih
funkcij orodja `tools/localize.py`, zato se ustvarjene strani v vsaki
različici berejo naravno.

Naslovi delov so v slovarju `PART_TITLES` blizu vrha skripte. Ustvarjalnik
uporablja naslove delov z dvopičjem (»Part 2: Delivery and Flow Metrics«), nikoli
dolgih pomišljajev.

## Česa se ne dotika

Specifikacija v korenu repozitorija (`spec/index.md`, `spec/structure.md` in
spremljevalke) je ročno napisan vir resnice. Ustvarjalnik je ne zapiše in ni del
objavljenega spletišča. Če spremenite zgradbo, sami posodobite
`spec/structure.md`, nato zaženite `just nav` za izpeljane datoteke in
`just test`, da potrdite, da se vse ujema.
