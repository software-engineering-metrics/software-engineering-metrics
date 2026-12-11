# 4.1 Ma'aunan sarƙaƙiyar lamba

## Bayani da Dalili

**[Sarƙaƙiyar cyclomatic](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, da Thomas J. McCabe ya gabatar a 1976, tana ƙidaya adadin hanyoyin da suka zaman kansu ta hanyar gudanar da lamba: kowane `if`, madauki, da reshe yana ƙara ƙidaya. Har yanzu ita ce ma'aunin sarƙaƙiyar lamba da aka fi amfani da shi bayan kusan shekaru hamsin, tare da danginta kamar cognitive complexity
(wadda take ba da nauyi fiye da ƙidayar layi ta asali ta McCabe ga gudanarwa mai gida-gida, mai wuyar bi) da zurfin gida-gida. Waɗannan ma'aunai suna raba fahimta ta gaske, da aka tabbatar: lamba da take da ƙarin hanyoyi masu zaman kansu ta cikinta tana da wuyar gwadawa sosai, mai wuyar fahimta, kuma, a shekaru da dama na bincike na gwaji, ta fi yiwuwar ƙunsar lahani a bayyane.

Wannan batu yana ɗaukar wannan fahimta da girmamawa ta gaske yayin da yake ɗaukar iyakokinta da muhimmanci daidai. Ma'aunan sarƙaƙiya suna auna wata takamaiman kadara ta lamba, kuma lamba na iya zama mai sauƙi a kowane ma'aunin sarƙaƙiya yayin da take da ƙirar da ba ta da kyau, sunaye marasa kyau, ko rashin haɗin kai a ra'ayi
ta hanyoyin da babu algorithm na ƙidayar rassa da zai iya ganowa. Akasin haka, wasu matsaloli masu wuyar gaske waɗanda ba za a iya rage su ba suna buƙatar lamba mai sarƙaƙiya don a warware su daidai, kuma tawagar da aka matsa wa lamba don rage makin sarƙaƙiya za ta iya samar da lamba da take samun maki mai kyau yayin da ta fi wuyar fahimta gaske,
tana yaɗa sarƙaƙiyar da ba za a iya kaucewa ba a ƙarin fayiloli da matakan kaikaice maimakon rage ta.

Ga manyan tawagogi, ma'aunan sarƙaƙiya suna cancantar wurinsu a matsayin kayan rarrabewa (triage): hanya ta nemo, daga cikin dubban fayiloli, ƙaramin rukuni da ya fi yiwuwar ya ba da lada ga kallo na kusa, ba a matsayin hukunci shi kaɗai game da ingancin lamba ba. Ƙungiyoyin babban kamfani da gwamnati da suke kula da lambar da ta yi girma fiye da yadda wani mutum zai iya karanta ta gaba ɗaya
suna dogara da wannan aikin rarrabewa don jagorantar ƙarancin ƙoƙarin sake tsarawa da bita zuwa inda zai yi alheri mafi yawa.

## Muhimman Ƙa'idoji

- **Ma'aunan sarƙaƙiya suna hasashen wahalar gwaji da lahani; ba sa auna inganci kai tsaye.** Ɗauke su a matsayin shigarwa guda, ba hukunci ba.
- **Makin sarƙaƙiya yana fallasa ga yaudara ta ɓoyewa, ba sauƙaƙawa ta gaske kawai ba.** Raba sarƙaƙiya a ƙarin fayiloli na iya rage maki ba tare da sa lamba ta fi sauƙin fahimta gaske ba.
- **Wasu sarƙaƙiya ta asali ce, ba ta bazata ba.** Matsala mai wuyar gaske na iya buƙatar lamba mai sarƙaƙiya gaske; manufar ita ce rage sarƙaƙiyar bazata, ba kawar da duk sarƙaƙiya ba tare da bambanci ba.
- **Yi amfani da ma'aunan sarƙaƙiya don rarrabewa, ba a matsayin katin ƙimar mutum ko tawaga ba.** Suna nuna inda za a duba, ba wanda za a zarga ba.
- **Alkibla da bambance-bambance sun fi kowane iyaka cikakke muhimmanci.** Alkibla mai hauhawa ko bambanci mai tsanani ya fi sigina mai amfani fiye da matsakaicin tawaga.

## Shawarwari

### Yi amfani da ma'aunan sarƙaƙiya don rarrabe ƙoƙarin bita da sake tsarawa

Gudanar da nazarin sarƙaƙiya a duk lamba ka yi amfani da sakamakon don fifita inda kallon ɗan adam na kusa ko jarin sake tsarawa zai fi ba da lada: ayyuka ko fayiloli da suke samun maki nesa sama da yankin yau da kullum na lambar kanta su ne wuraren da suka fi daraja a duba da farko. Wannan amfanin rarrabewa, gano inda za a duba, shi ne mafi karewa, mafi daraja amfanin ma'aunan sarƙaƙiya,
nesa fiye da amfani da su a matsayin ƙofar wucewa/faduwa cikakke.

### Kafa iyakoki bisa lambarka, ba lamba ta duniya ba

Iyakokin sarƙaƙiya cikakku da aka aro ba tare da tunani ba daga al'adar masana'antu (maki goma ƙa'idar hannu ce da aka ambata a kai-a-kai) na iya zama masu sassauƙa ko tsauri fiye da kima dangane da fannin ku: parser ko injin ƙa'idoji na iya samun ainihin sarƙaƙiya mafi girma ta halal fiye da sabis na CRUD na yau da kullum. Daidaita iyakokinku
bisa ainihin rarraba lambarku, ka ɗauki keta iyaka a matsayin dalilin duba kusa, ba gazawar build ta atomatik ba, sai dai idan tawagarku ta zaɓi wannan manufa mai tsauri da gangan da cikakken sanin musayarta.

### Kalli yaudara ta raba ba tare da sauƙaƙawa ta gaske ba

Hanyar da ta fi yawa ta yaudarar makin sarƙaƙiya ita ce tsarin sauyawa na batu 1.2 da aka yi amfani da shi ga wannan takamaiman ma'auni: raba aiki guda mai sarƙaƙiya gaske zuwa ƙananan ayyuka da yawa da kowanne yake samun maki mai kyau, yayin da tsarin gaba ɗaya ya kasance mai wuyar fahimta daidai, ko wani lokaci ya zama mafi wuya, domin
dabarun yanzu sun watse a ƙarin fayiloli da ƙarin kaikaice a tsakaninsu. Haɗa ma'aunan sarƙaƙiya da bita ta inganci ko rabon ya fayyace lamba gaske, ko kawai ya mayar da sarƙaƙiyar zuwa wani wuri da ma'aunin ba zai iya gani ba.

### Bambanta sarƙaƙiya ta asali da ta bazata kafin ka mayar da martani

Kafin ɗaukar babban makin sarƙaƙiya a matsayin matsala da za a gyara, tambaya ko ainihin matsalar tana buƙatar waɗannan hanyoyi masu yawa masu zaman kansu, dabarun lissafin haraji suna da rassa da yawa ta halal, misali, ko sarƙaƙiyar tana zuwa daga dalilai da za a iya kauce musu: sharuɗɗa masu gida-gida sosai da za a iya lallasa su, dabaru da aka maimaita da za a iya
haɗa su, ko iyakokin alhaki marasa bayyana da za a iya sake zana. Rukuni na biyu kawai shi ne ainihin matsalar inganci da wannan ma'auni ya kamata ya sa ka gyara.

### Bi alkibla da bambance-bambance, ba matsakaicin hoto kawai ba

Matsakaicin makin sarƙaƙiya na duk lamba yana motsawa kaɗan da wuya yana da amfani shi kaɗai; sarƙaƙiyar fayil na musamman da take hauhawa sosai a canje-canje da yawa, ko ƙaramin adadin bambance-bambance masu tsanani a lamba mai kyau da ba haka ba, sigina ce mafi amfani nesa. Bi alkibla a tsawon lokaci da wutsiyar bambance-bambance duka, ka yi amfani da su don haifar da
takamaiman bincike, mai manufa maimakon babban shirin rage sarƙaƙiya mara mai da hankali.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Iyaka cikakke ta duniya | Mai sauƙi, mai daidaito, mai sauƙin sarrafawa ta atomatik | Yana watsi da bambancin fanni na halal; ana iya yaudararsa ta raba |
| Iyaka bisa lambar kanta | Ya fi dacewa da ainihin mahalli | Yana buƙatar ƙarin saiti da sake daidaitawa lokaci-lokaci |
| Sarƙaƙiya a matsayin ƙofar build ta atomatik | Yana tilasta daidaito ba tare da nauyin bitar ɗan adam ba | Zai iya toshe lamba mai sarƙaƙiya ta halal amma da aka tsara da kyau, ko ba da lada ga raba da ɓoyewa |
| Sarƙaƙiya a matsayin siginar rarrabewa don bitar ɗan adam | Yana kama ainihin matsalolin inganci da raba kaɗai zai rasa | Yana buƙatar ƙarin lokacin bitar ɗan adam fiye da ƙofar atomatik gaba ɗaya |

Babban saɓani shi ne **sarrafa ta atomatik da hukunci**. Ƙofar sarƙaƙiya ta atomatik gaba ɗaya tana da arha a tilasta kuma mai daidaito, amma tana iya toshe lamba mai sarƙaƙiya ta halal, wadda aka tsara da kyau, da ba da lada ga raba na zahiri da yake yaudarar maki ba tare da sauƙaƙa komai gaske ba. Warware saɓanin ta amfani da nazarin sarƙaƙiya ta atomatik don
bayyana ƴan takara don bita, da kiyaye ainihin hukuncin, wannan sarƙaƙiya ta asali ce ko ta bazata, sake tsarawar ta fayyace gaske ko ta mayar da sarƙaƙiyar kawai, ga mai bita ɗan adam maimakon ƙofar atomatik mai tauri kaɗai.

## Tambayoyin tattaunawa da tawagarka

1. **Iyakokin sarƙaƙiyarmu an daidaita su ne bisa ainihin rarraba lambarmu, ko an aro su ba tare da tunani ba daga al'adar masana'antar gama gari?** Ɗauki ainihin rarraba sarƙaƙiyar lambarku ka duba ko iyakokinku na yanzu suna da ma'ana a kanta, maimakon ɗaukar lamba da aka ambata a kai-a-kai tana aiki a ko'ina ga fannin ku.

2. **Mun taɓa ganin aiki an raba shi zuwa da yawa ƙanana ba tare da lambar da ta samu ta zama mafi sauƙin fahimta ba?** Wannan shi ne mafi bayyanannen alamar tsarin yaudarar raba da wannan batu yake gargaɗi a kai. Duba sake tsarawar kwanan nan da maki na sarƙaƙiya ya motsa shi da farko ka kimanta da gaskiya ko ya inganta fahimtar gaske.

3. **A ina a lambarmu sarƙaƙiya ta asali ce ga matsalar, kuma a ina ta bazata ce kuma za a iya gyarawa?** Bi bambance-bambancenku mafi sarƙaƙiya ka rarraba su zuwa waɗannan rukunoni biyu a fili, domin rukuni na biyu kawai yana wakiltar ainihin matsalar inganci, mai yiwuwar aiki a kai.

4. **Muna amfani da ma'aunan sarƙaƙiya don rarrabe ƙoƙarin bita, ko a matsayin ƙofar atomatik mai tauri ba tare da hukuncin ɗan adam ba?** Tattauna ko hanyar tilastawarku ta yanzu tana barin sarari don bambancin asali-da-bazata da wannan batu yake ba da shawara, ko tana ɗaukar kowane keta iri ɗaya ba tare da la'akari da mahalli ba.

5. **An taɓa amfani da makin sarƙaƙiya, ko da ba bisa ƙa'ida ba, don hukunta ingancin aikin injiniya ɗaya?** Wannan yana haɗarin tarkon kimanta mutum iri ɗaya da batu 3.4 yake gargaɗi a kai game da ma'aunan ayyuka, da aka yi amfani da shi a nan ga ma'aunan lamba, kuma yana gayyatar martanin yaudara iri ɗaya.

6. **Yaya alkiblar sarƙaƙiyarmu take a shekarar da ta wuce ga fayilolinmu mafi muhimmanci, waɗanda ake canzawa mafi yawa?** Haɗa wannan da nazarin churn da hotspot daga batu 4.3, domin fayil da yake mai sarƙaƙiya sosai kuma ake canza shi akai-akai ya cancanci kulawa tun kafin wanda yake mai sarƙaƙiya amma da wuya a taɓa shi.

## Mahangar Ɓangarori

**Sabon kamfani.** Ma'aunan sarƙaƙiya yawanci ba su da gaggawa a wannan sikelin; girman lambar yana da ƙanƙanta isa har sanin ba bisa ƙa'ida ba sau da yawa yana maye gurbin auna na hukuma. Al'adar da ta cancanci ɗauka da wuri ita ce gudanar da binciken sarƙaƙiya lokaci-lokaci kawai don kama takamaiman fayil da yake zama mai wuyar sarrafawa a shiru kafin tawagar ta girma fiye da yadda za a lura ba bisa ƙa'ida ba.

**Ƙaramar sana'a.** Yawancin kayan nazarin tsaye na zamani suna ba da rahoton ma'aunan sarƙaƙiya a matsayin ɓangare na tsarin linting mai faɗi, kyauta ko mai arha; yi amfani da fitarwar a matsayin siginar rarrabewa lokaci-lokaci maimakon saka jari a kayan aiki na musamman. Mai da hankali kan fayilolinku da ake canzawa mafi yawa da farko.

**Babban kamfani.** Ma'aunan sarƙaƙiya a sikeli sun fi daraja idan aka haɗa su da bayanan churn (batu 4.3) don fifita jarin sake tsarawa a lambar da ta yi girma fiye da yadda wani mutum zai iya bincika da hannu. Daidaita iyakoki ga kowane sabis ko fanni maimakon amfani da lamba guda ta duk ƙungiya, domin sarƙaƙiyar halal tana bambanta sosai a nau'ikan tsarin daban-daban.

**Gwamnati.** Tsarin gwamnati na dogon lokaci sau da yawa suna tara sarƙaƙiya a hankali a tsawon shekaru ko shekaru goma na sauye-sauyen buƙatu a hankali, kuma binciken sarƙaƙiya zai iya zama kayan aiki mai shawo kai, na zahiri don tabbatar da jarin sabuntawa ko sake tsarawa ga masu ruwa da tsaki da in ba haka ba za su ga tsarin a matsayin "yana aiki" kawai don haka bai cancanci jari ba.

## Misalai

**Babban kamfani.** Kamfanin sarrafa biyan kuɗi ya gudanar da binciken sarƙaƙiya na duk lamba a karon farko ya gano aikin tabbatar da ma'amala guda mai makin cyclomatic fiye da sau goma na matsakaicin lambar. Bincike ya gano sarƙaƙiyar kusan gaba ɗaya ta bazata ce: shekaru na ƙara sarrafa lamurran musamman ga takamaiman masu ba da biyan kuɗi a hankali sun taru zuwa sharuɗɗa masu gida-gida sosai da za a iya sake tsara su zuwa tsarin
strategy mai tsabta da yake raba dabaru na takamaiman mai bayarwa. Sake tsarawar, da aka fifita kai tsaye domin binciken sarƙaƙiya ya gano ta a matsayin manufa guda mafi daraja a lambar, ta rage makin sarƙaƙiyar aikin da fiye da 80% kuma, mafi muhimmanci, ta rage ƙimar lahani a wannan takamaiman hanyar lamba a bayyane a rubu'i biyu da suka biyo baya.

**Gwamnati.** Injin lissafin fa'idodi na hukumar haraji mai shekaru da yawa ya sami maki mai girma sosai a ma'aunan sarƙaƙiya a kusan kowane aiki, wanda ya jawo zaton farko cewa duk tsarin yana buƙatar sake rubutawa daga tushe. Bita mai zurfi, aiki-aiki, da ta bambanta sarƙaƙiya ta asali da ta bazata ta gano cewa yawancin sarƙaƙiyar tana nuna ƙa'idodin doka na ainihi gaske, wanda
da gaske yake da waɗannan rassa da yawa da lamurra na musamman da doka ta ba da umarni, yayin da ƙaramin rukuni ya fito daga maimaita da za a iya kauce masa a hanyoyin lissafi masu kama. Tawagar ta nufi rukunin sarƙaƙiyar bazata kawai don sake tsarawa, tana kauce wa sake rubutawa mai tsada, mai haɗari gaba ɗaya yayin da ta ci gaba da inganta wuraren tsarin mafi matsala gaske a bayyane.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar amfani da ma'aunan sarƙaƙiya da kyau ita ce jarin sake tsarawa mai manufa, mai daraja: misalin kamfanin biyan kuɗi na sama yana nuna gyara guda, da aka nufa da kyau, da aka gano ta binciken sarƙaƙiya, da ya rage lahani a bayyane daidai a hanyar lamba mafi haɗari, a ɗan ƙaramin farashin da babban shirin sake tsarawa mara manufa zai buƙata.

Cikakken farashin mallaka ƙanƙanta ne: yawancin tarin kayan aikin haɓakawa na zamani suna ƙididdige ma'aunan sarƙaƙiya ta atomatik a matsayin ɓangare na nazarin tsaye (batu 4.4), kuma ainihin jarin lokaci ne na hukuncin ɗan adam don fassara sakamako daidai, bambanta sarƙaƙiya ta asali da ta bazata da kama yaudarar raba, ba wani sabon farashin kayan aiki mai muhimmanci ba.

## Mummunan Halaye da Tarkuna

- **Ɗaukar makin sarƙaƙiya a matsayin hukuncin inganci kai tsaye:** yana auna wata takamaiman kadara ɗaya, ba ingancin lamba gaba ɗaya ba.
- **Raba aiki don yaudarar maki ba tare da sauƙaƙawa ta gaske ba:** tsarin yaudarar raba da wannan batu ya ambata musamman.
- **Amfani da iyaka ta duniya ba tare da daidaita ta ga lambarka ba:** yana samar da tilastawa mai sassauƙa ko tsauri fiye da kima dangane da fanni.
- **Amfani da ma'aunan sarƙaƙiya don kimanta injiniyoyi ɗaiɗai:** yana gayyatar yaudara kuma yana amfani da ma'auni da aka nufa don rarrabewa, ba hukunci ba, ba daidai ba.
- **Ɗaukar duk sarƙaƙiya a matsayin mai yiwuwar gyarawa daidai:** sarƙaƙiya ta asali daga matsala mai wuyar gaske ba lahani ba ce da za a kawar.
- **Watsi da alkibla da bambance-bambance don fifita matsakaicin duka lamba, mai sauƙi:** yana rasa siginar da ta fi yiwuwar aiki a kai da wannan rukunin ma'auni yake bayarwa.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba a auna sarƙaƙiya, ko ana auna ta da iyaka ta duniya, wadda ba a bincika ba, da ake amfani da ita ba tare da tunani ba.
- **Mataki na 2, Haɓakawa:** Ana tattara ma'aunan sarƙaƙiya amma da wuya a yi aiki a kansu, kuma babu bambanci tsakanin sarƙaƙiya ta asali da ta bazata.
- **Mataki na 3, Daidaitawa:** An daidaita iyakoki bisa rarraba lambar kanta, kuma ma'aunan sarƙaƙiya suna jagorantar rarrabe bita da sake tsarawa da daidaito a duk ƙungiya.
- **Mataki na 4, Gudanarwa:** Ana sa ido kan alkiblar sarƙaƙiya da bambance-bambance a fili kuma ana haɗa su da bayanan churn (batu 4.3) don fifita jarin sake tsarawa; ana lura da yaudarar raba.
- **Mataki na 5, Tsarawa:** Ƙungiyar za ta iya nuna takamaiman ingantawar ƙimar lahani da aka danganta kai tsaye ga jarin sake tsarawa da sarƙaƙiya ta sanar, kuma bayanan sarƙaƙiya shigarwa ce ta yau da kullum, abin amincewa ga shawarwarin jarin injiniya.

## Ra'ayoyin tattaunawa

1. Menene aikinmu ko fayil ɗinmu mafi sarƙaƙiya guda, kuma sarƙaƙiyarsa ta asali ce ko ta bazata?
2. Mun taɓa yaudarar makin sarƙaƙiya ta raba ba tare da sauƙaƙawa ta gaske ba?
3. An daidaita iyakokinmu bisa lambarmu, ko an aro su ba tare da tunani ba?
4. A ina babban sarƙaƙiya yake haɗuwa da babban churn a lambarmu yanzu?
5. Bayanan sarƙaƙiya sun taɓa sanar da shawarar jarin sake tsarawa, ko suna zaune ba a amfani da su?

## Muhimman Abubuwan Koyo

- Ma'aunan sarƙaƙiya kamar **cyclomatic complexity** suna hasashen wahalar gwaji da lahani; ba sa auna ingancin lamba gaba ɗaya kai tsaye.
- Bambanta **sarƙaƙiya ta asali** (daga matsala mai wuyar gaske) da **sarƙaƙiya ta bazata** (za a iya kauce mata ta ƙirar da ta fi kyau) kafin ka mayar da martani ga babban maki.
- Kalli **yaudarar raba**: raba lamba don rage maki ba tare da sauƙaƙa komai gaske ba.
- Yi amfani da ma'aunan sarƙaƙiya don **rarrabewa**, jagorantar ƙoƙarin bita da sake tsarawa, ba a matsayin katin ƙimar mutum ko ƙofar atomatik mai tauri ba.
- Daidaita iyakoki ga **rarraba lambarka**, ka bi **alkibla da bambance-bambance**, ba matsakaicin hoto kawai ba.

## Majiyoyi da Ƙarin Karatu

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): takardar sarƙaƙiyar cyclomatic ta asali.
- *Code Complete*, na Steve McConnell (jagora mai amfani kan sarrafa sarƙaƙiya a gina manhaja).
- *Working Effectively with Legacy Code*, na Michael Feathers (dabarun rage sarƙaƙiya cikin aminci a lamba da ake da ita, mai wuyar canzawa).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): ma'aunin cognitive complexity da bambancinsa da cyclomatic complexity.
