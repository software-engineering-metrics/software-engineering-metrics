# Regoli tal-istil (maqsuma, infurzabbli)

L-istil tad-dar f'post wieħed. L-oġġetti mmarkati "(test)" huma infurzati minn `tests/validate.py`; ksur iġiegħel il-build ifalli. Il-verżjoni narrattiva sħiħa hija `spec/conventions.md` fil-għerq tar-repożitorju.

## Regoli iebsin

- **L-ebda em-dashes.** Qatt tuża l-em-dash (U+2014). Uża virgola, żewġ tikek, parentesi, jew żewġ sentenzi. L-en-dashes huma permessi biss f'firxiet numeriċi bħal `1–9` jew `2.1–2.8`. (test)
- **L-ebda frażi stereotipata.** Tużax "not only ... but also", "but also", jew "load-bearing". Evita "It's important to note", "In today's fast-paced world", "It's crucial to consider", "It appears that", "One could argue", u l-formula "it's not just X, it's Y". (test, għall-ewwel tlieta)
- **Iddefinixxi t-termini mal-ewwel użu.** Espandi l-akronimi u ddefinixxi l-ġergo l-ewwel darba li kull suġġett jużahom, pereżempju "mean time to recovery (MTTR)."
- **Orbot il-kunċetti ewlenin mal-Wikipedia** mal-ewwel tismija, darba għal kull suġġett, fil-proża biss. Forma: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Qatt fl-intestaturi, fit-tabelli, fil-kodiċi, jew fis-sezzjoni tar-referenzi. (il-forma tal-link hija test)
- **Referenzi reali biss.** Awtur u titlu ta' xogħlijiet ġenwini. L-ebda titli, awturi, jew URLs iffabbrikati.
- **Semmi l-vettur tal-manipulazzjoni.** Suġġett ta' familja ta' metriki jiddikjara kif il-metrika tiġi mmanipulata u liema garanzija taqbad dan (suġġett 1.2).

## Vuċi

- Sħuna, diretta, u inkoraġġanti. Indirizza lill-qarrej bħala "int". Sentenzi qosra, kliem ċar. Ibda bil-punt.
- B'opinjoni u prattika. Newtrali fil-konfront tal-fornituri. Semmi prodotti biss bħala eżempji fattwali.

## Struttura (test)

- Is-suġġetti ta' kontenut jużaw l-ordni eżatta tas-sezzjonijiet f'[`chapter-template.md`](chapter-template.md).
- L-ewwel intestatura hija `# N.M Title` (numru tas-suġġett bit-tikek), u taqbel mal-prefiss `PP-CC` mimli biż-żero tal-fajl.
- In-numerazzjoni fi ħdan kull parti hija kontinwa u tibda minn N.0.

## Wara li teditja

- Jekk bdilt is-sett tas-suġġetti, aġġorna `spec/structure.md` u ħaddem `just nav`.
- Dejjem ħaddem `just test`.
