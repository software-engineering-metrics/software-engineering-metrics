# Gudunmawa

Na gode da taimakawa wajen inganta wannan littafi. Ana maraba da gudunmawa na kowane girma, daga gyaran kuskuren rubutu zuwa rubuta sabon batu.

## Ƙa'idodin tushe

Littafin yana bin tsayayyen salon gida. Muhimman abubuwan:

- Babu em-dash. Yi amfani da waƙafi, colon, maƙala, ko jimloli biyu.
- Babu kalmomin cikawa na yau da kullum ("not only ... but also", "load-bearing", da makamantansu).
- Rubutu mai ɗumi, sauƙi, kai tsaye. Yi wa mai karatu magana da "kai/ke." Gajerun jimloli.
- Bayyana kalmomi lokacin amfani da su na farko. Haɗa muhimman ra'ayoyi zuwa Wikipedia a ambaton farko.
- Majiyoyi na gaske kawai.
- Kowane batun iyalin ma'auni yana ambaton hanyar yaudararsa da shingen kariyarsa.

Cikakkun ƙa'idodin suna cikin `spec/conventions.md` a tushen ma'ajiyar, kuma taƙaitaccen sigar ita ce [ƙa'idodin salo](qaidodin-salo.md). Gwaje-gwajen suna tilasta ɓangarorin inji.

## Shiri

Kana buƙatar Python 3 da [just](https://github.com/casey/just). Wannan ma'ajiya tana riƙe da abun cikin littafin da ƙayyadaddunsa, da shafin SvelteKit (`software-engineering-metrics.github.io/`) da yake mayar da shi zuwa gidan yanar gizo da aka buga.

```sh
just         # jera ayyuka
just test    # gudanar da gwajin tabbatarwa
just nav     # sake samar da fayilolin jagora da aka samar
just stats   # ƙidayar batutuwa da kalmomi
```

## Yin canji

1. Karanta jagorar da ta dace: [rubutu](rubutu.md) don batutuwa, [jagora](jagora.md) don fayilolin da aka samar, [gwaji](gwaji.md) don gwaje-gwajen.
2. Yi mafi ƙarancin canjin da zai yi aikin.
3. Idan ka ƙara, cire, sake suna, ko sake lamba batu, sabunta `spec/structure.md` a tushen ma'ajiyar kuma ka gudanar da `just nav`.
4. Gudanar da `just test`. Dole ya wuce.
5. Ƙara shigarwar layi ɗaya zuwa [rajistar canje-canje](../aiki/rajistar-canje-canje.md) ƙarƙashin **Unreleased**.

## Abin da za a yi aiki a kai

- Gyara kurakurai, sassa marasa haske, ko nuni da suka tsufa.
- Inganta misalai, musamman na zahiri na babban kamfani da gwamnati.
- Tabbatar da majiyoyi a kan tushe na gaske.
- Cika giɓi a rufe batu ba tare da karya samfurin ba.

## Abin da za a guje wa

- Kada ka gyara fayilolin da aka samar da hannu (`README.md`, `index.md` na kowane locale, `front-matter/table-of-contents.md`, da `topics/09-07-index.md`). Canja batutuwan maimakon, sa'an nan ka gudanar da `just nav`.
- Kada ka gyara `en-001`, `en-gb`, ko `en-us` kai tsaye; ana samo su daga `en-gb-oxendict` ta `tools/localize.py`.
- Kada ka ƙara batu ba tare da sabunta `spec/structure.md` ba.
- Kada ka gabatar da em-dash ko kalmomin da aka hana; gwaje-gwajen za su gaza.

## Bayar da rahoton matsaloli

Buɗe issue da yake bayyana matsalar, fayil da batun, kuma, inda ya dace, ingantaccen tushe ko majiya. Ƙananan rahotanni, na musamman sun fi sauƙin aiki a kansu.
