# Pagsubok: ang hanay ng pagpapatunay

## Patakbuhin ito

```sh
just test
# o
python3 tests/validate.py
```

Tumatakbo ito saanman at Python 3 lang ang kailangan (walang third-party na package, walang network). Nagpi-print ng isang linya bawat
pagsusuri at lumalabas nang hindi zero kung may bumagsak, kaya gumagana sa CI at bilang pre-commit hook.

## Ano ang sinusuri

- **Inaasahang bilang ng paksa** (ang constant sa itaas ng script).
- **Tuloy-tuloy na pagbilang** sa loob ng bawat bahagi, simula sa N.0.
- **Tumutugma ang H1 sa desimal ng pangalan ng file** sa bawat paksa.
- **Tumutugma ang mga pamagat na H1 sa `spec/structure.md`** titik bawat titik, hindi lang ang desimal sa unahan.
- **Mga kinakailangang seksiyon** na nasa bawat paksang may nilalaman (Bahagi 1 hanggang 8, paksa N.1 pataas), **sa eksaktong pagkakasunod ng
  template**.
- **Pinakamababang bilang ng salita** sa bawat paksang may nilalaman (1,500 salita), na may allowlist sa script para sa sadyang eksepsiyon.
- **Walang em-dash** sa anumang Markdown na file.
- **En-dash sa pagitan lang ng mga digit**, kaya pumapasa ang "2.1–2.8" at bumabagsak ang iba pa.
- **Walang ipinagbabawal na parirala** ("not only", "but also", "load-bearing").
- **Nareresolba ang lahat ng panloob na `.md` na link.**
- **Tumuturo sa tunay na paksa ang mga cross-reference sa prosa**: bumabagsak ang pagtukoy sa bilang ng paksang walang katumbas na file sa
  disk, gamit ang parehong padron ng pagtukoy na ginagamit ng awtomatikong pag-link ng paksa sa inilathalang site.
- **Maayos ang anyo ng mga link sa Wikipedia** (`https://en.wikipedia.org/wiki/...`).
- **Tumutugma ang `spec/structure.md` sa mga file sa disk**, sa magkabilang direksiyon.
- **Nili-link ng README, home page, at pahina ng nilalaman ang bawat paksa.**

## Kapag bumagsak ang pagsusuri

Pinangangalanan ng bumagsak na linya ang file at problema. Karaniwang ayos:

- May em-dash: baguhin ang pangungusap para alisin ang mahabang gitling. Huwag basta burahin.
- Kulang na seksiyon: idagdag ang nawawalang seksiyong `##` mula sa template ng paksa.
- Di-pagtugma ng istruktura: nagdagdag o nagpalit ng pangalan ng paksa nang hindi ina-update ang `spec/structure.md`, o kabaligtaran. Ibalik
  sa pagkakatugma.
- Sirang link: ayusin ang landas, o i-update matapos magpalit ng pangalan.
- Puwang sa pagbilang: magpalit ng bilang para tuloy-tuloy ang bahagi mula N.0.

## Lampas sa hanay ng pagpapatunay

- Pinatatakbo ng `just spell` ang [codespell](https://github.com/codespell-project/codespell) sa buong repository. Nasa seksiyong
  `[tool.codespell]` ng `pyproject.toml` ang configuration, pati listahan ng binabalewalang huwad na positibo.
- Nagpi-print ang `just stats` ng ulat na Markdown (bilang ng salita bawat paksa, maninipis na paksa, link sa Wikipedia, entry ng sanggunian)
  mula sa `tools/stats.py`.

## Tuluy-tuloy na integrasyon

- Tumatakbo ang `.github/workflows/test.yml` sa bawat pull request at sa mga push sa sangang hindi main: ang hanay ng pagpapatunay at
  codespell. Hindi nagbu-build o nagde-deploy ng site ang repository na ito; sa hiwalay na repository na
  `software-engineering-metrics.github.io` nangyayari ang pag-render.
- Sinusuri ng `.github/workflows/links.yml` ang mga panlabas na link linggu-linggo gamit ang [lychee](https://github.com/lycheeverse/lychee)
  (mga padron na binabalewala sa `.lycheeignore`) at pinananatili ang resulta sa iisang isyu na "Link checker report". Sadyang hindi isinama
  sa landas ng PR ang mga panlabas na link.

## Hindi saklaw ng mga test

Sinusuri ng hanay ang istruktura at estilo, hindi katotohanan. Hindi nito masasabi kung tunay ang sanggunian o tumpak ang prosa. Patunayan nang
kamay o sa pananaliksik ang mga sipi at katotohanan. Kailangan din ng pagsusuri sa network ang pag-iral ng link sa Wikipedia (hiwalay sa anyo
ng link), na sadyang iniwan ng hanay para makatakbo nang offline.
