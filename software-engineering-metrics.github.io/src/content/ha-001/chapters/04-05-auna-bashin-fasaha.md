# 4.5 Auna bashin fasaha

## Bayani da Dalili

**[Bashin fasaha (technical debt)](https://en.wikipedia.org/wiki/Technical_debt)**, kwatanci da Ward Cunningham ya ƙirƙira, yana bayyana tarin farashin gajerun hanyoyi na baya, shawarwari na gaggawa da suka sa an jigilar wani abu da wuri amma suka bar lambar ta fi wuyar canzawa daga baya, kamar yadda bashin kuɗi yake bari ka kashe yanzu a kan farashin riba daga baya. Kowace lamba tana ɗauke da
ɗan bashin fasaha, kuma wannan ba kasawa ba ne ta atomatik; ainihin ƙimar kwatancin ita ce yana tsara bashi a matsayin musaya da za a iya sarrafawa maimakon ko dai sirrin kunya ko nauyi na dindindin wanda ba za a iya kauce masa ba. Wannan batu yana game da sa wannan musaya ta bayyana kuma ta zama mai sarrafawa ta auna, maimakon barin ta a matsayin damuwa maras tabbas, da ake jinkirtawa kullum da kowane injiniya yake ji amma ba wanda zai iya yin aiki a kai da shaida.

Batutuwan da suka riga wannan, sarƙaƙiya (4.1), coverage (4.2), churn da hotspot (4.3), da nazarin tsaye (4.4), kowanne yana bayyana fuska ɗaya na bashin fasaha. Aikin wannan batu haɗawa ne: mayar da waɗannan sigina daban, tare da abubuwan da ba sa fitowa a kowane bincike ta atomatik (gajeriyar hanya ta tsari da ba a rubuta ba, ƙaura da aka jinkirta da gangan),
zuwa jerin guda, da aka fifita, da ake gani da yake gasa da adalci don jari da aikin fasali, maimakon rasa wannan gasa ta atomatik kawai domin ba shi da ma'auni a haɗe kuma babu mai ba da shawara a taron shiri.

Ga manyan tawagogi, bashin fasaha da ba a sarrafa ba yana taruwa ta hanyar da take da haɗari gaske kuma mai sauƙin raina: kowace sabuwar gajeriyar hanya tana sa canjin da ke biye da shi ya ɗan fi wuya, wanda yake haifar da matsin ƙarin gajerun hanyoyi, wanda yake ƙara taruwa. Ƙungiyoyin babban kamfani da gwamnati da suke kula da tsarin tsawon shekaru da yawa suna fallasa musamman ga wannan tasirin taruwa,
kuma babbar shawarar wannan batu, jerin bashi da ake gani, da aka ƙididdige, da aka fifita, ita ce hanyar da take bari ƙungiya ta sarrafa musayar da gangan maimakon zamewa cikin rikici.

## Muhimman Ƙa'idoji

- **Bashin fasaha kwatanci ne na da gangan don musaya da za a iya sarrafawa, ba sirrin kunya ba.** Wani bashi, da aka ɗauka da sani, shawarar kasuwanci ce mai ma'ana.
- **Bashin da ba a auna ba yana rasa gasar fifiko da aikin fasali ta atomatik,** ba domin yana da ƙarancin muhimmanci ba, amma domin ba shi da mai ba da shawara da ake gani.
- **Ƙididdige bashi cikin sharuddan da masu yanke shawara za su iya auna: farashin gyara da farashin ɗauka.** Da'awar maras tabbas ta "lambar tana ruɗe" da wuya ta yi gasa da kyau da buƙatar fasali ta zahiri.
- **Bashi yana taruwa.** Kowace sabuwar gajeriyar hanya tana sa canje-canje na gaba su ɗan yi wuya, kuma wannan tasirin yana ƙara sauri idan ba a sarrafa shi ba.
- **Ba duk bashi ba ne ya kamata a biya.** Wani ya cancanci ɗauka har abada idan farashin gyara ya wuce farashin rayuwa da shi.

## Shawarwari

### Gina jerin bashin fasaha guda, da ake gani

Haɗa sigina daga batutuwan wannan sashe na farko, bambance-bambancen sarƙaƙiya, wuraren da ba su da ƙimar kashe mutants, hotspot, binciken nazarin tsaye da ba a warware ba, tare da abubuwan bashi da ɗan adam kawai zai iya gano su (gajeriyar hanya ta tsari, haɓaka dogaro da aka jinkirta, mafita ta wucin gadi da ba a rubuta ba), zuwa jerin guda da ake gani, da ake bi da irin ladabi da bayyanawa
na jerin fasalinka. Bashin da yake zaune kawai a ƙwaƙwalwar injiniyoyi ɗaiɗai ko a sharhin lamba da aka watsa ba ya wanzuwa don dalilai na fifiko.

### Ƙididdige farashin kowane abin bashi da farashin ɗaukarsa

Ga kowane abu, kimanta lambobi biyu: farashin gyara shi (lokacin injiniya, haɗarin gyaran kansa) da farashin ɗauke shi ba a gyara ba (nawa jinkirin aikin da ke da alaƙa yake sakawa, nawa ƙarin haɗarin lahani yake ɗauke da shi, nawa yake toshe wani aiki). Wannan tsari, da aka aro kai tsaye daga dabarun kwatancin bashin kuɗi kansa, yana ba masu yanke shawara ainihin tushe don kwatantawa
da farashin aikin fasali da ƙimar da ake tsammani, maimakon korafi maras tabbas, wanda ba a ƙididdige ba.

### Fifita ta tasiri, ba shekaru ko mafi ƙarfin mai ba da shawara ba

Jera abubuwan bashi ta haɗin farashin ɗauka da sau nawa ake taɓa lambar da abin ya shafa (bayanan churn na batu 4.3 suna da amfani kai tsaye a nan): abu a kusurwar lamba da da wuya ake canzawa, duk yadda yake da daɗi, ya fi ƙarancin muhimmanci nesa fiye da wanda yake zaune kai tsaye a hanyar ci gaban ku mafi aiki. Ƙi fifita ta wane abu ya daɗe a jerin ko wane injiniya yake ba da shawara
sosai, babu ɗayansu da yake da alaƙa abin dogaro da ainihin tasirin kasuwanci.

### Keɓe ƙarfin gyara da aka kare, da aka tsara

Jerin bashi da dole ne ya yi gasa abu-da-abu da kowace buƙatar fasali a kowane zagayen shiri yakan yi asara a kai-a-kai, domin aikin fasali yawanci yana da mai ba da shawara na kasuwanci mafi bayyana, mafi nan take. Keɓe kaso da aka kare na ƙarfin injiniya, tsari na kowa yana wani wuri tsakanin 10% da 20%, musamman don gyaran bashi, wanda aka yanke tun a farko maimakon
a yi shawarwari sabo kowane sprint, don biyan bashi ya faru a matsayin al'amari na yau da kullum maimakon bayan rikici kawai.

### Karɓi wani bashi a matsayin na dindindin, ka faɗi haka a fili

Ba kowane abu ba ne yake cikin shirin gyara mai aiki. Inda farashin gyara ya wuce farashin ɗauka har abada gaske, musamman ga lamba a cikin tsari mai ɗorewa, da ba a taɓa ba, da za a yi ritaya da shi nan ba da jimawa ba, rubuta wannan shawara a fili ka mayar da abin zuwa rukunin da aka fifita ƙasa da gangan maimakon barin shi ya zauna har abada a jerin mai aiki inda ci gaba da kasancewarsa
yake nuna aikin da ba za a taɓa yi ba.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Babu bin bashi na hukuma | Babu nauyi | Bashi yana rasa gasar fifiko ta atomatik; yana taruwa ba a gani |
| Sanin bashi ba bisa ƙa'ida ba, ad hoc | Ƙarancin nauyi, wani bayyanawa | Ba shi da daidaito; yana dogara da ƙwaƙwalwa da shawarar mutum |
| Jerin bashi na hukuma, da aka ƙididdige | Yana gasa da adalci don jari; yana ba da damar musaya da aka sani | Yana buƙatar kulawa da ladabin ƙididdigewa a ci gaba |
| Ƙarfin gyara da aka kare, da aka keɓe | Yana tabbatar da biyan bashi yana faruwa a kai-a-kai, ba kawai a martani ba | Yana rage ƙarfin da ake da shi don aikin fasali a ɗan gajeren lokaci |

Babban saɓani shi ne **matsin isarwa nan take da kulawa na dogon lokaci**. Aikin fasali kusan koyaushe yana da mai ba da shawara na kasuwanci mafi bayyana, mafi nan take fiye da gyaran bashi, wanda yake haifar da matsin tsari don bashi ya yi asara a kowace shawarar fifiko ɗaya ko da jimlar farashinsa mai girma ne. Warware saɓanin ta cire gyaran bashi daga gasar abu-da-abu gaba ɗaya
ta ƙarfin da aka kare, aka keɓe tun farko, don a yanke musaya da gangan kuma a gaba maimakon a sake yin jayayya a kai, kuma yawanci a yi asara, a kowane zagayen shiri.

## Tambayoyin tattaunawa da tawagarka

1. **Muna da jerin bashin fasaha guda, da ake gani, ko sanin bashi yana zaune galibi a kan injiniyoyi ɗaiɗai?** Idan amsar gaskiya ita ce ta ƙarshe, wannan shi ne babban gibi guda da wannan batu yake ba da shawarar rufewa da farko.

2. **Ga babban abin bashinmu, za mu iya faɗin farashin gyara da farashin ɗaukarsa cikin sharuɗɗan da suka isa a kwatanta da adalci da buƙatar fasali?** Idan ba haka ba, yi wannan ƙididdigewa tare a matsayin atisayen rukuni ta amfani da ainihin abu na yanzu.

3. **Wane kaso na ƙarfin injiniyanmu ke zuwa gyaran bashi a zahiri, kuma an yanke wannan kaso da gangan ko kawai shi ne abin da ya rage bayan an raba aikin fasali?** Duba ainihin sprint ɗinku na kwanan nan ka ƙididdige ainihin lambar maimakon dogara da ji.

4. **Jerin bashinmu an fifita shi ta ainihin tasirin kasuwanci, ko ta abin da aka ɗaga akai-akai ko ya daɗe a can?** Kwatanta fifikonku na yanzu da bayanan churn (batu 4.3) ka ga ko su biyun sun yi daidai.

5. **Waɗanne abubuwan bashi ya kamata mu karɓa a fili a matsayin na dindindin, maimakon barin su su zauna har abada a jerin mai aiki?** Gano aƙalla abu ɗaya na gaske da farashin gyara ya wuce farashin ɗaukarsa gaske ka tattauna mayar da shi zuwa matsayin da aka fifita ƙasa a fili.

6. **Yaya jerin bashinmu ya canza a shekarar da ta wuce, yana girma, yana raguwa, ko yana tsayawa, kuma wannan alkibla tana daidai da hankalinmu?** Bi wannan a tsawon lokaci maimakon duba hoto guda koyaushe; alkibla sau da yawa ta fi bayani fiye da girman cikakke a kowane lokaci.

## Mahangar Ɓangarori

**Sabon kamfani.** Bashi da gangan, da aka sani sau da yawa dabara ce mai ma'ana a wannan mataki: jigilar da sauri don tabbatar da hasashe, da ingantaccen shiri na sake duba takamaiman gajerun hanyoyi idan samfurin ya tabbata, musaya ce ta halal, ba kasawa ba. Haɗarin shi ne rasa bin diddigin wane gajerun hanyoyi ne na da gangan kuma masu juyawa da waɗanne suka zama
nauyi na dindindin, wanda ba a bincika ba yayin da lambar ta girma.

**Ƙaramar sana'a.** Jerin guda mai sauƙi, ko da ba bisa ƙa'ida ba, wanda ya ambaci gajerun hanyoyinku da aka sani da kimanin farashin gyara yawanci ya isa a wannan sikelin. Babban ladabin da ya cancanci ɗauka shi ne sake duba wannan jerin lokaci-lokaci maimakon barinsa ya taru a shiru ya zama ba a gani ta saba.

**Babban kamfani.** Ƙarfin gyara da aka kare, da aka keɓe tun farko shi ne mafi muhimmanci a nan, domin gasar fifiko abu-da-abu tsakanin bashi da aikin fasali tana fifita fasali a dogaro a tawagogi da yawa a lokaci guda ba tare da ma'aunin ƙarfi na tsari ba. Daidaita aikin ƙididdige bashi a duk ƙungiya don a kwatanta abubuwan bashi da adalci a tawagogi don shawarwarin jarin matakin portfolio.

**Gwamnati.** Tsarin da suke daɗewa suna tara bashi tsawon shekaru ko shekaru goma na sauye-sauyen buƙatu a hankali, masu ma'ana ɗaiɗai, sau da yawa ba tare da wani bin bashi na hukuma ba har sai rikici ya tilasta batun. Jerin bashi da ake gani, wanda aka ƙididdige kayan aiki ne mai shawo kai gaske don tabbatar da kasafin sabuntawa ga hukumomin sa ido, domin yana mayar da da'awar maras tabbas ta "tsarin ya tsufa" zuwa takamaiman shari'a, da aka ƙididdige farashinta don jari.

## Misalai

**Babban kamfani.** Dandalin lissafin kuɗi na wani kamfanin sadarwa ya tara fiye da shekaru goma na bashin fasaha da aka yarda da shi ba bisa ƙa'ida ba amma ba a taɓa bin sa a hukumance ba, da injiniyoyi suna ambaton "injin lissafin kuɗi ya ruɗe" a bitar tawaga ba tare da bin diddigi ba. Sabon darektan injiniya ya buƙaci kowace tawaga ta gina jerin bashi da aka ƙididdige, tana kimanta farashin gyara da farashin ɗauka ga kowane abu,
kuma ya keɓe kaso na 15% na ƙarfin injiniya ga gyaran bashi daga wannan lokaci. Cikin shekara guda, manyan abubuwa biyar mafi girman farashin ɗauka, da suke wakiltar ƙaramin kaso na duk jerin ta ƙidaya, an warware su, kuma ƙimar gazawar canji (batu 2.10) ga tura aiki da suka shafi lissafin kuɗi ta inganta a bayyane, tana nuna tasirin rashin daidaito na nufin abubuwa mafi girman farashin ɗauka da farko maimakon bi ta jerin ba bisa ƙa'ida ba.

**Gwamnati.** Tsarin sarrafa bayanai na tsakiya na hukumar kididdiga ta ƙasa, wanda aka gina fiye da shekaru ashirin da suka wuce, bai taɓa samun kimanta bashi na hukuma ba duk da amincewar ba bisa ƙa'ida ba ta ma'aikata cewa manyan sassa suna da rauni kuma ba a fahimce su da kyau ba. Kimanta bashi da aka tsara, da ya haɗa binciken nazarin tsaye, bayanan hotspot, da tattaunawa da injiniyoyin da suka rage kaɗan da suka fahimci mafi tsoffin sassan, ya samar da jerin da aka ƙididdige, da aka fifita da ya tallafa kai tsaye ga buƙatar kasafin sabuntawa na shekaru da yawa.
Muhimmi ne, kimanta ya kuma gano da gangan wasu sassan tsoho masu ɗorewa, da ba a taɓa su da wuya ba a matsayin masu ma'ana a bar su ba tare da canji ba, yana kauce wa sake rubuta tsarin gaba ɗaya mai faɗi da tsada da ba lallai ba, a madadin jari da aka nufa a takamaiman wuraren da bayanan suka nuna suna da mafi girman farashin ci gaba.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar sarrafa bashin fasaha da gangan ita ce kauce wa farashin da yake taruwa: kowace gajeriyar hanya da ba a magance ba tana sa canje-canje na gaba su ɗan yi wuya, kuma wannan tasirin yana ƙara sauri ba tare da shiga tsakani ba, a ƙarshe yana samar da lamba mai rauni har ma da canje-canje masu sauƙi sun zama a hankali da haɗari. Misalin kamfanin sadarwa na sama yana nuna ribar a zahiri:
nufin ƙaramin adadin abubuwa mafi girman farashin ɗauka ya samar da ingantawar isarwa da inganci mai aunuwa, wadda ta fi girma fiye da ƙaramin kaso na duk jerin da waɗannan abubuwan suke wakilta.

Cikakken farashin mallaka shi ne ƙarfin da aka kare da aka keɓe ga gyara, yawanci 10% zuwa 20% na lokacin injiniya, farashi na gaske, mai bayyana da yake gasa da saurin fasali a ɗan gajeren lokaci. Wannan farashi ya cancanci biya domin madadinsa, bashi da ba a sarrafa ba, mai taruwa, a ƙarshe yana kashe nesa fiye da haka a isarwa mai jinkiri da ƙimar lahani mai girma a duk lambar, ba kawai takamaiman abubuwan da aka bari ba a magance su ba.

## Mummunan Halaye da Tarkuna

- **Babu jerin bashi da ake gani, da aka bi:** bashi yana rasa gasar fifiko ta atomatik kuma yana taruwa ba a gani.
- **Da'awar bashi maras tabbas, wadda ba a ƙididdige ba:** da wuya ta yi gasa da kyau da buƙatun fasali na zahiri, da aka ƙididdige a shiri.
- **Fifita bashi ta shekaru ko ƙarfin shawara maimakon tasiri:** yana karkatar da iyakantaccen ƙarfin gyara.
- **Babu ƙarfin da aka kare don gyara:** biyan bashi yana faruwa a martani kawai, bayan rikici, maimakon a matsayin al'ada ta yau da kullum, da gangan.
- **Ɗaukar duk bashi a matsayin daidai da cancantar gyara:** yana ɓata ƙoƙari a abubuwa masu ƙarancin tasiri yayin da abubuwa masu babban farashin ɗauka suke ba a magance su ba.
- **Barin bashi ya zauna har abada a jerin mai aiki ba tare da yanke shawara cewa na dindindin ba ne:** yana nuna aikin da ba za a taɓa yi ba kuma yana ɓata fifiko na gaske.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ana tattauna bashin fasaha ba bisa ƙa'ida ba, babu jerin da aka bi kuma babu ƙididdigewa; yana asara a kai-a-kai ga aikin fasali.
- **Mataki na 2, Haɓakawa:** Wasu tawagogi suna bin bashi ba bisa ƙa'ida ba, amma babu ƙididdigewa mai daidaito, bayyanawa tsakanin tawagogi, ko ƙarfin gyara da aka kare.
- **Mataki na 3, Daidaitawa:** Jerin bashi da ake gani, da aka ƙididdige yana wanzuwa a duk ƙungiya, da ƙarfin gyara da aka kare da aka keɓe da daidaito.
- **Mataki na 4, Gudanarwa:** Ana fifita abubuwan bashi ta tasirin da aka auna (farashin ɗauka tare da churn), kuma ana rubuta bashin da aka karɓa a matsayin na dindindin a fili maimakon barinsa maras tabbas.
- **Mataki na 5, Tsarawa:** Ƙungiyar za ta iya nuna takamaiman ingantawar isarwa ko inganci da aka danganta ga gyaran bashi da aka nufa, kuma sarrafa bashi shigarwa ce ta yau da kullum, abin amincewa ga shawarwarin jarin injiniya tare da aikin fasali.

## Ra'ayoyin tattaunawa

1. Menene abin bashinmu mafi girman farashin ɗauka yanzu, kuma za mu iya ƙididdige shi?
2. Wane kaso na ƙarfinmu ke zuwa gyaran bashi a yau a zahiri?
3. Wane abin bashi ya kamata mu karɓa a fili a matsayin na dindindin maimakon barinsa maras tabbas a jerinmu?
4. Jerin bashinmu ya girma, ya ragu, ko ya tsaya a shekarar da ta wuce?
5. Menene kimanta bashi da aka ƙididdige zai bayyana da sanin ba bisa ƙa'ida ba na yanzu yake rasawa?

## Muhimman Abubuwan Koyo

- Bashin fasaha **musaya ce da za a iya sarrafawa, ba sirrin kunya ba**; ƙididdige shi maimakon barinsa a matsayin damuwa maras tabbas, da ake jinkirtawa kullum.
- **Ƙididdige farashin gyara da farashin ɗauka** ga kowane abu don ya yi gasa da adalci da aikin fasali.
- **Fifita ta tasiri** (farashin ɗauka tare da churn), ba ta shekaru ko ƙarfin shawara ba.
- Keɓe **ƙarfin gyara da aka kare, da aka tsara**, tun a farko, domin bashi yana asara a gasar abu-da-abu da aikin fasali in ba haka ba.
- **Karɓi wani bashi a fili a matsayin na dindindin** inda farashin gyara ya wuce farashin ɗauka, maimakon barinsa maras tabbas a jerin mai aiki.

## Majiyoyi da Ƙarin Karatu

- Cunningham, Ward, "The WyCash Portfolio Management System" (rahoton ƙwarewa na OOPSLA, 1992): asalin kwatancin bashin fasaha.
- *Managing Technical Debt: Reducing Friction in Software Development*, na Philippe Kruchten, Robert Nord, da Ipek Ozkaya (cikakken bayani kan aunawa da sarrafa bashin fasaha).
- *Refactoring: Improving the Design of Existing Code*, na Martin Fowler (dabarun gyara da jerin bashi a ƙarshe yake dogara da su).
- *Your Code as a Crime Scene*, na Adam Tornhill (nazarin hotspot a matsayin shigarwa ga fifikon bashi, batu 4.3).
