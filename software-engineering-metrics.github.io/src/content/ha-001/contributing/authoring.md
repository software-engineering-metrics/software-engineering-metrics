# Rubutu: rubuta da gyara batutuwa

## Kafin ka rubuta

- Karanta [ƙa'idodin salo](style-rules.md) da `spec/conventions.md` a tushen ma'ajiyar.
- Duba `spec/structure.md` a tushen ma'ajiyar don ganin inda batun yake da wace lamba ya kamata ya samu.

## Rubuta sabon batu

1. Zaɓi sashe da lamba ta ƙima ta gaba da ba a ɗauka ba a wannan sashe. Lambobi suna ci gaba ba tare da gibi ba, don haka sabon batu yawanci yana ɗaukar lamba ta gaba bayan ta ƙarshe a sashensa.
2. Ƙirƙiri `locales/en-gb-oxendict/topics/PP-CC-slug.md` (an cika da sifili, an raba da dash, misali `02-01-...`) daga [samfurin batu](chapter-template.md). Rubuta shi da rubutun Oxford (duba `spec/oxford-spelling.md`); kada ka taɓa gyara sauran locale uku kai tsaye.
3. Rubuta bisa samfurin. Kowane batun abun ciki yana buƙatar duk sassansa: bayani, muhimman ƙa'idoji, shawarwari, fa'idodi da rashin fa'idodi (da tebur), tambayoyin tattaunawa, mahangar ɓangarori (sabon kamfani, ƙaramar sana'a, babban kamfani, gwamnati), misalai (ɗaya na babban kamfani, ɗaya na gwamnati), hujjar kasuwanci, mummunan halaye, samfurin balaga mai matakai biyar, ra'ayoyin tattaunawa, muhimman abubuwan koyo, da majiyoyi.
4. Ambaci hanyar yaudara. Kowane iyalin ma'auni yana buƙatar amsa a fili ga "yaya tawaga take sa wannan lamba ta yi kyau ba tare da inganta abin da take aunawa ba, kuma wane shingen kariya yake kama hakan" (duba batu 1.2).
5. Bayyana kalmomi lokacin amfani da su na farko. Ƙara hanyoyin Wikipedia zuwa muhimman ra'ayoyi a ambaton farko, a cikin rubutu kawai.
6. Yi nuni ga batutuwa masu alaƙa ta lamba ta ƙima, misali "(batu 2.1)."
7. Ƙara batun zuwa `spec/structure.md`.
8. Idan gabatarwar sashe (N.0) tana jera batutuwanta, ƙara maki a can.
9. Gudanar da `python3 tools/localize.py` don samo batun zuwa `en-001`, `en-gb`, da `en-us`.
10. Gudanar da `just nav`, sa'an nan `just test`.

## Gyara batun da ya riga ya wanzu

- Kiyaye tsarin sassa da kanun labarai. Gwaje-gwaje suna bincika cewa batutuwan abun ciki har yanzu suna da kowane sashe da ake buƙata.
- Kiyaye ma'anoni a cikin rubutu, hanyoyin Wikipedia, tebura, da jerin majiyoyi sai dai idan gyaran musamman game da su ne.
- Kada ka gabatar da em-dash ko kalmomin da aka hana. Idan kana sake faɗa, sake rubuta maimakon sauke dash.
- Gudanar da `python3 tools/localize.py` daga baya don sake samo `en-001`, `en-gb`, da `en-us` daga tushen `en-gb-oxendict` da aka gyara.

## Sake suna ko sake lamba

- Sake sunan fayil a cikin `locales/en-gb-oxendict/`, sabunta kanun `# N.M Title`, sabunta `spec/structure.md`, kuma sabunta kowane nuni da yake nuna tsohuwar lamba.
- Gudanar da `python3 tools/localize.py` don sake sunan fayil a sauran locale uku ma (yana samo duka huɗu daga hanyoyin dangi iri ɗaya).
- Gudanar da `just nav` da `just test`. Gwaje-gwajen za su nuna rashin daidaiton H1 da sunan fayil, gibin lamba, locale da ya karkata daga tushe, ko hanyar da ta karye.

## Tunatarwar sauti

Rubuta kamar abokin aiki mai gogewa da yake son mai karatu ya yi nasara. Mai ɗumi, mai sauƙi, kai tsaye, kuma mai amfani. Gajerun jimloli. Babu cikawa.
