# Dwar dan il-proġett

Dokumentazzjoni tal-proġett għall-ktieb: kif huwa magħmul, kif tibnih u tiċċekkjah, u fejn jinsab is-sors tal-verità. Għall-ktieb innifsu, ara l-[werrej](../index.md).

## Mappa tal-proġett

- **Il-ktieb:** ippubblikat f'erba' lokali taħt `locales/`; ara [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Dan il-lokal, `en-gb-oxendict/topics/` (63 fajl), `en-gb-oxendict/front-matter/`, u l-appendiċi fil-Parti 9 huma s-sors miktub bl-idejn; `en-001`, `en-gb`, u `en-us` huma derivati minnu.
- **Sors tal-verità:** `spec/` fil-għerq tar-repożitorju (mhux ippubblikat fis-sit). L-istruttura hija ddikjarata f'`spec/structure.md`, ir-regoli tal-kitba f'`spec/conventions.md`, u l-ortografija f'`spec/oxford-spelling.md`. Kull ħaġa oħra hija mibnija biex taqbel.
- **Għodda:** `tools/localize.py` jidderiva t-tliet lokali l-oħra; `tools/gen_nav.py` jiġġenera n-navigazzjoni; `tests/validate.py` jinforza l-ispeċifikazzjoni; il-`justfile` jorbothom flimkien.
- **Gwida għall-kontributuri:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) fil-għerq tar-repożitorju, u l-gwidi fis-[sezzjoni tal-kontribut](../contributing/index.md).

## Ibni u ċċekkja

Is-sett ta' validazzjoni jaħdem fuq Python 3 bl-ebda dipendenzi oħra u bl-ebda aċċess għan-network. Il-kompiti jitħaddmu permezz ta' [just](https://github.com/casey/just).

```sh
just test    # ivvalida l-istruttura, l-istil, il-links, u l-ispec kontra d-diska
just nav     # erġa' ġġenera l-fajls tan-navigazzjoni
just check   # nav, imbagħad test
just stats   # għadd ta' suġġetti u kliem
```

Dan ir-repożitorju jżomm il-kontenut u l-ispeċifikazzjoni tal-ktieb. Jiġi rrendjat f'websajt mir-repożitorju separat [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Kif jaħdem hawn l-iżvilupp immexxi mill-ispeċifikazzjoni

L-ispeċifikazzjoni tiġi l-ewwel. `spec/structure.md` tgħid liema suġġetti jeżistu u kif huma nnumerati. `spec/conventions.md` tgħid kif għandhom jinkitbu. Is-suġġetti jinkitbu biex jissodisfaw it-tnejn. `tools/gen_nav.py` jidderiva n-navigazzjoni mis-suġġetti, u `tests/validate.py` jiċċekkja r-riżultat lura kontra l-ispeċifikazzjoni. Jekk is-suġġetti u l-ispeċifikazzjoni qatt ma jaqblux, it-testijiet ifallu, li huwa s-sinjal biex jerġgħu jinġiebu f'qbil.

Dan iżomm it-tiżżerżiq barra: bidla hija "lesta" biss meta l-ispeċifikazzjoni, is-suġġetti, in-navigazzjoni ġġenerata, u t-testijiet kollha jaqblu.

## Deċiżjonijiet tad-disinn li jixirqilhom li tkun tafhom

- **Suġġetti ċatti u nnumerati bid-deċimali.** Il-fajls huma `locales/<locale>/topics/PP-CC-slug.md`, l-istess slug f'kull lokal. Il-parti hija numru sħiħ; is-suġġett huwa deċimali; N.0 hija l-introduzzjoni tal-parti. Dan iżomm identifikaturi stabbli u jippermetti li l-għodda tirranġa u tiġbor mingħajr siġra ta' direttorji.
- **Lokal wieħed miktub bl-idejn, tlieta derivati.** `en-gb-oxendict` huwa l-ortografija Oxford, l-istil tad-dar tal-biċċa l-kbira tal-korpi internazzjonali tal-istandards (ara `spec/oxford-spelling.md`); `en-001`, `en-gb`, u `en-us` huma derivati mekkanikament minnu, sabiex it-traduzzjoni qatt ma titbiegħed mis-sors.
- **Navigazzjoni ġġenerata.** Il-werrej, il-paġna tal-kontenut, u l-indiċi tas-suġġetti huma ġġenerati, sabiex qatt ma jitbiegħdu mis-suġġetti.
- **Testijiet offline u bla dipendenzi.** Is-sett juża biss il-librerija standard sabiex jaħdem kullimkien, inklużi CI u pre-commit hooks.
- **Il-kross-referenzi jibqgħu test sempliċi.** Il-proża tirreferi għas-suġġetti bin-numru deċimali ("see topic 2.1"), kif teħtieġ l-ispeċifikazzjoni; is-sit tar-rendering huwa responsabbli li jdawwar dawk ir-referenzi f'links.
- **L-ebda em-dashes, bir-regola u bit-test.** Għażla deliberata ta' stil, infurzata sabiex tibqa' vera hekk kif il-ktieb jikber.
- **Kull familja ta' metriki ssemmi l-vettur tal-manipulazzjoni tagħha stess.** Din hija r-regola waħda fil-mudell li m'għandha l-ebda ekwivalenti fil-proġett ħu `software-engineering-guide`: teżisti għax is-suġġett kollu ta' dan il-ktieb huwa l-kejl, għalhekk ir-riskju tal-kejl innifsu jrid ikun ta' prima klassi, mhux impliċitu.

## Qari addizzjonali

- [Kitba](../contributing/authoring.md) : kif tikteb u teditja suġġetti.
- [Navigazzjoni](../contributing/navigation.md) : kif jaħdmu l-fajls iġġenerati.
- [Ittestjar](../contributing/testing.md) : x'jiċċekkjaw it-testijiet u kif tirranġa l-fallimenti.
- [Eżempji](../examples/index.md) : eżempji żgħar u konkreti.
- [Changelog](changelog.md) : storja tal-bidliet notevoli.
