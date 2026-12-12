# Mga tuntunin sa estilo (ibinabahagi, ipinatutupad)

Ang estilo ng bahay sa iisang lugar. Ang mga bagay na may markang "(test)" ay ipinatutupad ng `tests/validate.py`; binabagsak ng paglabag ang
build. Nasa `spec/conventions.md` sa ugat ng repository ang buong salaysay na bersiyon.

## Mahihigpit na tuntunin

- **Walang em-dash.** Huwag kailanman gamitin ang mahabang gitling (U+2014). Gumamit ng kuwit, tutuldok, panaklong, o dalawang pangungusap.
  Pinahihintulutan lang ang en-dash (U+2013) sa mga saklaw ng numero gaya ng `1–9` o `2.1–2.8`. (test)
- **Walang gasgas na parirala.** Huwag gamitin ang "not only ... but also", "but also", o "load-bearing". Iwasan ang "It's important to note",
  "In today's fast-paced world", "It's crucial to consider", "It appears that", "One could argue", at ang pormulang "it's not just X, it's Y".
  (test, para sa unang tatlo)
- **Ipaliwanag ang mga termino sa unang gamit.** Buuin ang akronim at ipaliwanag ang jargon sa unang paggamit ng bawat paksa, halimbawa "mean
  time to recovery (MTTR)."
- **I-link sa Wikipedia ang mga pangunahing konsepto** sa unang pagbanggit, minsan bawat paksa, sa prosa lang. Anyo:
  `[term](https://en.wikipedia.org/wiki/Article_Title)`. Hindi kailanman sa pamagat, talahanayan, code, o seksiyon ng sanggunian. (test ang
  anyo ng link)
- **Mga tunay na sanggunian lang.** May-akda at pamagat ng tunay na akda. Walang inimbentong pamagat, may-akda, o URL.
- **Pangalanan ang paraan ng paggi-game.** Isinasaad ng paksa ng pamilya ng sukatan kung paano ginagi-game ang sukatan at anong guardrail ang
  nakahuhuli (paksa 1.2).

## Tinig

- Mainit, tuwiran, nakahihikayat. Kausapin ang mambabasa bilang "kayo". Maiikling pangungusap, payak na salita. Unahin ang punto.
- May paninindigan at praktikal. Walang kinikilingang vendor. Pangalanan lang ang produkto bilang makatotohanang halimbawa.

## Istruktura (test)

- Ginagamit ng mga paksang may nilalaman ang eksaktong pagkakasunod ng seksiyon sa [`chapter-template.md`](chapter-template.md).
- Ang unang pamagat ay `# N.M Title` (may tuldok na bilang ng paksa), at tumutugma sa `PP-CC` na unlaping may zero ng file.
- Tuloy-tuloy ang pagbilang sa loob ng bawat bahagi at nagsisimula sa N.0.

## Pagkatapos mag-edit

- Kung binago ang hanay ng mga paksa, i-update ang `spec/structure.md` at patakbuhin ang `just nav`.
- Laging patakbuhin ang `just test`.
