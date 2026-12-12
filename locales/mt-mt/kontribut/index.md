# Kontribut

Grazzi talli tgħin ittejjeb dan il-ktieb. Kontributi ta' kull daqs huma milqugħa, minn tiswija ta' żball tipografiku sa kitba ta' suġġett ġdid.

## Regoli bażiċi

Il-ktieb isegwi stil tad-dar strett. L-essenzjali:

- L-ebda em-dashes. Uża virgola, żewġ tikek, parentesi, jew żewġ sentenzi.
- L-ebda frażi stereotipata ("not only ... but also", "load-bearing", u simili).
- Kitba sħuna, ċara, u diretta. Indirizza lill-qarrej bħala "int". Sentenzi qosra.
- Iddefinixxi t-termini mal-ewwel użu. Orbot il-kunċetti ewlenin mal-Wikipedia mal-ewwel tismija.
- Referenzi reali biss.
- Kull suġġett ta' familja ta' metriki jsemmi l-vettur tal-manipulazzjoni u l-garanzija tiegħu.

Ir-regoli sħaħ jinsabu f'`spec/conventions.md` fil-għerq tar-repożitorju, u l-verżjoni qasira hija [ir-regoli tal-istil](style-rules.md). It-testijiet jinfurzaw il-partijiet mekkaniċi.

## Setup

Għandek bżonn Python 3 u [just](https://github.com/casey/just). Dan ir-repożitorju jżomm il-kontenut u l-ispeċifikazzjoni tal-ktieb, flimkien mas-sit SvelteKit (`software-engineering-metrics.github.io/`) li jirrendih fil-websajt ippubblikata.

```sh
just         # elenka l-kompiti
just test    # ħaddem is-sett ta' validazzjoni
just nav     # erġa' ġġenera l-fajls tan-navigazzjoni
just stats   # għadd ta' suġġetti u kliem
```

## Kif tagħmel bidla

1. Aqra l-gwida relevanti: [kitba](authoring.md) għas-suġġetti, [navigazzjoni](navigation.md) għall-fajls iġġenerati, [ittestjar](testing.md) għat-testijiet.
2. Agħmel l-iżgħar bidla li tagħmel ix-xogħol.
3. Jekk żidt, neħħejt, semmejt mill-ġdid, jew innumerajt mill-ġdid suġġett, aġġorna `spec/structure.md` fil-għerq tar-repożitorju u ħaddem `just nav`.
4. Ħaddem `just test`. Irid jgħaddi.
5. Żid daħla ta' linja waħda fil-[changelog](../progett/changelog.md) taħt **Unreleased**.

## Fuq xiex taħdem

- Irranġa żbalji, passaġġi mhux ċari, jew referenzi skaduti.
- Tejjeb l-eżempji, speċjalment dawk konkreti tal-intrapriża u tal-gvern.
- Ivverifika ċ-ċitazzjonijiet kontra sorsi reali.
- Imla l-vojt fil-kopertura ta' suġġett mingħajr ma tkisser il-mudell.

## X'għandek tevita

- Teditjax il-fajls iġġenerati bl-idejn (`README.md`, `index.md` ta' kull lokal, `front-matter/table-of-contents.md`, u `topics/09-07-index.md`). Ibdel is-suġġetti u ħaddem `just nav` minflok.
- Teditjax direttament `en-001`, `en-gb`, jew `en-us`; huma derivati minn `en-gb-oxendict` permezz ta' `tools/localize.py`.
- Iżżidx suġġett mingħajr ma taġġorna wkoll `spec/structure.md`.
- Iddaħħalx em-dashes jew il-frażijiet projbiti; it-testijiet se jfallu.

## Rappurtar ta' problemi

Iftaħ issue li tiddeskrivi l-problema, il-fajl u s-suġġett, u, fejn relevanti, is-sors jew ir-referenza korretta. Rapporti żgħar u speċifiċi huma l-aktar faċli biex taġixxi fuqhom.
