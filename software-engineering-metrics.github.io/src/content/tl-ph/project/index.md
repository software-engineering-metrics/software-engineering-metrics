# Tungkol sa proyektong ito

Dokumentasyon ng proyekto para sa aklat: paano ito binuo, paano i-build at suriin, at nasaan ang pinagkukunan ng katotohanan. Para sa mismong aklat,
tingnan ang [talaan ng nilalaman](../index.md).

## Mapa ng proyekto

- **Ang aklat:** inilalathala sa maraming locale sa ilalim ng `locales/`; tingnan ang
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Ang locale na
  ito, ang `en-gb-oxendict/topics/` (63 file), `en-gb-oxendict/front-matter/`, at ang mga apendiks sa Bahagi 9 ang isinulat-kamay na
  pinagkunan; hango rito ang `en-001`, `en-gb`, at `en-us`.
- **Pinagkukunan ng katotohanan:** `spec/` sa ugat ng repository (hindi inilalathala sa site). Nakadeklara ang istruktura sa
  `spec/structure.md`, ang mga tuntunin sa pagsulat sa `spec/conventions.md`, at ang baybay sa `spec/oxford-spelling.md`. Itinutugma
  rito ang lahat ng iba pa.
- **Mga tool:** hinahango ng `tools/localize.py` ang tatlo pang locale; lumilikha ng nabigasyon ang `tools/gen_nav.py`; ipinatutupad ng
  `tests/validate.py` ang spec; pinag-uugnay ng `justfile` ang mga ito.
- **Gabay sa nag-aambag:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)
  sa ugat ng repository, at ang mga gabay sa [seksiyon ng pag-aambag](../contributing/index.md).

## I-build at suriin

Tumatakbo ang hanay ng pagpapatunay sa Python 3 na walang ibang dependency at walang access sa network. Pinatatakbo ang mga gawain sa
[just](https://github.com/casey/just).

```sh
just test    # patunayan ang istruktura, estilo, link, at spec-laban-sa-disk
just nav     # muling likhain ang mga nalilikhang file ng nabigasyon
just check   # nav, saka test
just stats   # bilang ng paksa at salita
```

Hawak ng repository na ito ang nilalaman at espesipikasyon ng aklat. Nire-render ito bilang website ng hiwalay na repository na
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Paano gumagana rito ang pagbuong itinutulak ng espesipikasyon

Nauuna ang espesipikasyon. Sinasabi ng `spec/structure.md` kung anong mga paksa ang umiiral at paano binibilang. Sinasabi ng
`spec/conventions.md` kung paano dapat isulat. Isinusulat ang mga paksa para tumugon sa dalawa. Hinahango ng `tools/gen_nav.py` ang
nabigasyon mula sa mga paksa, at sinusuri ng `tests/validate.py` ang resulta pabalik sa spec. Kung magkasalungat man ang mga paksa at spec,
bumabagsak ang test, senyales na ibalik sa pagkakatugma.

Pinipigilan nito ang pag-anod: "tapos" lang ang pagbabago kapag nagkakasundo ang spec, mga paksa, nalikhang nabigasyon, at mga test.

## Mga desisyon sa disenyo na sulit malaman

- **Patag at desimal na pagbilang ng paksa.** Ang mga file ay `locales/<locale>/topics/PP-CC-slug.md`, parehong slug sa bawat locale. Buong
  numero ang bahagi; desimal ang paksa; ang N.0 ang panimula ng bahagi. Pinananatili nito ang matatag na pagkakakilanlan at hinahayaan ang mga
  tool na mag-ayos at magpangkat nang walang puno ng direktoryo.
- **Isang isinulat-kamay na locale, tatlong hango.** Ang `en-gb-oxendict` ay baybay na Oxford, ang estilo ng karamihan ng pandaigdigang
  lupon sa pamantayan (tingnan ang `spec/oxford-spelling.md`); mekanikal na hango rito ang `en-001`, `en-gb`, at `en-us`, kaya hindi
  kailanman naaanod ang salin sa pinagkunan.
- **Nalilikhang nabigasyon.** Nililikha ang talaan ng nilalaman, pahina ng nilalaman, at indeks ng paksa, kaya hindi naaanod sa mga paksa.
- **Offline at walang dependency na test.** Standard library lang ang ginagamit kaya tumatakbo saanman, pati CI at pre-commit hook.
- **Nananatiling payak na teksto ang mga cross-reference.** Tumutukoy ang prosa sa mga paksa sa desimal na numero ("tingnan ang paksa 2.1"),
  gaya ng hinihingi ng spec; ang site na nagre-render ang responsable sa paggawang link sa mga iyon.
- **Walang em-dash, ayon sa tuntunin at test.** Sadyang pagpili sa estilo, ipinatutupad para manatiling totoo habang lumalaki ang aklat.
- **Pinangangalanan ng bawat pamilya ng sukatan ang sariling paraan ng paggi-game.** Ito ang iisang tuntunin sa template na walang katumbas sa
  kapatid na proyektong `software-engineering-guide`: umiiral ito dahil pagsukat ang buong paksa ng aklat, kaya kailangang hayag at
  pangunahin, hindi pahiwatig, ang panganib ng mismong pagsukat.

## Karagdagang babasahin

- [Pagsulat](../contributing/authoring.md) : pagsulat at pag-edit ng paksa.
- [Nabigasyon](../contributing/navigation.md) : paano gumagana ang mga nalilikhang file.
- [Pagsubok](../contributing/testing.md) : ano ang sinusuri ng mga test at paano ayusin ang pagpalya.
- [Mga halimbawa](../examples/index.md) : maliliit at kongkretong halimbawa.
- [Changelog](changelog.md) : kasaysayan ng mahahalagang pagbabago.
