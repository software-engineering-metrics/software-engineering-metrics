# 6.2 Ma'aunan matsala: ganowa, amsawa, da murmurewa

## Bayani da Dalili

Wannan batu yana auna abin da yake faruwa lokacin da kasafin kuskure na batu 6.1 ya kashe ta ainihin gazawa: **matsala (incident)**, lamari da ba a shirya ba da yake lalata ko katse hidima. Ma'auni huɗu suna samar da daidaitaccen ƙamus don auna yadda ƙungiya take magance wannan: **matsakaicin lokacin ganowa (mean time to detect, MTTD)**, tsawon lokacin kafin ƙungiya ta lura da cewa wani abu ba daidai ba ne; **matsakaicin lokacin amincewa (mean time to acknowledge, MTTA)**,
tsawon lokacin kafin wani ya ɗauki alhakin amsawa; **matsakaicin lokacin warwarewa** ko **murmurewa (MTTR)**, tsawon lokacin da za a dawo da hidima, ra'ayi iri ɗaya da batu 2.10 ya rufe musamman ga gazawar da tura aiki ya haddasa, yanzu an taƙaita shi ga kowace matsala ba tare da la'akari da dalili ba; da **mitar matsala (incident frequency)**, kawai sau nawa matsaloli suke faruwa kwata-kwata.

