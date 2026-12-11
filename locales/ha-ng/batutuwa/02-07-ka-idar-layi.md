# 2.7 Ka'idar layi (queueing theory)

## Bayani da Dalili

**[Ka'idar layi](https://en.wikipedia.org/wiki/Queueing_theory)** ita ce nazarin lissafi na layukan jira. Tana da kama da baƙon abu a littafi game da ma'aunan injiniyancin manhaja har sai ka lura da
yawan abin da bututun isarwa yake layi gaske: pull request da yake jiran mai bita, commit da yake jiran na'urar CI, tikiti da yake jiran a ɗauka, saƙon tallafin abokin ciniki da yake
jiran amsa. Batu 2.4 ya riga ya gabatar da flow load da flow time kuma ya nuna cewa cika value stream fiye da kima yana sa isarwa ta yi jinkiri sosai, kuma batutuwa 2.5 da 2.6 sun nuna cewa
yawancin lokacin isarwa lokacin jira ne, ba lokacin aiki ba. Ka'idar layi ita ce lissafin da yake ƙasa da yake bayyana dalilin da duk wannan gaskiya ne, ba tsarin da aka lura ba kawai.

Sakamakon da ya fi amfani guda shi ne **[dokar Little](https://en.wikipedia.org/wiki/Little%27s_law)**, ka'ida da masanin binciken ayyuka John Little ya tabbatar a 1961: matsakaicin yawan item a
cikin tsari tsayayye yana daidai da matsakaicin ƙimar da item suke iso, da aka ninka da matsakaicin lokacin da kowane item yake kashewa a cikin tsarin. Batu 2.4 ya riga ya yi amfani da wannan sakamako a
ƙarƙashin sunayen Flow Framework na kansa, flow load yana daidai da ƙimar isowa da aka ninka da flow time. A cikin ƙamus mafi faɗi na littafin nan yana karantuwa kuma a matsayin aiki a cikin tsari
(batu 2.5) yana daidai da ƙimar isowar sabon aiki da aka ninka da cycle time (batu 2.6). Wannan ba ƙa'idar hannu ba ce ko alaƙar da aka lura a wasu bincike ba. Hujja ce da take aiki ga kowane layi tsayayye,
ko da menene layin yake sarrafawa ko yadda yake yanke abin da zai yi aiki a kai na gaba.

Ga babbar tawaga, wannan faɗin shi ne ma'anar. Dokar Little tana ba ka duba hankali da take aiki iri ɗaya ko layin allon kanban ne, dillalin saƙo, ko bututun CI da aka raba. Idan aiki a cikin tsari da aka auna, ƙimar
isowa, da cycle time ɗinka ba su cika lissafin kusan ba, ɗaya daga lambobin uku ba daidai ba ne, yawanci saboda ma'anar abin da ya ƙidaya a matsayin "ana aiki" ko "ya iso" ba ta da daidaito. Ƙungiyoyin babban
kamfani da gwamnati suna gudanar da irin waɗannan layuka da yawa a lokaci guda, tarin masu bita da aka raba, yanayin gwaji da aka raba, hukumomin amincewa da aka raba, kuma dokar Little ita ce kayan aiki
mafi araha da ake da su don kama ma'anar ma'auni mara kyau kafin ta jagoranci shawarar ma'aikata ko tsari mara kyau.

## Muhimman Ƙa'idoji

- **Dokar Little hujja ce, ba ƙa'idar hannu ba.** Aiki a cikin tsari yana daidai da ƙimar isowa da aka ninka da cycle time, ga kowane layi tsayayye, kuma duba ne mai sauri na ko ma'aunan isarwarku suna da
  daidaito a cikin kansu.
- **Amfani ba ya girma da jinkirin jira a layi guda.** Yayin da albarkatu da aka raba suke kusantar cikakken amfani, jinkirin layi yana girma sosai, ba a hankali ba. Albarkatu da yake aiki 95% sau da yawa
  yana jira sau da yawa fiye da wanda yake aiki 80%, ba "ɗan muni" kawai ba.
- **Matsakaicin layi yana ɓoye mafi munin lamarinsa.** Ba da rahoton matsakaicin lokacin jira kawai yana ɓoye doguwar wutsiya mai raɗaɗi kusa da cikar ƙarfi, daidai abin da batu 1.6 yake gargaɗi a kai
  game da amfani da percentile maimakon matsakaici.
- **Yadda aka ayyana layi ana iya yaudararsa kamar kowane ma'auni.** Ko wani abu ya ƙidaya a matsayin "ya iso," "ana aiki," ko "an yi masa hidima" zaɓi ne, kuma ana iya daidaita shi don faranta wa allon bayanai
  ba tare da canza abin da yake faruwa da aikin gaske ba.
- **Bututu yawanci layi ne na layuka.** Bututun isarwa yana ɗaure matakai da yawa tare, kuma matakin mafi jinkiri yana kafa saurin dukan sarkar ko da menene sauri sauran suke aiki.

## Shawarwari

### Yi amfani da dokar Little don duba lambobinka kafin ka amince da su

Ɗauki matsakaicin aiki a cikin tsari da tawagarka ta auna, matsakaicin ƙimar isowar sabbin item a mako, da matsakaicin cycle time ɗinta, ka duba ko aiki a cikin tsari kusan yana daidai da ƙimar isowa
da aka ninka da cycle time. Idan ba haka ba, kada ka ɗauka ka'idar ce ba daidai ba. Nemi ainihin dalili: iyakar mataki da aka ƙidaya ba da daidaito ba, aiki da yake zaune "an toshe" amma har yanzu ana
ƙidaya shi a matsayin a cikin tsari, ko ƙimar isowa da aka auna a tagar daban da cycle time. Wannan duba guda yana kama mummunan na'urorin aunawa fiye da yawancin hanyoyin da tawagogi suke samu.

### Bi amfani kai tsaye ga kowace albarkatu da aka raba mai ƙayyadadden ƙarfi

Gano albarkatu da bututun isarwarka yake rabawa a tsakanin tawagogi da yawa, tarin masu bita, gungun CI, yanayin gwaji, ka auna yadda kowanne yake aiki a matsayin kason ƙarfinsa kafin ka shirya gudanar
da shi kusa da iyakarsa. Ƙungiyar masu bita da aka raba da take aiki kusa da cikakken ƙarfi tana samar da lokutan jiran layin bita da suke girma da sauri nesa fiye da ƙaramin ƙarin buƙatar da ya haifar
da su, daidai tsarin da yake bayan shawarar batu 2.9 na kallon lokaci-zuwa-bita-ta-farko a matsayin alamar farko.

### Raba ƙimar isowa, ƙimar nasara, ƙimar gazawa, da ƙimar tsallakewa

Ka ƙi haɗa duk abin da yake barin layi zuwa lambar "throughput" ko "ƙimar hidima" guda. Bi abubuwa huɗu daban: yadda sauri aiki yake iso, nawa ya ƙare cikin nasara, nawa ya kasa kuma yana buƙatar sake aiki,
da nawa aka yi watsi da shi ko aka jefar a shiru kafin wani ya gama. Bututu da yake kama da sauri domin ƙimar tsallakewarsa ta hau a shiru ba ya isar da ƙari gaske, kuma bin waɗannan ƙimomi huɗu daban kaɗai
zai nuna maka haka.

### Ƙirƙiri bututu masu matakai da yawa a matsayin layi na layuka

Ɗauki bututun isarwa, ko kowane tsari mai matakai da yawa, zagayowar matsala, bututun ɗaukar ma'aikata, a matsayin sarkar layuka maimakon ɗunƙule na "lokaci" ba tare da bambanci ba. Ƙimar isowa ta gaba ɗaya tana
kafuwa ne ta matakin farko, ƙimar kammalawa ta gaba ɗaya ta matakin ƙarshe, kuma jimlar kurakurai da tsallakewa na bututun jimlar ta kowane mataki ce. Wannan tsari yana gaya maka nan take wane mataki ya cancanci jari:
wanda yake da mafi munin haɗin babban amfani da babbar ƙimar gazawa ko tsallakewa, ba wanda ya kasance mafi sauƙin sa wa na'ura ba.

### Kafa iyakokin ma'aikata da WIP da amfani a zuciya, ba throughput kawai ba

Lokacin da kake yanke shawarar masu bita ko na'urorin CI nawa tawaga take buƙata, kada ka auna ƙarfi don ya yi daidai da matsakaicin ƙimar isowa. Layi da yake aiki da 100% amfani a matsakaici yana da lokacin
jira marar iyaka a aikace, domin ainihin isowa ba daidai ba ne, ba santsi ba ne. Shirya wa sarari mai yawa da gangan, ka ɗauki "masu bitarmu kusan koyaushe suna aiki" a matsayin alamar gargaɗi game da lokutan
jira masu zuwa, ba shaidar albarkatu mai inganci ba.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Babu tsarin layi na hukuma, ma'aikata bisa ji | Mai sauri a fara; babu sabon ƙamus ga tawaga | Koyaushe yana raina yadda lokacin jira yake fashewa kusa da cikakken ƙarfi |
| Dokar Little a matsayin duba hankali ga ma'aunan da ake da su | Mai araha, ba ya buƙatar sababbin kayan aiki, yana kama ma'anoni marasa kyau da sauri | Yana duba daidaito ne kawai, ba ya gano dalili da kansa |
| Cikakken kwaikwayon layi (rarraba isowa, sabar da yawa) | Hasashen halin lokacin jira mafi daidai a ƙarƙashin nauyi | Yana buƙatar ƙwarewar ƙididdiga ta gaske da kulawa da yawancin tawagogi ba za su ci gaba da ita ba |
| Bin amfani ga albarkatu da aka raba ba tare da ƙirƙira mai zurfi ba | Mai sauƙi, za a iya aiki a kai, yana kama babban dalilin lokutan jira masu gudu | Ba ya faɗin dalilin da amfani yake girma ko abin da za a yi a kan ainihin dalilin |

Babban saɓani shi ne **tsanani da karɓuwa**. Cikakken kwaikwayon layi yana ba da amsa mafi daidai, amma kusan babu tawagar injiniya da za ta gina ta kuma ta kula da ita, kuma tsarin da ba wanda yake amincewa da shi ko sabunta
shi ya fi rashin tsarin muni. Dokar Little da bin amfani na asali suna rasa wasu daidaito amma ba sa buƙatar ƙwarewar ƙididdiga ta musamman kuma suna shiga kai tsaye cikin ma'aunan da tawaga take tattarawa tuni
don batutuwa 2.4 zuwa 2.6. Ɗauki waɗannan duba masu araha, masu karɓuwa a matsayin asali, ka ajiye cikakken kwaikwayo ga ƙarancin lamarin da albarkatu guda da aka raba, babbar rundunar CI, tarin bita na musamman,
yake da tsada isa don tabbatar da jarin.

## Tambayoyin tattaunawa da tawagarka

1. **Aikinmu a cikin tsari da aka auna, ƙimar isowa, da cycle time suna cika dokar Little gaske, kuma idan ba haka ba, me ya sa?** Wannan shi ne bincike mafi sauri da ake da shi ga ma'anar ma'auni mara kyau. Bi ainihin
   lambobin tare, kuma idan lissafin bai riƙe kusan ba, bi saɓanin zuwa takamaiman rashin daidaiton ma'ana maimakon watsar da dubar.

2. **Waɗanne albarkatu da aka raba a bututun isarwarmu suke aiki kusa da cikakken amfani, kuma mun san lambar amfaninsu gaske?** Yawancin tawagogi za su iya faɗin albarkatu da "koyaushe yana jin cikawa" amma ba su taɓa auna
   amfaninsa kai tsaye ba. Gano albarkatu biyu ko uku da suka fi ƙuntatawa da aka raba ka sami lamba ta gaske ga kowanne.

3. **Muna haɗa nasara, gazawa, da tsallakewa zuwa lambar throughput guda, kuma me za mu gani idan muka raba su?** Ƙidayar "item da aka kammala" guda tana iya hawa ko da inganci yana faɗuwa ko ana yin watsi da aiki a shiru.
   Sake ƙididdige throughput na lokacin kwanan nan a matsayin lambobi uku daban ka tattauna abin da rabon yake bayyanawa da lambar da aka haɗa ta ɓoye.

4. **A ina a bututunmu ƙulli na gaske yake, matakin mafi jinkiri da yake kafa saurin duk abin da yake bayansa?** Tawagogi sau da yawa suna saka jari wajen sauri da matakin da ya fi sauƙin ingantawa maimakon wanda yake ƙuntata
   jimlar throughput gaske. Gano matakin da yake da mafi munin haɗin babban amfani da babbar ƙimar gazawa ko tsallakewa.

5. **Idan muka ƙara ƙarfi ga albarkatunmu mafi ƙuntatawa da aka raba, lokacin jira zai inganta gaske, ko buƙata za ta faɗaɗa kawai ta cika shi?** Wannan tambaya tana raba ƙarancin ƙarfi na gaske daga matsalar buƙata, kuma
   amsar tana canza ko gyaran da ya dace shi ne ƙarin ma'aikata, iyakar WIP, ko sauya yadda ake fifita aiki kafin ya shiga layin.

6. **Mun taɓa sake ayyana abin da ya ƙidaya a matsayin "ana aiki" ko "ya iso" ta hanyar da ta faranta wa allon bayanai ba tare da canza abin da ya faru da aikin gaske ba?** Wannan ya cancanci tambaya da gaskiya kuma
   takamaimai, da ainihin misalai daga shekarar da ta gabata, maimakon ɗaukarsa a matsayin damuwa ta hasashe.

## Mahangar Ɓangarori

**Sabon kamfani.** Da injiniyoyi kaɗan, yawancin layuka gajeru ne isa har nazarin layi na hukuma ya wuce kima. Al'ada mai amfani ƙarama ce: lura lokacin da mutum guda, sau da yawa babban injiniya, ya zama albarkatu
da aka raba a zahiri da kowane abu yake jira, ka ɗauki wannan a matsayin matsalar amfani da ta cancanci suna ko da ba tare da tsarin hukuma a bayanta ba.

**Ƙaramar sana'a.** Tawagar ƙaramar sana'a da wuya tana buƙatar wani abu mafi ƙwarewa fiye da bin amfani a kan albarkatu ɗaya ko biyu da aka raba gaske, sau da yawa mai bita guda ko bututun tura aiki guda, da lura da
wurin da "yawanci yana samuwa" yake zama a shiru "yawanci ƙulli ne." Maƙunsar lissafi ta isa; ba a buƙatar kayan aiki na musamman a wannan sikelin.

**Babban kamfani.** Albarkatu da aka raba suna ninkawa da sauri a sikelin babban kamfani: tawagar dandali ta tsakiya, hukumar bitar tsaro da aka raba, rundunar CI da aka raba da take yi wa gomman tawagogin samfuri hidima.
Waɗannan daidai ne albarkatun da bin amfani yake cancanta a kansu, domin albarkatu guda da aka raba da ya cika nauyi zai iya lalata lokacin isarwa a shiru ga kowace tawaga da take dogara da shi, kuma babu ma'aunan
tawaga ɗaya da za su bayyana dalilin da yake zaune a wajen bututunta.

**Gwamnati.** Shirye-shiryen isarwa na hukumomi da masu kaya da yawa sau da yawa suna bi da aiki ta hukumomin amincewa da aka raba, hanyoyin ba da shaidar tsaro da aka raba, da yanayin gwaji da aka raba da babu
tawaga guda da take sarrafawa ko za ta iya sake girmansu ita kaɗai. Nazarin layi na waɗannan ƙofofi da aka raba, ƙimar isowa, ƙarfi, amfani, sau da yawa shi ne mafi bayyananniyar hujja da ake da ita ga shari'ar kasuwanci
ta ƙara ƙarfi ko canza yadda ake tara aiki kafin ya kai ƙofar.

## Misalai

**Babban kamfani.** Tawagar dandalin cikin gida ta mai ba da kayayyakin more rayuwa na girgije ta lura cewa lead time ga canje-canje (batu 2.10) ya hau a hankali a kowace tawagar samfuri da take dogara da rundunar CI
da aka raba, ko da babu tawaga ɗaya da ta canza yadda take aiki. Nazarin amfani ya gano rundunar tana aiki sama da 90% a lokutan aiki na tsakiya, nesa da wurin da ka'idar layi take hasashen lokacin jira yana girma
sosai maimakon a hankali. Tawagar dandalin ta ƙara ƙarfin CI ta kuma gabatar da manufar jadawalin rabo mai adalci don babu fashewar aikin tawaga guda da za ta mamaye layin. Matsakaicin lokacin jiran CI ya faɗi
da fiye da rabi cikin wata guda, shaidar cewa ƙullin ya kasance layi da aka raba, wanda ba a gani, duk lokacin.

**Gwamnati.** Tawagar sabis na dijital ta hukumar izini ta ƙasa ta bi sarrafa aikace-aikace a matsayin lambar throughput guda "shari'o'i da aka rufe a mako" tsawon shekaru biyu, kuma lambar ta yi kama da tsayayye.
Nazari mai zurfi, raba wannan lamba zuwa shari'o'i da aka amince, da aka ƙi, da masu nema suka yi watsi da su bayan dogon jinkiri, ya gano ƙimar watsi ta kusan ninka sau uku a wannan lokaci guda yayin da amincewa suka
tsaya. Dokar Little, da aka yi amfani da ita ga layin ma'aikatan shari'a, ta nuna aiki a cikin tsari ya girma nesa da abin da matsakaicin lokacin sarrafawar da tawagar ta faɗa ya nuna, ma'ana shari'o'i suna taruwa
a shiru a matsayin da ba a ƙidaya a matsayin "jira." Hukumar ta sake tsara ma'anonin bin shari'arta don ƙidaya kowace shari'a a buɗe da gaskiya kuma ta ƙara ƙarfin ma'aikatan shari'a da aka auna don kiyaye amfani
ƙasa da 85%, wanda yanzu ake bi a matsayin maƙasudin aiki na dindindin tare da lambar throughput.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar amfani da nazarin layi na asali ita ce yana mayar da "bututun yana jin jinkiri" zuwa shawara takamaimai, mai karewa, ƙara sarari ga wannan albarkatu da aka raba, raba wannan ma'auni da aka haɗa zuwa ainihin sassansa,
maimakon matsin "yi aiki da sauri" maras tabbas da yake rasa ainihin dalili. Misalin mai ba da kayayyakin more rayuwa na girgije na sama, rage lokacin jira da rabi daga gyaran ƙarfi da jadawali maimakon wani canji ga halin
tawagogi ɗaiɗai, shi ne tsarin da wannan nazari yake samarwa a dogaro: gyaran kusan koyaushe ya fi araha fiye da neman kowace tawaga da take ƙasa ta yi sauri a kewayen ƙulli da ba za su iya gani ba.

Cikakken farashin ɗauka ƙanƙanta ne gaske. Dokar Little da bin amfani ba sa buƙatar sababbin kayan aiki fiye da abin da batutuwa 2.4 zuwa 2.6 suka riga suka nemi ka tattara: ƙimar isowa, aiki a cikin tsari, da cycle time.
Jarin mafi yawa ladabin nazari ne, kwatanta lambobin da juna da bitar amfani a kan albarkatu da aka raba lokaci-lokaci kafin su zama koma bayan lead-time na gaba da ba a bayyana ba na ƙungiyar.

## Mummunan Halaye da Tarkuna

- **Auna ƙarfin albarkatu da aka raba don ya yi daidai da matsakaicin ƙimar isowarsa:** yana tabbatar da babban amfani da lokutan jira masu gudu a duk lokacin da buƙata ta zama ba daidai ba ko da na ɗan lokaci.
- **Ba da rahoton matsakaicin lokacin jira kawai, ba percentile ba:** yana ɓoye doguwar wutsiya da take da muhimmanci ga mutanen da suke jira a cikinta.
- **Haɗa nasara, gazawa, da tsallakewa zuwa lambar throughput guda:** hanyar yaudarar da take tsakiyar wannan batu. Tawaga a ƙarƙashin matsin lamba za ta iya sa throughput ya yi kama da lafiya ta barin ƙimar
  tsallakewa ta hau a shiru, tikiti da aka watsar, buƙatu da aka jefar a shiru, aiki da ba a taɓa ƙidaya shi a matsayin gazawa ba. Shingen kariya shi ne bin ƙimar isowa, nasara, gazawa, da tsallakewa a matsayin
  lambobi huɗu daban, a bayyane, ladabi iri ɗaya da batu 1.2 yake nema ga kowane ma'auni a littafin nan, don ƙimar tsallakewa mai hauhawa ta kasa ɓoyewa a bayan jadawalin throughput mai tsayayye.
- **Ɗaukar "mutanenmu koyaushe suna aiki" a matsayin yabo:** alama ce ta babban amfani, babban dalilin lokutan jira masu tsawo, marasa tabbas.
- **Sake ayyana "ana aiki" don rage aiki a cikin tsari a shiru:** yana matsar da aiki zuwa yanayin da ba a ƙidaya, "an toshe," "an dakatar," ba tare da canza tsawon lokacin da yake ɗauka don gamawa ba, kuma yana karya
  duba dokar Little da da ya kama shi.
- **Ɗauka cewa tsarin layi ba ya buƙatar kulawa da zarar an gina shi:** tsarin isowa da ƙarfi suna canzawa kullum, kuma tsohon tsari yana samar da hasashe mara kyau da ƙarfin gwiwa.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba a auna wani layi a fili; ana tattaunawa lokacin jira a labari a matsayin "abubuwa suna jin jinkiri."
- **Mataki na 2, Haɓakawa:** Ana bin ƙimar isowa, aiki a cikin tsari, da cycle time ga aƙalla bututu guda, amma ba a taɓa duba su a kan dokar Little ko a kan amfani na albarkatu da aka raba ba.
- **Mataki na 3, Daidaitawa:** Dokar Little duba daidaito ne na yau da kullum a duk bututun isarwa, kuma ana bin amfani a fili ga manyan albarkatu da aka raba.
- **Mataki na 4, Gudanarwa:** Ana bin ƙimar nasara, gazawa, da tsallakewa daban ga kowane layi mai muhimmanci, kuma shawarwarin ƙarfi suna amfani da maƙasudan amfani, ba matsakaicin buƙata kawai ba.
- **Mataki na 5, Tsarawa:** Ƙungiyar tana ƙirƙirar manyan bututunta a matsayin layi na layuka, tana gano ainihin ƙullalai ta hanyar tsari, kuma za ta iya nuna takamaiman sauye-sauyen ƙarfi ko tsari da aka yi
  saboda nazarin layi, da ingantawar lokacin jira da aka auna don nunawa.

## Ra'ayoyin tattaunawa

1. Zaɓi ɗaya daga bututun isarwarmu ka duba ko lambobinsa suna cika dokar Little yau.
2. Faɗi albarkatu guda da aka raba a ƙungiyarmu da yawancin mutane za su yarda cewa "koyaushe yana aiki," ka nemo ainihin lambar amfaninsa.
3. Yaya jadawalin throughput ɗinmu zai kasance idan muka raba shi zuwa ƙimar nasara, gazawa, da tsallakewa na rubu'in da ya gabata?
4. Idan dole mu ƙara ƙarfi ga albarkatu ɗaya da aka raba a wannan shekara, wanne, kuma wace shaida za ta tabbatar da shi?

## Muhimman Abubuwan Koyo

- **Dokar Little**, aiki a cikin tsari yana daidai da ƙimar isowa da aka ninka da cycle time, hujja ce, ba ƙa'idar hannu ba, kuma ita ce duba mafi araha da ake da ita na ko ma'aunan isarwarku suna da daidaito a cikin kansu.
- **Lokacin jira yana girma sosai, ba a hankali ba, yayin da amfani yake kusantar cikakken ƙarfi.** Ɗauki "koyaushe yana aiki" a matsayin alamar gargaɗi, ba yabo ba.
- Bi **ƙimar isowa, nasara, gazawa, da tsallakewa** daban; haɗa su zuwa lambar throughput guda shi ne hanyar yaudarar wannan batu ta tsakiya.
- Ƙirƙiri bututu mai matakai da yawa a matsayin **layi na layuka**, ka saka jari a matakin da yake da mafi munin haɗin babban amfani da babbar ƙimar gazawa ko tsallakewa, ba matakin da ya fi sauƙin ingantawa ba.
- Fifita duba masu araha, masu karɓuwa, **dokar Little da bin amfani**, a kan cikakken kwaikwayon layi da 'yan tawagogi za su ci gaba da shi.

## Majiyoyi da Ƙarin Karatu

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
