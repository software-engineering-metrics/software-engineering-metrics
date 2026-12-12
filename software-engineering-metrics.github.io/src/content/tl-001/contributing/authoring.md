# Pagsulat: pagsulat at pag-edit ng paksa

## Bago sumulat

- Basahin ang [mga tuntunin sa estilo](style-rules.md) at ang `spec/conventions.md` sa ugat ng repository.
- Tingnan ang `spec/structure.md` sa ugat ng repository para makita kung saan nababagay ang paksa at anong bilang ang dapat.

## Pagsulat ng bagong paksa

1. Piliin ang bahagi at ang susunod na bakanteng desimal sa bahaging iyon. Tuloy-tuloy ang pagbilang, kaya karaniwang kinukuha ng bagong paksa
   ang susunod na bilang pagkatapos ng huli sa bahagi nito.
2. Gumawa ng `locales/en-gb-oxendict/topics/PP-CC-slug.md` (may zero sa unahan, unlaping pinaghihiwalay ng gitling, halimbawa
   `02-01-...`) mula sa [template ng paksa](chapter-template.md). Isulat sa baybay na Oxford (tingnan ang `spec/oxford-spelling.md`);
   huwag kailanman direktang i-edit ang tatlo pang locale.
3. Sumulat ayon sa template. Kailangan ng bawat paksang may nilalaman ang lahat ng seksiyon: pangkalahatang-ideya, mga pangunahing prinsipyo,
   rekomendasyon, mga kapalit (may talahanayan), mga tanong sa talakayan, pananaw ayon sa sektor (startup, maliit na negosyo, malaking
   organisasyon, pamahalaan), mga halimbawa (isang malaking organisasyon at isang pamahalaan), katwirang pangnegosyo, mga anti-pattern,
   limang-antas na modelo ng pagkahinog, mga ideyang pag-uusapan, mahahalagang punto, at mga sanggunian.
4. Pangalanan ang paraan ng paggi-game. Kailangan ng bawat pamilya ng sukatan ang hayag na sagot sa "paano pagagandahin ng team ang numerong
   ito nang hindi pinabubuti ang sinusukat, at anong guardrail ang nakahuhuli niyon" (tingnan ang paksa 1.2).
5. Ipaliwanag ang mga termino sa unang gamit. Magdagdag ng link sa Wikipedia sa mga pangunahing konsepto sa unang pagbanggit, sa prosa lang.
6. Tumukoy sa kaugnay na paksa gamit ang desimal, halimbawa "(paksa 2.1)."
7. Idagdag ang paksa sa `spec/structure.md`.
8. Kung inililista ng panimula ng bahagi (N.0) ang mga paksa nito, magdagdag ng bullet doon.
9. Patakbuhin ang `python3 tools/localize.py` para hanguin ang paksa sa `en-001`, `en-gb`, at `en-us`.
10. Patakbuhin ang `just nav`, saka `just test`.

## Pag-edit ng umiiral na paksa

- Panatilihing buo ang pagkakasunod ng seksiyon at mga pamagat. Sinusuri ng mga test na may bawat kinakailangang seksiyon pa rin ang mga paksang
  may nilalaman.
- Panatilihin ang mga inline na depinisyon, link sa Wikipedia, talahanayan, at listahan ng sanggunian maliban kung partikular na tungkol sa mga
  iyon ang edit.
- Huwag magpasok ng em-dash o ng mga ipinagbabawal na parirala. Kung binabago ang pagkakasabi, baguhin ang salita sa halip na magsingit ng
  gitling.
- Patakbuhin pagkatapos ang `python3 tools/localize.py` para muling hanguin ang `en-001`, `en-gb`, at `en-us` mula sa na-edit na
  pinagkunang `en-gb-oxendict`.

## Pagpapalit ng pangalan o bilang

- Palitan ang pangalan ng file sa `locales/en-gb-oxendict/`, i-update ang pamagat nitong `# N.M Title`, i-update ang
  `spec/structure.md`, at i-update ang bawat cross-reference na tumuturo sa lumang bilang.
- Patakbuhin ang `python3 tools/localize.py` para mapalitan din ang pangalan ng file sa tatlo pang locale (hinahango nito ang apat mula sa
  parehong relatibong landas).
- Patakbuhin ang `just nav` at `just test`. Ifa-flag ng mga test ang di-pagtugma ng H1 at pangalan ng file, puwang sa pagbilang, locale na
  naanod sa pinagkunan, o sirang link.

## Paalala sa tono

Sumulat gaya ng bihasang katrabahong gustong magtagumpay ang mambabasa. Mainit, payak, tuwiran, at kapaki-pakinabang. Maiikling pangungusap.
Walang pampuno.