Babban damuwar wannan batu, mai maimaita yadda batu 2.10 ya yi maganar ƙimar gazawar canji, ita ce waɗannan lambobi suna da aminci ne kawai gwargwadon al'adar ƙungiya game da ba da rahoto da rarraba matsaloli da gaskiya. Tawaga da take jin tsoron zargi saboda matsala tana da kowane ƙarfafawa na ba da rahoto ƙasa, jinkirta amincewa don guje wa "kasancewa a kan agogo," ko rarraba muhimmin lamari a matsayin ƙarami don kare ma'aunanta.
Ayyukan **[bitar matsala marasa zargi (blameless postmortem)](https://en.wikipedia.org/wiki/Just_culture)**, da ƙungiyoyi irin Etsy suka fara kuma aka tsara a rubutun SRE na Google, suna wanzuwa musamman don kawar da wannan ƙarfafawa, kuma wannan batu yana ɗaukar su a matsayin sharaɗin da ake buƙata kafin bayanan matsala masu aminci, ba kyakkyawar al'ada ta zaɓi da aka ɗora a kan ma'aunan ba.

Ga manyan tawagogi, ma'aunan matsala suna bayyana ko ƙarfin ganowa da amsawa na ƙungiya, kayan aikin rollback na batu 2.10 a cikin sauran jari, yana aiki gaske a ƙarƙashin yanayi na gaske, daban-daban, ba kawai takamaiman yanayin gazawar tura aiki da wannan batu ya rufe ba. Ƙungiyoyin babban kamfani da gwamnati da suke gudanar da muhimman kayayyakin more rayuwa suna dogara da waɗannan ma'auni a cikin gida, don tuƙa ainihin ingantawar ayyuka, kuma a waje, don nuna wa abokan ciniki, masu sa ido, ko jama'a cewa ana magance matsaloli da ƙwarewa kuma suna inganta a tsawon lokaci.

## Muhimman Ƙa'idoji

- **Al'adar rashin zargi sharaɗi ce don amintattun bayanan matsala**, ba ƙari na zaɓi ba; tsoron zargi yana lalata ba da rahoto, saurin amincewa, da rarraba tsanani gaba ɗaya.
- **Ganowa, amincewa, da warwarewa matakai ne daban masu gyare-gyare daban.** Jimlar lokacin murmurewa da yake a hankali na iya ɓoye matsaloli daban nesa dangane da wane mataki ne yake a hankali gaske.
- **Mitar matsala da MTTR siginar biyu ne da aka haɗa**, kamar ƙimar gazawar canji da lokacin murmurewa na DORA (batu 2.10): babu ɗayansu shi kaɗai da yake faɗin cikakken labari.
- **Rarraba tsanani yana buƙatar tsanani iri ɗaya da rarraba lahani da suka tsere** (batu 5.1): ma'auni masu daidaito, da aka rubuta, ba hukunci na ad hoc ba.
- **Ƙimar bitar matsala tana cikin koyon tsari, ba a samar da lamba ba.** Ma'aunin sakamako ne na gefe na kyakkyawan aiki, ba manufarsa ba.

## Shawarwari

### Raba lokacin amsa matsala zuwa matakansa daban

Auna ka ba da rahoton lokacin ganowa (daga ainihin farkon gazawar zuwa lokacin da wani ya lura), lokacin amincewa (daga sanarwa zuwa lokacin da wani ya ɗauki alhakin), da lokacin warwarewa (daga ɗaukar alhaki zuwa ainihin murmurewa) daban, maimakon jimla guda, ta haɗe kawai. Kowane mataki yana nuna gyara daban: ganowa a hankali yana nuna gibin sa ido da faɗakarwa, amincewa a hankali yana nuna matsalar tsarin aikin kira ko ɗaga matsala, kuma warwarewa a hankali yana nuna gibin kayan aiki, runbook, ko ikon bincike (batu 2.10 yana rufe wannan musamman ga gazawar da tura aiki ya haddasa).

### Gina ka kare tsarin bitar matsala mara zargi na gaske

**Bitar matsala marar zargi** tana bincika abin da ya faru da dalilin da tsarin ya ba da damar faruwarsa, tana guje wa danganta laifi ga mutum ɗaya a fili saboda kuskuren da kowane mutum mai hankali a yanayi iri ɗaya, da bayanai iri ɗaya, zai iya yi. Kare wannan ladabi sosai: shugabanni suna nuna martani marasa hukunci ga matsaloli, manufa a rubuce a fili, da al'adar tambaya "me a tsarinmu ya ba da damar wannan" maimakon "wa ya yi wannan"
duk jari ne da ake buƙata, masu ci gaba, ba sanarwar manufa ta lokaci ɗaya ba.

### Rarraba tsanani da ma'auni masu daidaito, da aka rubuta, da aka duba

Yi amfani da ladabi iri ɗaya da batu 5.1 yake ba da shawara ga lahani da suka tsere wajen rarraba tsananin matsala: ma'aunin da aka kafa, da aka rubuta bisa ainihin tasirin abokin ciniki ko kasuwanci, ana amfani da shi da daidaito a tawagogi, ana duba shi lokaci-lokaci don karkata. Rarrabawa marar daidaito, wasu tawagogi masu karimci, wasu masu tsanani, yana sa bayanan matsala na duk ƙungiya su zama marasa aminci don kwatantawa kamar yadda bayanan lahani da aka rarraba ba daidai ba za su kasance.

### Bi mitar matsala da MTTR tare, ba daban ba

MTTR da yake ingantawa tare da mitar matsala da take hauhawa na iya nuna tawaga da take samun ƙwarewa wajen kashe gobara yayin da ainihin dogaron tsarin yake taɓarɓarewa; mitar matsala da take faɗuwa tare da MTTR da yake taɓarɓarewa na iya nuna gazawa masu ƙarancin faruwa amma masu tsanani, masu wuyar ganowa suna maye gurbin ƙananan masu yawa. Bita duka biyun tare, daidai da ladabin haɗa sauri-da-kwanciyar hankali daga ma'aunan DORA na Sashe na 2, don samun cikakken hoto na gaskiya.

### Fitar da bin diddigin abubuwan aiki na tsari daga bitar matsala, ba ma'auni kaɗai ba

Ainihin ƙimar tsarin bitar matsala tana cikin takamaiman abubuwan aiki na tsari da yake samarwa: faɗakarwar da aka rasa an ƙara ta, runbook an inganta shi, wurin gazawa guda an cire shi. Bi waɗannan abubuwan aiki har zuwa kammalawa da ladabi iri ɗaya da jerin bashin fasaha na batu 4.5, domin bitar matsala da take samar da fahimta amma ba ta bin diddigi tana ɓata koyon ƙungiya da tsarin yake nufin kamawa.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Ma'aunin lokacin amsa matsala guda, haɗe | Mai sauƙin ba da rahoto | Yana ɓoye wane takamaiman mataki, ganowa, amincewa, warwarewa, ne matsalar gaske |
| Ma'aunan matsala da aka raba zuwa matakai | Na bincike, yana nuna kai tsaye ga gyaran da ya dace | Yana buƙatar kayan aiki mafi kyau na kowane sauyin mataki |
| Bitar matsala mai son zargi | Yana jin kamar alhaki, yana gamsar da sha'awar ba da laifi | Yana lalata gaskiyar ba da rahoto na gaba kuma da wuya yana gyara ainihin dalilin tsari |
| Ayyukan bitar matsala marasa zargi | Yana samar da bayanai na gaskiya da gyare-gyaren tsari na gaske | Yana buƙatar jarin al'ada mai ci gaba da ladabin shugabanci don kiyaye shi |

Babban saɓani shi ne **jan hankalin alhakin mutum ɗaya da buƙatar ba da rahoto na gaskiya a zahiri**. Zargin mutum bayan matsala na iya jin gamsarwa kuma ya yi kama da shugabanci mai yanke hukunci, amma yana lalata bayanan kowace matsala ta gaba a kowane lokaci, domin mutane suna ba da rahoto ƙasa, suna jinkirta amincewa, ko suna rarraba tsanani ba daidai ba da zarar sun ji tsoron sakamako na kansu. Warware saɓanin don goyon bayan ayyukan rashin zargi da gangan kuma akai-akai, ana fahimtar cewa ainihin alhaki yana zuwa daga gyara tsarin da ya ba da damar gazawa, ba daga hukunta mutumin da ya zama a wurin lokacin da ya faru ba.

## Tambayoyin tattaunawa da tawagarka

1. **Muna raba lokacin amsa matsala zuwa matakan ganowa, amincewa, da warwarewa, ko lamba guda ta haɗe kawai muke bi?** Idan lamba ta haɗe kawai ake da ita, zaɓi muhimmiyar matsala ta kwanan nan ka yi ƙoƙarin sake gina rabon matakai a baya don ganin abin da zai bayyana.

2. **Tawagarmu za ta yarda da gaske cewa tsarin bitar matsalarmu ba shi da zargi, ko tsoron sakamako har yanzu yana tsara yadda ake ba da rahoto da tattauna matsaloli?** Tambayi wannan kai tsaye da gaskiya; manufa ta rashin zargi da aka faɗa amma ba a rayuwa da ita ba ta samar da amintattun bayanai.

3. **Tawagogi biyu daban za su rarraba tsananin matsala iri ɗaya haka?** Zaɓi matsala ta ainihi, maras tabbas ta baya ka sa wakilai daga tawagogi daban su rarraba ta da kansu, sa'an nan ka kwatanta sakamakon.

4. **Muna bita mitar matsala da MTTR tare, ko ɗayan yana samun ƙarin kulawa fiye da ɗayan?** Duba ainihin ayyukan ba da rahotonku da bitarku don wannan haɗin, kuna maimaita ladabi iri ɗaya da batu 2.10 yake ba da shawara ga ma'aunan kwanciyar hankali na DORA.

5. **Kashi nawa na abubuwan aiki na bitar matsalarmu daga watanni shida da suka gabata ne aka kammala gaske?** Idan ba ku bin wannan a halin yanzu, wannan gibi ya cancanci a ambace shi; tsarin bitar matsala mai ƙarancin kammala abubuwan aiki yana samar da fahimta ba tare da bin diddigi ba.

6. **Tsoron zargi ya taɓa sa wani ya jinkirta ba da rahoto ko amincewa da matsala?** Wannan tambaya ce mara daɗi amma mai muhimmanci; amsa ta gaskiya "e, kuma ga abin da ya faru" ta fi daraja nesa ga lafiyar tsarin matsalarku fiye da "a'a" ta reflex.

## Mahangar Ɓangarori

**Sabon kamfani.** Amsa matsala sau da yawa ba bisa ƙa'ida ba ne saboda larura da ƙaramar tawaga, kuma raba matakai na hukuma na iya zama ba lallai ba ne da farko. Al'adar da ta cancanci ɗauka da wuri ita ce ƙa'idodin tattaunawa marasa zargi tun daga matsala ta farko, domin al'adun da aka kafa da wuri sun fi sauƙin ɗorewa fiye da gyara da zarar tsarin da ke da son zargi ya kafu.

**Ƙaramar sana'a.** Rajistar matsala mai sauƙi, ta raba, ko da ba bisa ƙa'ida ba, da rarraba tsanani na asali da taƙaitaccen bitar mara zargi ga duk wani abu mai muhimmanci, yana kama yawancin ƙimar wannan batu ba tare da buƙatar kayan aiki masu ƙwarewa ko dandalin sarrafa matsala da aka keɓe ba.

**Babban kamfani.** Rarraba tsanani mai daidaito da ainihin al'adar rashin zargi mai ɗorewa duka sun fi wuyar kiyayewa a sikeli, kuma duka suna da muhimmanci don amintattun bayanan matsala masu kwatantuwa a gomman tawagogi. Saka jari a ma'aunan rarrabawa da aka rubuta, dubawa lokaci-lokaci, da shugabanni suna nuna martani marasa zargi sosai, domin karkatar al'ada zuwa zargi yakan shigo a hankali ba tare da matsin lamba mai ci gaba, na gangan ba.

**Gwamnati.** Matsaloli da suke shafar hidimomin jama'a ko muhimman kayayyakin more rayuwa sau da yawa suna fuskantar bincike na waje, hankalin kafafen yaɗa labarai, ko bincike na hukuma, wanda yake haifar da matsin lamba mai ƙarfi zuwa neman zargi da zai iya lalata ayyukan rashin zargi na cikin gida kai tsaye idan ba a sarrafa shi sosai ba. Kula da ladabin rashin zargi na cikin gida mai bayyanannen manufa don koyon tsari na gaske, daban da kowane tsarin alhaki na waje da zai iya biyo bayan muhimmiyar matsala, ka sanar da wannan bambanci a fili ga ma'aikata.

## Misalai

**Babban kamfani.** Al'adar injiniya ta kamfanin biyan kuɗi ta ɗauki matsaloli, tsawon shekaru, ba bisa ƙa'ida ba a matsayin wani abu da za a rage amincewa da shi da sauri don guje wa kama da mai alhaki, wanda ya haifar da mummunan lokutan ganowa da amincewa akai-akai da shugabanni suka danganta da farko ga rashin isassun kayan aikin sa ido. Sauyin al'ada zuwa bitar matsala mara zargi na gaske, har da shugabanni suna yabo a fili, musamman, amincewa da matsala mai sauri, mai gaskiya maimakon yabon warwarewa mai sauri kawai, ya samar da ingantawa mai aunuwa a duka lokacin ganowa da na amincewa cikin rubu'i biyu,
yana bayyana cewa ainihin cikas ya kasance na al'ada, tsoron zargi, ba na fasaha ba, rashin isassun kayan aiki, kamar yadda aka zata da farko.

**Gwamnati.** Cibiyar ayyukan hukumar sufuri ta jama'a ta tarihi ta rarraba kusan kowace katsewar hidima a matsayin "ƙarami" a rajistar matsalolinta na cikin gida, tsarin da sabon daraktan aminci ya gano yana da shakku saboda koke-koken ma'aikatan fage na ba bisa ƙa'ida ba game da mummunan matsaloli masu maimaituwa. Bincike ya bayyana cewa rarrabawar "ƙarami" ta kauce wa tsarin ba da rahoto na hukuma mai nauyi da ake buƙata don tsananin da ya fi girma, yana haifar da ƙarfafawa ba da gangan ba na rarraba ƙasa. Hukumar ta sauƙaƙa buƙatunta na ba da rahoto na hukuma ga duk tsanani kuma ta kare ma'aikata a fili daga zargi don ba da rahoton tsanani da gaskiya,
kuma bayanan matsala na gaba sun nuna ƙimar da ta fi daidai, kuma mafi girma sosai, ta katsewa masu muhimmanci gaske, a ƙarshe suna ba shugabanni hoto na gaskiya don fifita jarin kayayyakin more rayuwa a kansa.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar ma'aunan matsala marasa zargi, da aka rarraba da kyau, da aka raba zuwa matakai ita ce bayanai na gaskiya da suke tuƙa ingantawar tsari gaske, maimakon hoto mai ta'aziyya amma na ƙarya da ba da rahoto ƙasa ko rarrabawa ba daidai ba da tsoro ke tuƙawa suke samarwa. Misalin kamfanin biyan kuɗi na sama yana nuna wannan a zahiri: gyaran al'ada, ba jarin kayayyakin aiki ba, ya warware abin da shugabanni suka yi ganewar kuskure a matsayin matsalar ganowa ta fasaha.

Cikakken farashin mallaka galibi jarin al'ada da tsari ne: ci gaba da jajircewar shugabanci ga ayyukan rashin zargi, ma'aunan rarraba tsanani da aka rubuta, aka duba, da ladabin bin abubuwan aiki na bitar matsala har zuwa kammalawa. Wannan jari yana kashe ƙasa da madadin, shirin ma'aunan matsala da yake samar da bayanai marasa daidai da tabbaci domin tsoro ya lalata kowane shigarwa a ciki.

## Mummunan Halaye da Tarkuna

- **Bitar matsala mai son zargi:** yana lalata gaskiyar ba da rahoto, saurin amincewa, da rarraba tsanani ga kowace matsala ta gaba.
- **Bin lambar lokacin amsa ta haɗe kawai:** yana ɓoye wane takamaiman mataki, ganowa, amincewa, warwarewa, ne ainihin matsalar.
- **Rarraba tsanani marar daidaito tsakanin tawagogi:** yana sa bayanan matsala na duk ƙungiya su zama marasa aminci don kwatantawa.
- **Bita mitar matsala da MTTR daban:** yana rasa cikakken hoton gaskiya da siginar da aka haɗa take bayarwa.
- **Tsarin bitar matsala da yake samar da fahimta amma babu abubuwan aiki da aka kammala:** yana ɓata koyon ƙungiya da tsarin yake nufin kamawa.
- **Manufar rashin zargi da aka faɗa amma shugabanni ba sa rayuwa da ita:** yana samar da lalata bayanai iri ɗaya na tsoro kamar al'adar zargi a fili.

## Matakan Balaga

- **Mataki na 1, Farawa:** Amsa matsala ba bisa ƙa'ida ba ce, ba da rahoto ba shi da daidaito, kuma al'adar da take da son zargi tana hana ba da rahoto na gaskiya sosai.
- **Mataki na 2, Haɓakawa:** Wani bin matsala yana wanzuwa, amma rarraba tsanani ba shi da daidaito kuma ayyukan rashin zargi an faɗa amma ba a rayuwa da su da daidaito ba.
- **Mataki na 3, Daidaitawa:** Ana bin ma'aunan matsala da aka raba zuwa matakai, tare da rarraba tsanani mai daidaito, da aka rubuta a duk ƙungiya, tare da ayyukan bitar matsala marasa zargi na gaske.
- **Mataki na 4, Gudanarwa:** Ana bita mitar matsala da MTTR tare, ana bin abubuwan aiki na bitar matsala har zuwa kammalawa, kuma ana duba rarrabawa lokaci-lokaci don daidaito.
- **Mataki na 5, Tsarawa:** Ƙungiyar tana da tarihin da aka nuna, mai ɗorewa na ayyukan rashin zargi da suke samar da bayanai na gaskiya da gyare-gyaren tsari na gaske, kuma ma'aunan matsala suna sanar da shawarwarin jarin dogaro kai tsaye kuma da aminci.

## Ra'ayoyin tattaunawa

1. Tsarin bitar matsalarmu zai tsira daga gwaji na gaskiya na ko yana da rashin zargi gaske?
2. Mene ne rabon matakai, ganowa, amincewa, warwarewa, na matsalarmu mafi jinkiri ta kwanan nan?
3. Tawagogi biyu za su rarraba tsananin muhimmiyar matsalarmu ta ƙarshe iri ɗaya?
4. Kashi nawa na abubuwan aiki na bitar matsalarmu na kwanan nan aka kammala gaske?
5. Tsoron zargi ya taɓa tsara yadda aka ba da rahoto ko aka tattauna matsala a tawagarmu?

## Muhimman Abubuwan Koyo

- **Al'adar bitar matsala marar zargi sharaɗi ce** don amintattun bayanan matsala; tsoron zargi yana lalata ba da rahoto, saurin amincewa, da rarrabawa gaba ɗaya.
- Raba lokacin amsa zuwa matakan **ganowa, amincewa, da warwarewa**, kowanne yana nuna gyara daban.
- Rarraba tsanani da **ma'auni masu daidaito, da aka rubuta, da aka duba**, kamar ladabin lahani da suka tsere na batu 5.1.
- Bita **mitar matsala da MTTR tare**, ba daban ba, ladabin haɗawa iri ɗaya da ma'aunan kwanciyar hankali na DORA.
- Bi **abubuwan aiki na bitar matsala har zuwa kammalawa**; ma'aunin sakamako ne na gefe na kyakkyawan aiki, ba manufarsa ba.

## Majiyoyi da Ƙarin Karatu

- *Site Reliability Engineering: How Google Runs Production Systems*, na Betsy Beyer, Chris Jones, Jennifer Petoff, da Niall Richard Murphy, masu gyara (ayyukan bitar matsala marasa zargi da ma'aunan matsala).
- *The Site Reliability Workbook*, na Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, da Stephen Thorne, masu gyara (jagora mai amfani kan amsa matsala da bitar matsala).
- *The Field Guide to Understanding Human Error*, na Sidney Dekker (hujjar tushe don binciken gazawa na tsari, mara zargi).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): bayyanar farko, mai tasiri ta ayyukan rashin zargi a ayyukan software.
