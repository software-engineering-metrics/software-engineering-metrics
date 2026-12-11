# Gwaji: tsarin tabbatarwa

## Gudanar da shi

```sh
just test
# ko
python3 tests/validate.py
```

Yana gudana daga ko'ina kuma yana buƙatar Python 3 kawai (babu fakiti na waje, babu hanyar sadarwa). Yana buga layi ɗaya don kowane bincike kuma yana fita da lambar da ba sifili ba idan kowane bincike ya gaza, don haka yana aiki a CI da kuma a matsayin pre-commit hook.

## Abin da yake bincika

- **Adadin batutuwan da ake tsammani** (madaidaicin da ke saman rubutun).
- **Lambobi masu ci gaba** a cikin kowane sashe, farawa daga N.0.
- **H1 yana dacewa da sunan fayil** na lambar ƙima ga kowane batu.
- **Taken H1 suna dacewa da `spec/structure.md`** harafi-da-harafi, ba lambar farko kawai ba.
- **Sassan da ake buƙata** suna cikin kowane batun abun ciki (Sassa 1 zuwa 8, batu N.1 zuwa sama), **daidai bisa tsarin samfurin**.
- **Mafi ƙarancin adadin kalmomi** ga kowane batun abun ciki (kalmomi 1,500), da jerin izini a cikin rubutun don keɓancewa da gangan.
- **Babu em-dash** a kowane fayil na Markdown.
- **En-dash tsakanin lambobi kawai**, don "2.1–2.8" ya wuce kuma komai ya gaza.
- **Babu kalmomin da aka hana** ("not only", "but also", "load-bearing").
- **Duk hanyoyin `.md` na ciki suna warwarewa.**
- **Nuni a rubutu suna nuna ga batutuwa na gaske**: nuni ga lambar batu ba tare da fayil da ya dace a faifai ba yana gazawa, ta amfani da tsarin nuni iri ɗaya da haɗa hanyoyin batu ta atomatik na shafin da aka buga.
- **Hanyoyin Wikipedia suna da siffa daidai** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` yana dacewa da fayilolin da ke faifai**, a duka kwatance biyu.
- **README, shafin gida, da shafin abubuwan da ke ciki suna haɗa kowane batu.**

## Idan bincike ya gaza

Layin da ya gaza yana ambaton fayil da matsalar. Gyare-gyare na gama-gari:

- An sami em-dash: sake rubuta jimlar don cire dash ɗin. Kada ka kawai share shi.
- Sashe ya ɓace: ƙara sashen `##` da ya ɓace daga samfurin batu.
- Rashin daidaiton tsari: ka ƙara ko sake sunan batu ba tare da sabunta `spec/structure.md` ba, ko akasin haka. Mayar da su daidai.
- Hanya ta karye: gyara hanyar, ko sabunta ta bayan sake suna.
- Gibin lamba: sake lamba don sashe ya ci gaba daga N.0.

## Bayan tsarin tabbatarwa

- `just spell` yana gudanar da [codespell](https://github.com/codespell-project/codespell) a kan ma'ajiyar. Saitin, har da jerin kuskuren ƙarya da za a yi watsi da su, shi ne sashen `[tool.codespell]` a cikin `pyproject.toml`.
- `just stats` yana buga rahoton Markdown (adadin kalmomi na kowane batu, batutuwa masu ƙanƙanta, hanyoyin Wikipedia, shigarwar majiyoyi) daga `tools/stats.py`.

## Ci gaba da haɗawa

- `.github/workflows/test.yml` yana gudana a kan kowane pull request da kuma turawa zuwa rassa marasa main: tsarin tabbatarwa da codespell. Wannan ma'ajiya ba ta gina ko tura shafi ba; ana yin mayarwa a ma'ajiyar `software-engineering-metrics.github.io` daban.
- `.github/workflows/links.yml` yana bincika hanyoyin waje kowane mako da [lychee](https://github.com/lycheeverse/lychee) (tsarin watsi a cikin `.lycheeignore`) kuma yana ajiye sakamakon a cikin issue guda na "Link checker report". Hanyoyin waje ba sa cikin hanyar PR da gangan.

## Abin da gwaje-gwajen ba su rufe ba

Tsarin yana bincika tsari da salo, ba gaskiya ba. Ba zai iya gane ko majiya ta gaske ce ko rubutu daidai ne. Tabbatar da majiyoyi da gaskiya da hannu ko ta hanyar bincike. Wanzuwar hanyar Wikipedia (sabanin siffar hanyar) ita ma tana buƙatar binciken hanyar sadarwa, da tsarin ya bar shi da gangan don ya gudana ba tare da intanet ba.
