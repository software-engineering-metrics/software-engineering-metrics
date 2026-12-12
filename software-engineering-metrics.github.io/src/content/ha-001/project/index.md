# Game da wannan aiki

Takardun aikin littafin: yadda aka haɗa shi, yadda ake gina shi da bincika shi, da inda tushen gaskiya yake. Don littafin kansa, duba [teburin abubuwan da ke ciki](../index.md).

## Taswirar aikin

- **Littafin:** an buga shi a cikin locale da yawa a ƙarƙashin `locales/`; duba [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Wannan locale, `en-gb-oxendict/topics/` (fayiloli 63), `en-gb-oxendict/front-matter/`, da ƙarin bayanai a Sashe na 9 su ne tushen da aka rubuta da hannu; `en-001`, `en-gb`, da `en-us` an samo su daga gare shi.
- **Tushen gaskiya:** `spec/` a tushen ma'ajiya (ba a buga shi a shafin ba). Ana bayyana tsari a `spec/structure.md`, ƙa'idodin rubutu a `spec/conventions.md`, da rubutun harafi a `spec/oxford-spelling.md`. Duk sauran an gina su don su dace.
- **Kayan aiki:** `tools/localize.py` yana samo sauran locale uku; `tools/gen_nav.py` yana samar da jagora; `tests/validate.py` yana tilasta ƙayyadaddun; `justfile` yana haɗa su.
- **Jagorar masu ba da gudunmawa:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) a tushen ma'ajiya, da jagororin da ke cikin [sashen gudunmawa](../contributing/index.md).

## Gina da bincika

Tsarin tabbatarwa yana gudana a kan Python 3 ba tare da wani abin dogaro ba kuma ba tare da hanyar sadarwa ba. Ana gudanar da ayyuka ta [just](https://github.com/casey/just).

```sh
just test    # tabbatar da tsari, salo, hanyoyi, da ƙayyadaddun-da-faifai
just nav     # sake samar da fayilolin jagora da aka samar
just check   # nav, sa'an nan test
just stats   # ƙidayar batutuwa da kalmomi
```

Wannan ma'ajiya tana riƙe da abun cikin littafin da ƙayyadaddunsa. Ana mayar da shi zuwa gidan yanar gizo ta ma'ajiyar [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io) daban.

## Yadda ci gaban da ƙayyadaddun ke jagoranta yake aiki a nan

Ƙayyadaddun suna zuwa da farko. `spec/structure.md` yana faɗin waɗanne batutuwa suke wanzuwa da yadda ake lamba su. `spec/conventions.md` yana faɗin yadda dole a rubuta su. Ana rubuta batutuwan don su cika duka biyun. `tools/gen_nav.py` yana samo jagora daga batutuwan, kuma `tests/validate.py` yana duba sakamakon a kan ƙayyadaddun. Idan batutuwan da ƙayyadaddun suka saɓa, gwaje-gwajen suna gazawa, wanda alama ce ta mayar da su daidai.

Wannan yana hana karkacewa: canji "ya kammala" ne kawai lokacin da ƙayyadaddun, batutuwa, jagorar da aka samar, da gwaje-gwaje duka sun yarda.

## Shawarwarin ƙira da suka cancanci sani

- **Batutuwa masu faɗi, masu lambar ƙima.** Fayiloli sune `locales/<locale>/topics/PP-CC-slug.md`, slug iri ɗaya a kowane locale. Sashe lamba ce cikakkiya; batu lamba ce ta ƙima; N.0 gabatarwar sashe ne. Wannan yana kiyaye tabbatattun masu ganowa kuma yana barin kayan aiki su jera su haɗa ba tare da bishiyar kundin adireshi ba.
- **Locale ɗaya da aka rubuta da hannu, uku da aka samo.** `en-gb-oxendict` rubutun Oxford ne, salon gida na yawancin hukumomin ma'auni na ƙasa da ƙasa (duba `spec/oxford-spelling.md`); `en-001`, `en-gb`, da `en-us` an samo su ta inji daga gare shi, don fassara kada ta karkace daga tushe.
- **Jagorar da aka samar.** Teburin abubuwan da ke ciki, shafin abubuwan da ke ciki, da fihirisar batutuwa ana samar da su, don kada su karkace daga batutuwan.
- **Gwaje-gwaje ba tare da intanet ba, ba tare da abin dogaro ba.** Tsarin yana amfani da ɗakin karatu na yau da kullum kawai don ya gudana a ko'ina, har da CI da pre-commit hooks.
- **Nuni suna zama rubutu sarari.** Rubutu yana nuni ga batutuwa ta lamba ta ƙima ("duba batu 2.1"), kamar yadda ƙayyadaddun suka buƙata; shafin da yake mayarwa shi ke da alhakin mayar da waɗannan nuni zuwa hanyoyi.
- **Babu em-dash, ta ƙa'ida da ta gwaji.** Zaɓin salo da gangan, ana tilasta shi don ya ci gaba da zama gaskiya yayin da littafin yake girma.
- **Kowane iyalin ma'auni yana ambaton hanyar yaudararsa.** Wannan ita ce ƙa'ida ɗaya a cikin samfurin da ba ta da makamanciya a aikin `software-engineering-guide` na 'yar'uwa: tana wanzuwa domin duk batun wannan littafi shi ne aunawa, don haka haɗarin aunawa kanta dole ne ya zama na farko, ba a bayyana a fakaice ba.

## Ƙarin karatu

- [Rubutu](../contributing/authoring.md) : rubuta da gyara batutuwa.
- [Jagora](../contributing/navigation.md) : yadda fayilolin da aka samar suke aiki.
- [Gwaji](../contributing/testing.md) : abin da gwaje-gwajen suke bincika da yadda ake gyara gazawa.
- [Misalai](../examples/index.md) : ƙananan misalai na zahiri.
- [Rajistar canje-canje](changelog.md) : tarihin muhimman canje-canje.
