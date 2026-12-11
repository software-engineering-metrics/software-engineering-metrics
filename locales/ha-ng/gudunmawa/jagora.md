# Jagora: yadda fayilolin da aka samar suke aiki

Ga kowane locale, ana samar da kayan jagora huɗu daga batutuwan wannan locale, ba a rubuta su da hannu ba (da `README.md`, wanda ake samarwa sau ɗaya don locale na tunani, `en-gb-oxendict`):

- `README.md` (teburin abubuwan da ke ciki a shafin gida na ma'ajiya; locale na tunani kawai)
- `locales/<locale>/index.md` (shafin gida na gidan yanar gizo da aka buga)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (fihirisar batutuwa, da hanyoyi)

Ana samar da su ta [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Kada ka gyara su da hannu, domin samarwa ta gaba za ta share canjinka.

## Yaushe za a sake samarwa

Gudanar da `just nav` (ko `python3 tools/gen_nav.py`) duk lokacin da ka:

- ƙara, cire, sake suna, ko sake lamba batu, ko
- canja kanun `# N.M Title` na batu (teburin abubuwan da ke ciki yana amfani da shi).

Gudanar da `python3 tools/localize.py` da farko idan ka canja wani abu a ƙarƙashin `locales/en-gb-oxendict/`, don batutuwan sauran locale uku (da taken da aka samar) su kasance na zamani kafin `gen_nav.py` ya karanta su; duba [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Yadda yake aiki

Ga kowane locale, `gen_nav.py` yana karanta kowane fayil `locales/<locale>/topics/*.md`, yana jera bisa lambar ƙima, yana haɗawa bisa sashe, kuma:

- yana gina teburin abubuwan da ke ciki sashe-da-sashe daga taken H1 na kowane batu,
- yana rubuta shi cikin `locales/<locale>/index.md` da `locales/<locale>/front-matter/table-of-contents.md` (kuma, ga locale na tunani kawai, `README.md`),
- yana bincika batutuwan abun ciki (Sassa 1 zuwa 8) don jerin kalmomi masu mahimmanci, yana rubuta fihirisar batutuwa zuwa `locales/<locale>/topics/09-07-index.md`.

Rubutun gama-gari (sakin layi na gabatarwa, "Yadda ake karanta wannan littafi", "Jigogi masu ratsawa", da taken sassa) ana fassara su kamar rubutun batu, ta ayyukan locale na `tools/localize.py`, don shafukan da aka samar su karanta a hankali a kowane locale.

Taken sassa suna cikin ƙamus `PART_TITLES` kusa da saman rubutun. Mai samarwa yana amfani da kanun sassa irin na colon ("Part 2: Delivery and Flow Metrics"), ba em-dash ba.

## Abin da ba ya taɓawa

Ƙayyadaddun da ke tushen ma'ajiya (`spec/index.md`, `spec/structure.md`, da abokansa) tushen gaskiya ne da aka rubuta da hannu. Mai samarwa ba ya rubuta shi, kuma ba ɓangare na gidan yanar gizo da aka buga ba. Idan ka canja tsari, sabunta `spec/structure.md` da kanka, sa'an nan ka gudanar da `just nav` don fayilolin da aka samo kuma `just test` don tabbatar da cewa komai ya daidaita.
