# 2.1 Flow Framework

## Bayani da Dalili

**Flow Framework** samfurin gudanarwa da tsari ne da Mik Kersten ya ƙirƙira ya buga a littafinsa na 2018
*Project to Product*. Yana nan don amsa tambayar da ma'aunan bututu kaɗai ba za su iya amsawa ba: ba
kawai yaya sauri da lafiya lamba take motsawa daga commit zuwa production ba, amma wace irin daraja ce
take motsawa ta bututun gaba ɗaya, kuma shin wannan haɗin yana nuna ainihin dabarun kasuwanci. Tsarin yana
ɗaukar isar da manhaja a matsayin **[value stream](https://en.wikipedia.org/wiki/Value_stream)**, jerin
ayyuka daga farko zuwa ƙarshe da suke mayar da ra'ayi zuwa darajar da abokin ciniki yake samu, yana aro
kai tsaye daga al'adar zanen value stream ta masana'antar lean.

Littafin nan yana amfani da Flow Framework a matsayin tsarin shiryawa na Sashe na 2. Batu 2.2 yana
gabatar da flow items huɗunsa, batutuwa 2.3 da 2.4 suna gabatar da ma'aunan gudanarsa biyar, batu 2.8
yana bin waɗannan ma'aunai zuwa asalinsu a zanen value stream na Lean na gargajiya, kuma batu 2.10 yana
rufe ma'aunan DORA a matsayin tsarin tunani mafi ƙunci mai mai da hankali kan bututu da wannan sashe
ba ya jagoranta da shi ba. Wannan zaɓi ne da gangan, ba raina binciken DORA ba. DORA tana auna
throughput da kwanciyar hankalin tsari da tsanani na ƙididdiga na gaske, amma ba ta da magana a kan
tambayar da shugaban kasuwanci ya fi damuwa da ita: daga cikin duk abin da ƙungiyar injiniya ta jigila
wannan rubu'i, nawa sabuwar daraja ce ta abokin ciniki, kuma nawa aka cinye a ɓoye wajen gyara lahani,
sarrafa haɗari, ko biyan bashi. Flow Framework yana nan musamman don sa wannan haɗin ya zama a bayyane.

Ga manyan tawagogi, wannan bambanci ba na ilimi kawai ba ne. Ƙungiyar dandali da take gudanar da
value streams da yawa za ta iya samun lambobin DORA masu kyau ƙwarai, turawa cikin sauri, akai-akai,
kwanciyar hankali, alhali ainihin fitar da samfurinta ya karkata a ɓoye zuwa aikin kulawa kusan tsantsa,
tsarin da allon bayanai da yake auna injiniyoyin bututu kawai ba zai iya gani ba. Ƙungiyoyin babban kamfani
da gwamnati, waɗanda dole su tabbatar da jarin injiniya ga masu ruwa da tsaki da suke tunani da kalmomin
kasuwanci, ba kalmomin bututu ba, suna buƙatar ƙamus da yake haɗa ayyukan isarwa da manufar dabaru. Wannan
shi ne abin da wannan tsarin yake bayarwa.

## Muhimman Ƙa'idoji

- **Value stream ne naúrar aunawa, ba tawaga ko bututu ba.** Yana miƙewa daga buƙatar abokin ciniki ko
  kasuwanci zuwa sakamakon da aka isar, yana ketare duk iyakokin tawaga da aikin yake ketarewa gaske.
- **Flow items suna sa "me" ya bayyana, ba kawai "yaya sauri" ba.** Rukunan batu 2.2 huɗu, fasalulluka,
  lahani, haɗari, da bashi, suna mayar da shawarar fifiko ta ɓoye zuwa wadda a fili ake iya aunawa.
- **Rabon ƙarfi a tsakanin flow items jimlar sifili ce.** Ƙarin ƙarfi da aka kashe a kan nau'in item guda
  yana nufin ƙarancin ƙarfi ga sauran; tsarin yana sa wannan musayar ta bayyana maimakon barin ta a ɓoye.
- **Ma'aunan gudana biyar suna amsa tambayoyin kasuwanci, ba na injiniya kawai ba.** An tsara su don a
  gabatar da su ga mai ruwa da tsaki mara fasaha, ba a ajiye su a cikin tawagar injiniya ba.
- **Gudanar da value stream ya kamata ya zama mai ci gaba, ba aikin zane na lokaci guda ba.** Zanen value
  stream na tsaye yana tsufa; an gina tsarin don a sa masa na'ura daga kayan aikin da tawagogi suke amfani
  da su tuni.

## Shawarwari

### Zana value stream ɗinka kafin ka sa na'ura a kan komai

Kafin ɗaukar kowane ma'aunin gudana, bi ainihin hanyar da aiki yake ɗauka daga gano buƙatar kasuwanci zuwa
abokin ciniki ya karɓi daraja, kana ambaton kowane mataki da kowane miƙa mulki tsakanin tawagogi. Wannan
aikin [zanen value stream](https://en.wikipedia.org/wiki/Value_stream_mapping) ne na gargajiya, an dace
da shi daga masana'antar lean, kuma tsallake shi shi ne dalili mafi yawa da ɗaukar Flow Framework yake
samar da lambobin da ba wanda yake amincewa da su: ma'aunan da aka ƙididdige a kan tsari da ba a bincika
ba, wanda aka fahimta ba bisa ƙa'ida ba, da wuya su dace da abin da yake faruwa gaske.

### Haɗa ma'aunan gudana da kayan aikin da tawagoginka suke amfani da su tuni

An gina Flow Framework don gudanar da value stream mai ci gaba, ta atomatik, ba aikin zane na hannu na
lokaci-lokaci ba. Haɗa bin flow-item kai tsaye cikin kayan aikin da aiki yake gudana ta cikinsu, Jira,
Azure DevOps, GitHub, maimakon gina tsarin bin da ke layi daya da tawagogi za su sabunta da hannu. Yanayin
flow item ya kamata ya sabunta kansa yayin da tikitin ko pull request da yake ƙasa yake motsawa, ladabin
na'ura-a-kan-rahoton-kai da batu 1.5 yake shawartawa ga kowane ma'auni a littafin nan.

### Gabatar da flow distribution ga masu ruwa da tsaki na kasuwanci kai tsaye, ba shugabannin injiniya kawai ba

Babbar damar da ake rasawa ita ce ɗaukar wannan tsarin a matsayin kayan aikin injiniya na cikin gida.
Flow distribution, kashin aikin da yake zuwa fasalulluka da lahani, haɗari, da bashi (batu 2.3), an tsara
shi musamman don zama tattaunawa da kake yi da shugabannin samfuri da kasuwanci, domin yana sa shawarar
fifiko ta ɓoye, nawa ƙarfi ke zuwa sabuwar daraja da kiyaye abubuwa suna tafiya, ta zama a bayyane kuma
mai yiwuwa a tattauna maimakon a ɗauka.

### Ɗauki flow items huɗu a matsayin ainihin rarrabuwa, ba al'ada kawai ba

Buƙaci kowane naúrar aiki a rarraba zuwa nau'in flow item guda ɗaya daga huɗun a shigarwa, ba daga baya ba.
Rarrabawar da aka yi bayan faruwar abu, ko aka yi ta da sako-sako domin "yana kusan fasali ne," tana
zaizaye darajar rarrabuwar gaba ɗaya, domin ma'anar ita ce rajista ta gaskiya, mai daidaito, na inda
ƙarfi ya tafi gaske.

### Sake duba zanen value stream ɗinka lokacin da ƙungiya ta canza, ba bisa jadawali tsayayye ba

Zanen value stream yana tsufa da zarar iyakokin tawaga, kayan aiki, ko samfurin kansa ya canza sosai, ba
bisa tsarin shekara-shekara na son rai ba. Ɗauki sake tsarawa, babbar ƙaurar kayan aiki, ko babban canjin
alƙibla na samfuri a matsayin dalilin sake bin value stream, domin ma'aunin gudana da aka ƙididdige a kan
tsohon zane yana auna abin da ba daidai ba a ɓoye.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Ma'aunan bututu kaɗai (DORA, batu 2.10) | Mai sauƙi, an tabbatar da shi sosai, mai araha a sa masa na'ura daga bayanan CI/CD da ake da su | Ba ya magana a kan wace irin daraja ake isarwa |
| Ɗaukar cikakken Flow Framework | Yana haɗa isarwa da dabarun kasuwanci; yana sa haɗin daraja ya bayyana kuma mai yiwuwa a tattauna | Yana buƙatar zanen value stream na gaskiya da ladabin rarraba flow-item mai daidaito |
| Zanen value stream na tsaye, lokaci guda | Mai araha, da sauri a gudanar a matsayin taron bita | Yana tsufa da sauri; yana samar da hoto, ba ma'aunin mai rai ba |
| Gudanar da value stream mai ci gaba, da aka haɗa da kayan aiki | Bayanai masu rai, koyaushe na yanzu; yana girma a faɗin value streams da yawa | Yana buƙatar aikin haɗa kayan aiki na gaske tun farko |

Babban saɓani shi ne **fahimtar kasuwanci da ƙoƙarin sa na'ura**. Ma'aunan bututu suna da araha domin
bututun yana samar da bayanan tuni; ma'aunan value stream suna buƙatar zane na gaskiya na dukkan tsarin da
ladabin rarrabawa a lokacin shigarwa da ma'aunan bututu ba su taɓa buƙata ba. Warware saɓanin ta farawa da
value stream guda, ba duk ƙungiya a lokaci guda ba, ka zana shi yadda ya kamata, sannan kawai ka haɗa bin
flow-item cikin kayan aikin da ake da su, maimakon ƙoƙarin fitarwa kwatsam a duk tawagogi a lokaci guda.

## Tambayoyin tattaunawa da tawagarka

1. **Za mu iya zana ainihin zanen value stream na babban samfurinmu yanzu, ko za mu yi hasashe a kan
   wasu daga miƙa mulkin?** Yawancin ƙungiyoyi ba su taɓa bin wannan hanya daga farko zuwa ƙarshe ba. Gwada
   aikin da gaskiya ka lura da kowane wuri da rukunin ya saɓa a kan abin da yake faruwa gaske, domin wannan
   saɓani shi kansa bincike ne.

2. **Idan muka rarraba duk abin da tawagarmu ta jigila rubu'in da ya wuce zuwa fasalulluka, lahani,
   haɗari, da bashi, sakamakon zai ba shugabannin samfurinmu mamaki?** Yawancin tawagogi ba su taɓa yin
   wannan raba a fili ba, kuma amsar sau da yawa tana bayyana nauyin kulawa ko matsalar bashi da a baya ba a
   gani cikin ƙidayar "story points da aka isar" mai sauƙi.

3. **Muna da hanya ta gaske, wadda aka haɗa da kayan aiki, don bin flow items, ko wannan zai buƙaci wani ya
   rarraba aiki ya sake rarrabawa da hannu?** Tsarin hannu yana lalacewa da sauri a ƙarƙashin ainihin nauyin
   aiki; wanda aka haɗa da kayan aiki ba ya. Tantance da gaskiya wanne za ku iya ci gaba da shi gaske.

4. **Yaushe zanen value stream ɗinmu ya canza na ƙarshe, kuma mun sabunta ma'aunanmu don nuna haka?**
   Sake tsarawa da ƙaurar kayan aiki suna lalata zanen value stream a ɓoye, kuma ƙungiyoyi kaɗan ne suke
   tunawa su sake duba shi lokacin da hakan ya faru.

5. **Ana taɓa gabatar da ma'aunan gudananmu kai tsaye ga masu ruwa da tsaki na kasuwanci ko samfuri, ko suna
   zama cikin injiniya?** Babbar fa'idar tsarin a kan ma'aunan bututu kaɗai ita ce wannan tattaunawa daidai,
   kuma tsallake ta yana rasa mafi yawan darajar tsarin.

6. **Me zai ɗauka wani ya yaudari rarraba flow-item ɗinmu ba tare da yin wani abu na rashin gaskiya a
   takarda ba?** Bi yadda tawaga a ƙarƙashin matsin isarwa za ta iya sake wa aikin bashi ko haɗari suna a
   ɓoye a matsayin fasalulluka don ta yi kama da mai amfani, ka tattauna ko za ku lura yau.

## Mahangar Ɓangarori

**Sabon kamfani.** Cikakken zanen value stream yawanci ya wuce kima ga tawaga ta mutane biyar da kowa ya
riga ya san duka tsarin da zuciya. Al'ada mai amfani a wannan sikelin ita ce kawai faɗin nau'ukan flow item
huɗu da babbar murya a tattaunawar tsarawa, don aikin bashi da haɗari kada ya ɓace a ɓoye daga gani da zarar
wa'adin fasali ya matso.

**Ƙaramar sana'a.** Karɓi rarraba flow-item cikin duk kayan bin mai sauƙi da kake amfani da su tuni, ginshiƙi
mai suna ko filin da aka keɓance, maimakon kowane samfurin gudanar da value stream na musamman. Ladabin
rarrabawa mai daidaito yana da muhimmanci fiye da ƙwarewar kayan aikin da yake bayansa.

**Babban kamfani.** Nan ne tsarin yake cancanta, domin babbar ƙungiya da take gudanar da value streams da
yawa a layukan samfuri da yawa ba ta da wata hanya ta dogaro ta ganin, a wuri guda, yadda ake raba ƙarfin
injiniya a tsakanin fasalulluka, lahani, haɗari, da bashi. Saka jari a haɗa kayan aiki; madadin na hannu ba
ya tsira da haɗuwa da sikelin gaske.

**Gwamnati.** Flow distribution yana ba ƙungiyar injiniya ta ɓangaren gwamnati amsa da za a iya karewa,
mai fahimtar kasuwanci, ga "me ya sa ba a jigilar sabbin ayyuka da yawa," lokacin da amsar gaskiya ita ce
kaso mai girma na ƙarfi yana zuwa gyaran tsaro ko bashin tsofaffi. Sa wannan musaya ta bayyana a fili, maimakon
ɗaukar matsin shiru, sau da yawa shi ne abu mafi amfani guda da wannan tsarin yake ba wa shugaban fasaha na
gwamnati.

## Misalai

**Babban kamfani.** Wata babbar ƙungiyar dandalin da'awar kamfanin inshora ta gaskata tana jigilar sabbin
fasalulluka musamman, bisa rahotannin sprint velocity ɗinta. Aikin zanen value stream na farko da rarraba
flow-item ya bayyana cewa aikin bashi da haɗari, yawancinsa bashin fasaha da ba a rubuta ba daga tsarin tsakiya
mai shekaru goma, ya cinye kusan rabin jimlar ƙarfin injiniya, gaskiyar da babu wani rahoto da ya bayyana a
baya domin wannan aikin kullum yana cikin "ayyukan injiniya" na gama gari. Gabatar da wannan raba ga kwamitin
zartarwa ya sami kasafin rage bashi na musamman a karon farko a tarihin dandalin, maimakon aikin bashi ya
ci gaba da gasa a shiru da kowace buƙatar fasali.

**Gwamnati.** Sashen ayyukan dijital na hukumar haraji ta ƙasa ya yi amfani da zanen value stream don gano
dalilin da wani babban fasali na ɗan ƙasa ya zauna "ana aiki" fiye da shekara duk da kammala sprint a
tsayayye. Zanen ya bayyana value stream ya miƙe a tawagogi biyar daban da miƙa mulki uku da zanen ƙungiyar bai
nuna ba, kuma rarraba flow-item ya nuna ainihin lokacin injiniya na fasalin ƙaramin ɓangare ne na jimlar flow
time ɗinsa, sauran jinkirin miƙa mulki ne tsakanin tawagogi da ma'aunan kowace tawaga ba su iya gani ba. Sashen
ya sake tsara kansa kewaye da value stream maimakon zanen ƙungiya ga wannan layin samfurin, ya rage flow time sosai
cikin rubu'i biyu.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar ɗaukar Flow Framework ita ce amsa da za a iya karewa, mai fahimtar kasuwanci, ga tambayar da ma'aunan
bututu ba za su iya amsawa ba: shin an raba ƙarfin injiniya yadda shugabanni suka gaskata. Misalin inshora na sama,
yana bayyana kusan rabin ƙarfi yana zuwa aikin bashi da ba a gani a baya, tsari ne na kowa da zarar ƙungiya ta
rarraba aikinta da gaskiya, kuma wannan ganuwa sau da yawa tana buɗe jarin da buƙatar "muna buƙatar ƙarin lokaci
don bashin fasaha" maras tabbas ba za ta taɓa buɗewa ba.

Cikakken farashin mallaka yana tattarewa a wurare biyu: aikin zanen value stream na farko, wanda yake ɗaukar lokacin
jagoranci na gaske don yin shi da gaskiya, da haɗa kayan aiki da ake buƙata don kiyaye bayanan flow-item na yanzu ba
tare da kulawa ta hannu ba. Duka farashin biyu na lokaci guda ne ko ƙaramin kulawa da zarar an yi su da kyau, wanda
ke sa tsarin ya fi araha a ci gaba da shi fiye da ɗaukarsa.

## Mummunan Halaye da Tarkuna

- **Ɗaukar zanen value stream a matsayin taron bita na lokaci guda, ba a sake dubawa ba:** zanen yana tsufa
  da zarar ƙungiya ta canza, kuma ma'aunin da aka ƙididdige a kan tsohon zane yana auna abin da ba daidai ba.
- **Gina tsarin bin flow-item na hannu a layi daya:** yana lalacewa da sauri a ƙarƙashin ainihin nauyin aiki;
  haɗa cikin kayan aikin da ake da su maimakon haka.
- **Rarraba flow items daga baya maimakon a shigarwa:** hanyar yaudara da take tsakiyar wannan batu. A ƙarƙashin
  matsin isarwa, tawaga za ta iya sake wa aikin bashi ko haɗari suna a ɓoye a matsayin fasalulluka bayan faruwa don
  ta yi kama da mai amfani ga masu ruwa da tsaki da suke ganin jadawalin flow distribution kawai, ba tare da kowa
  ya yanke shawarar yin haka a fili ba. Shingen kariya shi ne buƙatar rarrabawa a shigarwa, kafin sakamako ya
  bayyana, da binciken samfurin abubuwan da aka rarraba lokaci-lokaci a kan abin da canjin ƙasa ya yi gaske, ladabin
  bincike iri ɗaya da batu 1.2 yake nema ga kowane ma'auni a littafin nan.
- **Ajiye ma'aunan gudana a cikin injiniya kawai:** yana rasa babbar fa'idar tsarin, ƙamus da ake rabawa da
  masu ruwa da tsaki na kasuwanci.
- **Zana zanen ƙungiya maimakon ainihin value stream:** yana ɓoye miƙa mulkin tsakanin tawagogi da sau da yawa
  su ne babban tushen jinkiri.
- **Ɗaukar tsarin a duk ƙungiya kafin tabbatar da shi a value stream guda:** yana haɗarin babban jari a
  ma'aunan da ba wanda yake amincewa da su domin ba a taɓa tabbatar da daidaiton zanen ƙasa ba.

## Matakan Balaga

- **Mataki na 1, Farawa:** Babu zanen value stream; ana bin aiki a matsayin tikiti na gama gari ba tare da
  rarraba flow-item ba.
- **Mataki na 2, Haɓakawa:** An zana value stream guda kuma ana rarraba flow items ba bisa ƙa'ida ba, amma bin
  yana na hannu kuma ba a amfani da shi da daidaito.
- **Mataki na 3, Daidaitawa:** An haɗa rarraba flow-item cikin kayan aikin da ake da su kuma ana amfani da shi da
  daidaito a shigarwa a manyan value streams.
- **Mataki na 4, Gudanarwa:** Ana bitar flow distribution akai-akai tare da masu ruwa da tsaki na kasuwanci, kuma
  ana ci gaba da sabunta zanen value stream yayin da ƙungiya take canzawa.
- **Mataki na 5, Tsarawa:** Ƙungiyar tana raba jarin injiniya da gangan a tsakanin value streams ta amfani da bayanan
  gudana, kuma za ta iya nuna takamaiman shawarwarin dabaru, kasafin rage bashi, sake tsara tawaga, da aka yanke
  saboda tsarin ya sa musayar da a baya ba a gani ta bayyana.

## Ra'ayoyin tattaunawa

1. Za mu iya zana ainihin zanen value stream na babban samfurinmu yau, ba tare da hasashe ba?
2. Kashi nawa na ƙarfin rubu'in da ya wuce rarraba flow-item ta gaskiya za ta bayyana ya tafi bashi da haɗari, a kan fasalulluka?
3. Ma'aunan gudananmu a yanzu suna kaiwa masu ruwa da tsaki na kasuwanci, ko suna zama cikin injiniya?
4. Mene ne babban miƙa mulkin tsakanin tawagogi a value stream ɗinmu da zanen ƙungiyarmu bai nuna ba?

## Muhimman Abubuwan Koyo

- **Flow Framework**, daga *Project to Product* na Mik Kersten, yana auna wace irin daraja take motsawa ta
  bututun isarwa, ba kawai yadda bututun kansa yake gudana da sauri ba.
- **Value stream**, ba tawaga ko bututu ba, shi ne naúrar aunawar tsarin, kuma zana shi da gaskiya yana gaban sa
  na'ura a kan komai.
- **Rarraba flow-item a shigarwa, ba bayan faruwa ba,** shi ne shingen kariya ga hanyar yaudarar wannan batu ta
  tsakiya: sake wa aikin bashi ko haɗari suna a ɓoye a matsayin fasalulluka don a yi kama da mai amfani.
- **Haɗa ma'aunan gudana da kayan aikin da ake da su**, Jira, Azure DevOps, GitHub, maimakon tsarin bin hannu a
  layi daya da ba zai tsira da ainihin nauyin aiki ba.
- Gabatar da bayanan gudana **kai tsaye ga masu ruwa da tsaki na kasuwanci**; wannan tattaunawa, ba allon bayanai
  na injiniya na cikin gida ba, ita ce babbar fa'idar tsarin a kan ma'aunan bututu kaɗai.

## Majiyoyi da Ƙarin Karatu

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow
  Framework*. IT Revolution Press, 2018.
- Rother, Mike, da John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean
  Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, da George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, da John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
