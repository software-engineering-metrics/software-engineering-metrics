# 6.1 Alamomin matakin hidima, maƙasudai, da kasafin kuskure

## Bayani da Dalili

**[Injiniyan dogaron shafi (Site reliability engineering, SRE)](https://en.wikipedia.org/wiki/Site_reliability_engineering)**, ladabin da Google ya fara kuma aka rubuta shi a littafin *Site Reliability Engineering*, ya ba da ƙamus da wannan batu yake ginawa a kai kai tsaye: **alamar matakin hidima (service level indicator, SLI)** sigina ce da aka auna kai tsaye ta lafiyar hidima, jinkirin buƙata, ƙimar kuskure, samuwa. **Maƙasudin matakin hidima (service level objective, SLO)** shi ne kewayon manufa na wannan alama,
misali, 99.9% na buƙatu suna samun nasara cikin milisakan 200. Kuma **kasafin kuskure (error budget)** shi ne rashin cikar da aka yarda da shi, 0.1% na buƙatun da aka yarda su kasa, ana ɗaukarsa ba a matsayin lahani da za a kawar ba amma albarkatu da za a iya kashewa da gangan don ɗaukar haɗari: jigilar canji mai haɗari, gudanar da gwaji, ko kawai karɓar cewa cikakken dogaro ba shi yiwuwa kuma, fiye da wani matsayi, bai cancanci farashinsa ba.

Wannan ra'ayi na ƙarshe, kasafin kuskure a matsayin albarkatu da za a iya kashewa maimakon lamba da za a rage zuwa sifili, shi ne mafi muhimmin ra'ayi guda ɗaya a wannan batu kuma wataƙila a duk wannan sashe. Yana warware saɓani da yake addabar ƙungiyoyi da yawa: injiniya tana so ta jigilar fasali ta ɗauki haɗari masu ma'ana; ayyuka suna son matsakaicin kwanciyar hankali. Ba tare da kasafin kuskure da aka raba, da aka ƙididdige ba, wannan yana zama tattaunawa mara ƙarewa, mai cike da siyasa.
Da shi, yana zama doka mai sauƙi, ta zahiri: kashe kyauta yayin da kasafin ya rage, rage gudu da fifita aikin kwanciyar hankali ta atomatik da zarar ya ƙare. Wannan yana mayar da savani na falsafa zuwa na lissafi.

Ga manyan tawagogi, SLOs da kasafin kuskure su ne abin da yake sa dogaro ya zama mai aunuwa da za a iya tattaunawa a kai maimakon cikakken abu mara yiwuwa, wanda ba a faɗa ba da kowace tawaga take rasawa a shiru tana jin laifi maras haske. Ƙungiyoyin babban kamfani suna amfani da SLOs don kafa bayyanannun tsammanin kwangila tsakanin tawagogi da abokan ciniki; ƙungiyoyin gwamnati da suke gudanar da muhimman kayayyakin more rayuwa na jama'a suna amfani da su don kafa maƙasudan dogaro masu karewa, masu hujja ga jama'a maimakon ma'aunin cikakke maras yiwuwa da babu tsarin gaske da zai iya ɗorewa.

## Muhimman Ƙa'idoji

- **Dogaro 100% maƙasudi ne da bai dace ba ga kusan kowane tsari.** Yawanci ba za a iya cim ma shi ba, kuma bin sa fiye da wani matsayi yana cinikin sauri kai tsaye ba tare da wani ainihin fa'idar mai amfani ba.
- **Ya kamata SLO ya nuna abin da masu amfani suke lura da shi da kulawa da shi gaske**, ba lamba mai zagaye ta son rai da aka zaɓa domin tana jin kamar tabbatarwa ba.
- **Kasafin kuskure yana mayar da dogaro zuwa albarkatu da za a iya kashewa**, yana ba injiniya da ayyuka doka ɗaya, ta zahiri, da aka raba ta lokacin jigilar da sauri da lokacin rage gudu.
- **Dole ne a auna SLIs daga ainihin ƙwarewar mai amfani** duk inda zai yiwu, ba kawai daga lafiyar tsarin cikin gida da kansa ya ba da rahoto ba.
- **Ƙare kasafin kuskure yana jawo martani da aka riga aka ƙayyade, aka amince da shi**, ba jayayya ta ad hoc a duk lokacin da ya faru ba.

## Shawarwari

### Zaɓi SLIs da suke nuna ainihin ƙwarewar mai amfani

Zaɓi alamomi da aka auna kusa da ainihin ƙwarewar mai amfani gwargwadon iko: ƙimar nasarar buƙata da jinkiri da aka auna a gefe ko load balancer, ba kawai binciken lafiyar hidima na cikin gida da zai iya ba da rahoton "lafiya" yayin da masu amfani suke fuskantar matsaloli na gaske ba. SLI da yake auna abin da mai amfani bai taɓa lura da shi ba, wani ɓangaren cikin gida yana tashi a fasaha yayin da cikakken buƙata har yanzu ta kasa,
yana auna abin da bai dace ba ko da yaya yake da sauƙin kayan aiki.

### Kafa maƙasudin SLO bisa abin da masu amfani suke buƙata gaske, ba lamba mai zagaye ta son rai ba

Ƙi ɗabi'ar kafa maƙasudi kamar "99.99% samuwa" kawai domin yana jin kamar tsanani mai burgewa. Maimakon haka, bincika wane matakin dogaro masu amfani suke lura da shi da kulawa da shi gaske, ana sanar da shi ta bayanan matsalolin tarihi, binciken masu amfani, da ainihin farashin cim ma kowane ƙarin mataki na dogaro, domin tafiya daga 99.9% zuwa 99.99% yawanci yana kashe ƙoƙarin injiniya nesa fiye da tafiya daga 99% zuwa 99.9%, don fa'ida mai raguwa kuma daga ƙarshe maras muhimmanci da mai amfani zai iya lura da ita.

### Ɗauki kasafin kuskure a matsayin albarkatu da za a iya kashewa da martani da aka riga aka ƙayyade ga ƙarewa

Lissafa kasafin kuskure kai tsaye daga SLO (maƙasudin samuwa na 99.9% a kwanaki 30 yana ba da damar kusan mintuna 43 na lokacin dakatawa da aka yarda) ka bi kashe kuɗi a kansa a kai a kai. Amince, a gaba kuma kafin kowace takamaiman matsala, abin da zai faru idan kasafin ya ƙare: manufa ta kowa, mai tasiri ita ce aikin fasali yana tsayawa kuma fifikon tawagar yana canzawa ta atomatik zuwa aikin dogaro har sai kasafin ya murmure.
Wannan doka da aka riga aka ƙayyade tana kawar da buƙatar sake yin shari'a kan ciniki a ƙarƙashin matsi yayin kowace matsala ɗaiɗai.

### Yi amfani da kasafin kuskure don yin shawarwarin haɗari da gangan, masu sani

Kasafin kuskure mai lafiya, wanda ba a kashe ba ba abin da za a tara ba ne; izini ne na ɗaukar haɗari masu ma'ana, jigilar canji mai haɗari mafi girma amma abin karɓa, gudanar da gwajin chaos engineering (batun chaos engineering na littafin 'yar'uwa `software-engineering-guide` yana rufe wannan kai tsaye), ko karɓar canjin gine-gine mai haɗari, domin kasafin yana wanzuwa musamman don a kashe shi da gangan maimakon a kiyaye shi ba tare da taɓawa ba.
Kasafin kuskure da ba a taɓa kashe shi ba yana nuna ko dai tawaga mai taka tsantsan fiye da kima ko SLO da aka kafa a sako-sako dangane da ainihin dogaron da aka cim ma, duka sun cancanci bincike.

### Bita ka sake duba SLOs lokaci-lokaci, bisa shaida, ba al'ada ba

SLO da aka kafa shekaru da suka wuce ba lallai ne ya nuna tsammanin masu amfani, gine-ginen tsari, ko fifikon kasuwanci na yanzu ba. Bita SLOs akai-akai, ana duba ainihin dogaron tarihi da aka cim ma, ra'ayoyin masu amfani, da ko maƙasudin har yanzu yana wakiltar wurin ciniki mai ma'ana maimakon ko dai maƙasudi mai sauƙin cim ma da za a iya tsaurara don ba da damar ƙarin sauri a wani wuri, ko maras gaskiya wanda tawagar ta daina ƙoƙarin cim ma shi a zahiri.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Babu SLO na hukuma (ma'ana "mai dogaro gwargwadon iko") | Babu nauyin kafawa | Tattaunawa mara ƙarewa, marar tushe tsakanin sauri da kwanciyar hankali; babu doka da aka raba |
| SLO na buri, mai girma sosai (99.99%+) | Yana nuna muhimmancin dogaro | Sau da yawa farashi mara buƙata; fa'ida mai raguwa fiye da abin da masu amfani suke lura da shi gaske |
| SLO bisa shaida, bisa ƙwarewar mai amfani | Yana nuna ƙima ta gaske; mai karewa kuma mai yiwuwar cim ma | Yana buƙatar ainihin bayanai da nazari don kafa shi daidai |
| Kasafin kuskure da martanin ƙarewa da aka riga aka ƙayyade | Yana kawar da tattaunawar ad hoc; yanke shawara ta zahiri, mai sauri | Yana buƙatar goyon bayan ƙungiya da ladabi don girmama dokar da aka riga aka ƙayyade gaske |

Babban saɓani shi ne **buri da yiwuwar cim ma**. SLO mai girma, na buri yana jin kamar yana nuna muhimmancin inganci, amma bin dogaro fiye da abin da masu amfani suke lura da shi yana cinikin sauri na gaske ba tare da ainihin fa'ida ba, kuma maƙasudi marar gaskiya da tawagar ba ta taɓa cim ma shi ba yana koya wa kowa ya daina ɗaukar SLO da muhimmanci kwata-kwata. Warware saɓanin ta kafa SLO a kan ainihin shaida, me masu amfani suke lura da shi, me tsarin ya cim ma a tarihi, nawa kowane ƙarin mataki yake kashewa, maimakon buri ko sha'awar yin kama da tsanani a katin maki.

## Tambayoyin tattaunawa da tawagarka

1. **SLO ɗinmu na yanzu an kafa shi bisa shaida game da abin da masu amfani suke lura da shi gaske, ko an kafa shi bisa buri domin lamba mai girma ta ji tana da muhimmanci?** Bi asalin maƙasudinku na yanzu, idan za ku iya, ku tantance da gaskiya ko yana nuna ainihin binciken masu amfani ko hankalin injiniya kaɗai.

2. **Muna da martani da aka riga aka ƙayyade, aka amince da shi ga ƙarewar kasafin kuskure, ko ana sake yin shari'a kan ciniki a duk lokacin da ya faru?** Idan amsar gaskiya ita ce na biyu, wannan gibi ya cancanci rufewa kafin matsala ta gaba ta tilasta jayayya a ƙarƙashin matsi.

3. **Kasafin kuskurenmu yana taɓa kashewa da gangan, a kan canji mai haɗari da aka ƙididdige ko gwaji, ko yana cinyewa ne kawai bisa kuskure ta matsaloli?** Kasafin da ba a taɓa kashe shi da gangan ba na iya nuna tawaga mai taka tsantsan fiye da kima da take rasa damammaki na halal da kasafin yake wanzuwa don ba da damar yi.

4. **An auna SLIs ɗinmu daga ainihin ƙwarewar mai amfani, ko daga lafiyar tsarin cikin gida da ba lallai ba ne ya nuna abin da masu amfani suke fuskanta?** Duba kayan aikinku na yanzu a kan wannan takamaiman bambanci; gibi ne na kowa ko da a shirye-shiryen dogaro da suka manyanta.

5. **Yaushe ne muka bita SLO ɗinmu ƙarshe a kan shaida ta yanzu, kuma wani abu ya canza, tsammanin masu amfani, gine-ginen tsari, fifikon kasuwanci, da zai tabbatar da sake duba shi?** Idan ba za ku iya tunawa da bita na kwanan nan ba, rashin shi kansa ya cancanci tattaunawa.

6. **Me zai kashe mu, a ƙoƙarin injiniya, don ɗaga SLO ɗinmu na yanzu da ƙarin "tara" guda na dogaro, kuma wannan farashi zai cancanta ta wata ainihin fa'idar mai amfani?** Wannan tsarin fa'ida-da-farashi na zahiri yana taimakawa wajen kafa saɓanin buri-da-yiwuwar cim ma a ainihin lambobi maimakon fifiko na ra'ayi.

## Mahangar Ɓangarori

**Sabon kamfani.** SLOs na hukuma yawanci ba lallai ba ne da wuri sosai, lokacin da tawagar za ta iya amsa matsalolin dogaro kai tsaye kuma ba bisa ƙa'ida ba. Ɗauki aƙalla SLO na kusanci, ba na hukuma ba da zarar kuna da abokan ciniki masu biya na gaske da suke dogara da samuwa, domin ladabin maƙasudi a fili, ko da an bi shi a sako-sako, yana taimakawa wajen fifita aikin dogaro a kan matsin fasali da wuri fiye da yadda yawancin matasan kamfanoni suke tunani.

**Ƙaramar sana'a.** Yawancin dandalin ɗaukar nauyi da lura na zamani suna ba da rahoton bayanan samuwa da jinkiri na asali da ƙaramin saiti; yi amfani da wannan don kafa SLO mai sauƙi, mai yiwuwar cim ma maimakon na buri da ba za ku iya bi ko aiki a kai da ƙarancin ƙarfin ayyuka ba.

**Babban kamfani.** SLOs a wannan sikelin sau da yawa suna ƙarƙashin yarjejeniyoyin matakin hidima na kwangila masu sakamakon kuɗi na gaske, wanda ke sa kafa maƙasudi bisa shaida da sarrafa kasafin kuskure da ladabi su zama masu muhimmanci musamman. Saka jari a SLIs na ainihi, bisa ƙwarewar mai amfani maimakon binciken lafiya na cikin gida masu sauƙi, ka kafa manufar martanin ƙarewa da aka riga aka ƙayyade a hukumance, da goyon bayan shugabanni, kafin a buƙace ta a ƙarƙashin matsi.

**Gwamnati.** Maƙasudan dogaro na ɓangaren gwamnati ga muhimman kayayyakin more rayuwa wani lokaci suna da nauyin doka ko ƙa'ida, kuma maƙasudi marar gaskiya, da ba a cim ma ba da aka gano a lokacin bincike ko matsala ta jama'a yana lalata amincewar hukuma sosai. Kafa maƙasudai bisa ainihin buƙatar mai amfani da manufa da aka rubuta, ka kasance mai bayyanawa a bainar jama'a game da cinikin da gangan da kasafin kuskure yake wakilta, maimakon nuna ma'aunin cikakke da ba za a iya cim ma ba.

## Misalai

**Babban kamfani.** Kamfanin ajiyar cloud ya yi niyyar "mafi girman samuwa" tsawon shekaru ba tare da SLO na hukuma ba, wanda ya haifar da saɓani na yau da kullun, wanda ba a warware ba tsakanin tawagar samfuri (da take so ta jigilar fasali da sauri) da tawagar kayayyakin more rayuwa (da take son matsakaicin taka tsantsan), ana sake yin shari'a a kowane taron shirin fitarwa. Ɗaukar SLO na samuwa na 99.95% na hukuma da bayyanannen kasafin kuskure da manufa da aka riga aka ƙayyade, aikin fasali yana tsayawa ta atomatik lokacin da kasafin ya ƙare, ya warware tattaunawar da ke maimaituwa gaba ɗaya: duka tawagogin biyu za su iya ganin lamba ɗaya su amince da doka ɗaya,
kuma kamfanin ya ba da rahoton ƙaruwa mai aunuwa a fasalolin da aka jigilar a lokutan lafiyar kasafi tare da raguwar gudu mai aunuwa, da gangan a lokuta biyu na shekarar da ta biyo baya da kasafin ya ƙare gaske, daidai yadda manufar ta nufa.

**Gwamnati.** Tsarin faɗakarwa na jama'a na hukumar yanayi ta ƙasa ya yi aiki tsawon shekaru a ƙarƙashin tsammani ba bisa ƙa'ida ba na "koyaushe a samu," ba tare da maƙasudi da aka rubuta ba kuma da babban matsin aiki, wanda ba a magance ba, kan tawagar aikin kira da take ƙoƙarin cika ma'auni da ba a faɗa ba, wanda ba zai yiwu ba. Sabon SLO na hukuma da aka ɗauka, samuwa 99.9% tare da bayanin kasafin kuskure da aka sanar a fili ga jama'a, ya ba tawagar ayyuka izini bayyananne, mai karewa na tsara tagogin kulawa da aka shirya a cikin kasafin, abin da tsammanin "koyaushe a samu" da ba a faɗa ba na baya ya sa ya zama mai wahala ta fuskar siyasa ko da ya zama dole don lafiyar tsari na dogon lokaci.
Sadarwa ga jama'a da ta bayyana ra'ayin kasafin kuskure kai tsaye, maimakon ɓoye shi, an karɓe ta da kyau a matsayin alamar ayyuka masu gaskiya, balagaggu maimakon raunana alƙawarin ingancin hidima.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar ɗaukar SLOs da kasafin kuskure a hukumance ita ce warware tattaunawa mara ƙarewa, mai tsada ta fuskar siyasa tsakanin sauri da kwanciyar hankali da doka ɗaya, ta zahiri, da aka raba. Misalin ajiyar cloud na sama yana nuna wannan a zahiri: shekaru na saɓani mai maimaituwa, wanda ba a warware ba tsakanin tawagogi biyu an warware su da maƙasudi guda na hukuma da manufa da aka riga aka ƙayyade, yana 'yantar da babban ƙarfin ƙungiya da a baya ya tafi sake yin shari'a kan ciniki iri ɗaya akai-akai.

Cikakken farashin mallaka ya haɗa da ƙoƙarin nazari don kafa maƙasudi bisa shaida daidai da ladabin girmama martanin ƙarewa da aka riga aka ƙayyade ko da a ƙarƙashin matsin jigilar fasalin da ake so musamman ta wata hanya. Wannan farashin ladabi na gaske ne, amma ya yi ƙasa nesa fiye da farashin mai ci gaba na tattaunawa mara warwarewa, ta kullum da take cinye ƙarfin ƙungiya a kowane zagayen shiri har abada.

## Mummunan Halaye da Tarkuna

- **Kafa SLO na buri ba tare da shaida a bayansa ba:** yana samar da maƙasudi marar gaskiya da tawagar ta daina ɗaukarsa da muhimmanci, ko mai tsada fiye da kima da yake bin fa'ida da masu amfani ba sa lura da ita.
- **Babu martani da aka riga aka ƙayyade ga ƙarewar kasafin kuskure:** yana tilasta jayayya mai wahala ɗaya ta ciniki a ƙarƙashin matsi a duk lokacin da ya faru.
- **Auna SLIs daga lafiyar tsarin cikin gida maimakon ainihin ƙwarewar mai amfani:** na iya ba da rahoton "lafiya" yayin da masu amfani suke fuskantar matsaloli na gaske.
- **Ba a taɓa kashe kasafin kuskure mai lafiya da gangan ba:** na iya nuna taka tsantsan fiye da kima da rasa damar halal.
- **Kafa maƙasudi sau ɗaya ba a sake duba shi ba:** SLO zai iya tsufa yayin da tsammanin masu amfani, gine-ginen tsari, da fifiko suke canzawa.
- **Ɗaukar manufar kasafin kuskure a matsayin zaɓi a ƙarƙashin matsi:** doka da aka riga aka ƙayyade da ake keta ta a duk lokacin da bai dace ba ba ta ba da ainihin ƙimar yanke shawara.

## Matakan Balaga

- **Mataki na 1, Farawa:** Maƙasudan dogaro ba a faɗa su ba ne ko na buri, ba tare da SLO, SLI, ko kasafin kuskure na hukuma da aka ayyana ba.
- **Mataki na 2, Haɓakawa:** Wasu hidimomi suna da SLO ba bisa ƙa'ida ba, amma SLIs ba lallai ne su nuna ainihin ƙwarewar mai amfani ba kuma babu manufar ƙarewa da aka riga aka ƙayyade.
- **Mataki na 3, Daidaitawa:** SLOs bisa shaida tare da SLIs na ainihin ƙwarewar mai amfani da manufar ƙarewar kasafin kuskure da aka riga aka ƙayyade an kafa su da daidaito a duk muhimman hidimomi.
- **Mataki na 4, Gudanarwa:** Ana kashe kasafin kuskure sosai da gangan kan ɗaukar haɗari da aka ƙididdige, kuma ana bita ana sake duba SLOs akai-akai, bisa shaida.
- **Mataki na 5, Tsarawa:** An haɗa SLOs da kasafin kuskure a duk ƙungiya a matsayin tsarin da aka raba, na zahiri don daidaita sauri da kwanciyar hankali, kuma ƙungiyar za ta iya nuna takamaiman shawarwari da tsarin ya ba da damar yi da tattaunawa mara tushe ba za ta warware da inganci ba.

## Ra'ayoyin tattaunawa

1. SLO ɗinmu na yanzu an kafa shi bisa shaida, ko bisa buri?
2. Muna da martani da aka riga aka ƙayyade ga ƙarewar kasafin kuskure da za mu girmama a ƙarƙashin matsi gaske?
3. Yaushe ne muka kashe kasafin kuskure mai lafiya da gangan a kan haɗari da aka ƙididdige ƙarshe?
4. SLIs ɗinmu suna auna ainihin ƙwarewar mai amfani ko binciken lafiya na cikin gida masu sauƙi?
5. Me zai kashe mu mu ɗaga SLO ɗinmu da ƙarin "tara" guda, kuma wannan farashi zai cancanta?

## Muhimman Abubuwan Koyo

- **Alamar matakin hidima (SLI)** tana auna ainihin ƙwarewar mai amfani; **maƙasudin matakin hidima (SLO)** shi ne maƙasudinta bisa shaida; **kasafin kuskure** shi ne rashin cikar da aka yarda da shi da za a iya kashewa da gangan.
- **Dogaro 100% yawanci maƙasudi ne da bai dace ba**; kafa SLO ɗinka a kan abin da masu amfani suke lura da shi gaske da abin da kowane ƙarin mataki yake kashewa gaske.
- Ɗauki kasafin kuskure a matsayin **albarkatu da za a iya kashewa da martanin ƙarewa da aka riga aka ƙayyade**, yana kawar da buƙatar sake yin shari'a kan sauri-da-kwanciyar hankali a ƙarƙashin matsi a kowane lokaci.
- Auna SLIs daga **ainihin ƙwarewar mai amfani**, ba kawai binciken lafiya na cikin gida masu sauƙi ba.
- **Bita ka sake duba SLOs lokaci-lokaci**, bisa shaida, domin maƙasudi da ya tsufa yana rasa amfaninsa yayin da tsarin da masu amfani suke canzawa.

## Majiyoyi da Ƙarin Karatu

- *Site Reliability Engineering: How Google Runs Production Systems*, na Betsy Beyer, Chris Jones, Jennifer Petoff, da Niall Richard Murphy, masu gyara (rubutun tushe da yake ayyana SLIs, SLOs, da kasafin kuskure).
- *The Site Reliability Workbook*, na Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, da Stephen Thorne, masu gyara (jagora mai amfani kan aiwatar da SLOs da kasafin kuskure).
- *Implementing Service Level Objectives*, na Alex Hidalgo (cikakken jagora, mai mai da hankali kan masu aiki don ƙira da aiwatar da SLOs).
- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (alaƙar ayyukan dogaro da aikin isarwa).
