# Nabigasyon: paano gumagana ang mga nalilikhang file

Sa bawat locale, apat na bagay sa nabigasyon ang nililikha mula sa mga paksa ng locale na iyon, hindi isinusulat nang kamay (kasama ang
`README.md`, minsang nililikha para sa sangguniang locale, ang `en-gb-oxendict`):

- `README.md` (talaan ng nilalaman sa home page ng repository; sangguniang locale lang)
- `locales/<locale>/index.md` (home page ng inilathalang site)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (indeks ng paksa, na may mga link)

Nililikha ang mga ito ng [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py).
Huwag i-edit nang kamay, dahil papatungan ng susunod na paglikha ang pagbabago.

## Kailan muling lilikha

Patakbuhin ang `just nav` (o `python3 tools/gen_nav.py`) tuwing:

- nagdadagdag, nag-aalis, nagpapalit ng pangalan, o nagpapalit ng bilang ng paksa, o
- binabago ang pamagat na `# N.M Title` ng paksa (ginagamit ng TOC).

Patakbuhin muna ang `python3 tools/localize.py` kung may binago sa ilalim ng `locales/en-gb-oxendict/`, para napapanahon ang mga paksa ng
tatlo pang locale (at ang mga nalikhang pamagat) bago basahin ng `gen_nav.py`; tingnan ang
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Paano ito gumagana

Sa bawat locale, binabasa ng `gen_nav.py` ang bawat file na `locales/<locale>/topics/*.md`, inaayos ayon sa desimal na bilang,
pinagpapangkat ayon sa bahagi, at:

- binubuo ang talaan ng nilalaman bawat bahagi mula sa pamagat na H1 ng bawat paksa,
- isinusulat ito sa `locales/<locale>/index.md` at `locales/<locale>/front-matter/table-of-contents.md` (at, para sa sangguniang locale
  lang, `README.md`),
- ini-scan ang mga pangunahing paksa (Bahagi 1 hanggang 8) para sa takdang listahan ng pangunahing termino at isinusulat ang indeks ng paksa sa
  `locales/<locale>/topics/09-07-index.md`.

Ang magkakabahaging tekstong pangkaraniwan (ang panimulang talata, "How to read this book", "Cross-cutting themes", at mga pamagat ng bahagi) ay
inilo-localize gaya ng prosa ng paksa, sa pamamagitan ng mga function ng locale ng `tools/localize.py`, kaya natural ang basa ng mga nalikhang
pahina sa bawat locale.

Nasa diksiyonaryong `PART_TITLES` malapit sa itaas ng script ang mga pamagat ng bahagi. Gumagamit ang generator ng pamagat ng bahagi na may
tutuldok ("Part 2: Delivery and Flow Metrics"), hindi kailanman em-dash.

## Ano ang hindi nito ginagalaw

Ang espesipikasyon sa ugat ng repository (`spec/index.md`, `spec/structure.md`, at mga kasama) ang isinulat-kamay na pinagkukunan ng
katotohanan. Hindi ito sinusulatan ng generator, at hindi bahagi ng inilathalang site. Kung babaguhin ang istruktura, i-update mismo ang
`spec/structure.md`, saka patakbuhin ang `just nav` para sa mga hangong file at `just test` para kumpirmahing magkakatugma ang lahat.
