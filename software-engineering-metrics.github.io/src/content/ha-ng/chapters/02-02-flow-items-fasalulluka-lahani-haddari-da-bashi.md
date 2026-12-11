# 2.2 Flow items: fasalulluka, lahani, haɗari, da bashi

## Bayani da Dalili

**Flow item** shi ne naúrar aiki ta Flow Framework, kuma kowane flow item yana cikin nau'i guda daidai na
huɗu: **fasalulluka**, sabuwar daraja ta kasuwanci ko iyawa da aka isar wa abokin ciniki; **lahani**, gyare-
gyaren inganci ga kwari da masu amfani ko gwaji suka gano; **haɗari**, aikin tsaro, bin ƙa'ida, sirri, da
gudanarwa da yake kare kasuwanci; da **bashi**, [bashin fasaha](https://en.wikipedia.org/wiki/Technical_debt),
ingantaccen gine-gine, da aikin kayayyakin more rayuwa da yake ba da damar sauri a gaba. Batu 2.1 ya
gabatar da tsarin da waɗannan rukunai huɗu suke ciki; wannan batu yana zurfafa a kan rarrabuwar kanta,
domin rukunan ba su da daraja sai idan tawaga ta rarraba aikinta cikinsu da gaskiya da daidaito.

Muhimmiyar siffar flow items ita ce rabon ƙarfi tsakanin nau'ukan huɗu **wasa ne mai jimlar sifili**: akwai
ƙayyadadden ƙarfin injiniya a kowane lokaci, kuma kowace sa'a da aka kashe a kan fasali sa'a ce da ba a
kashe a kan bashi, haɗari, ko aikin lahani ba. Wannan ba sabuwar gaskiya ba ce game da isar da manhaja,
kowane shugaban injiniya ya san ƙarfi yana da iyaka, amma yawancin ƙungiyoyi ba su da hanyar daidaitacciya,
ta gaskiya, ta ganin ainihin rabon. Sprint velocity tana ƙidaya story points ko da wane nau'i; jerin ayyukan
da aka ƙona yana kama iri ɗaya ko aikin ƙasa sabon tsarin biyan kuɗi ne ko watanni uku na gyaran tsaro mara
daɗin gani. Flow items suna nan musamman don sa wannan raba ɓoyayye ya bayyana.

Ga manyan tawagogi, wannan ganuwa tana canza yanayin tattaunawar albarkatu. Maimakon shugaban injiniya ya yi
hujja mara ƙima cewa "muna buƙatar ƙarin lokaci don bashin fasaha," rarraba flow-item tana samar da ainihin
lamba, bashi ya cinye 30% na ƙarfin rubu'in da ya wuce, da za a iya tattaunawa, karewa, da daidaitawa da
gangan tare da masu ruwa da tsaki na kasuwanci. Ƙungiyoyin babban kamfani da suke gudanar da layukan samfuri
da yawa a lokaci guda da hukumomin gwamnati da suke daidaita sabbin ayyukan da ɗan ƙasa yake gani da haɗarin
tsohon tsari duka suna dogara ga irin wannan musayar da za a iya karewa kuma ta ƙima fiye da ra'ayi na sirri,
na ba bisa ƙa'ida ba cewa "muna kashe lokaci da yawa a kan kulawa."

## Muhimman Ƙa'idoji

- **Kowane flow item yana cikin nau'i guda daidai.** Tilasta rarrabuwa guda, maimakon barin gauraye ko mara
  tabbas, shi ne yake sa rarrabuwar ta dace da rahoton jimla.
- **Rabon yana jimlar sifili, ba ƙari ba.** Ƙarin ƙarfi ga fasalulluka dole ne ya zama ƙarancin ƙarfi ga lahani,
  haɗari, da bashi a lokaci guda.
- **Babu rabo mai lafiya ga kowa.** Samfurin matashi a lokacin girma ya kamata ya karkata zuwa fasalulluka
  da hakkin; tsarin balagaggu da yake ɗauke da haɗarin fasaha na gaske ya kamata ya karkata zuwa aikin bashi da
  haɗari.
- **Ana rage ba da rahoton aikin bashi da haɗari kullum idan ba a yi wannan ladabin ba.** Yana faruwa a
  shiru, an sha shi cikin "ayyukan injiniya" na gama gari, har sai rarraba flow-item ta tilasta shi ya fito.
- **Ingancin rarrabawa yana ƙayyade darajar rarrabuwar gaba ɗaya.** Rarrabuwar da aka yi amfani da ita ba da
  daidaito ba ko aka yaudara bayan faruwa tana samar da lambobin da suke ɓatarwa maimakon sanarwa.

## Shawarwari

### Rarraba kowane item a shigarwa, ta amfani da ma'ana a rubuce ga kowane nau'i

Yarda a kan taƙaitacciyar ma'ana a rubuce ta abin da ya ƙidaya a matsayin fasali, lahani, haɗari, da bashi a
mahallinka takamaimai, ka buƙaci a rarraba kowane sabon aiki bisa wannan ma'ana da zarar ya shiga value
stream, ba bayan an kammala shi ba. Ma'anar da aka yarda a gaba tana jure jarabar rarrabawa daga baya bisa
yadda aiki ya bayyana ya kasance, wanda shi ne ainihin haɗarin yaudarar da wannan batu ya ambata kai tsaye
a ƙasa.

### Ba da rahoton flow distribution a matsayin yanayi, ba hoto guda ba

Rabon lokaci guda yana gaya maka ƙasa da yanayin da yake a lokuta da yawa. Tafiya a tsayayye zuwa nau'in item
guda, fasalulluka suna hawa yayin da bashi yana raguwa a ɓoye rubu'i bayan rubu'i, sigina ce mafi ƙarfi nesa
fiye da lambar kowane lokaci guda, kuma yawanci shi ne tsarin da ya cancanci kai wa masu ruwa da tsaki kafin ya
zama rikici maimakon bayansa.

### Kafa rabon manufa da gangan tare da masu ruwa da tsaki na kasuwanci, ba injiniya kawai ba

Yanke shawara, tare da shugabannin samfuri da kasuwanci, yadda rabo mai lafiya yake kama ga matakin value stream
ɗinku na yanzu, ka sake duba wannan manufa lokaci-lokaci maimakon barin ta ta zame ta asali. Samfurin matashi
na lokacin girma da tsarin balagaggu na lokacin kwanciyar hankali suna da manufofi masu lafiya daban da hakkin,
kuma manufar kanta ya kamata ta zama shawarar kasuwanci da aka tattauna, ba abin da injiniya take yankewa a shiru
ita kaɗai ba.

### Tantance rarraba flow-item da hujja mai zaman kanta

Lokaci-lokaci kwatanta flow distribution ɗinka da ma'aunan da ba sa dogara da rarraba kai: ƙimar lahani da ya
tsere (batu 5.1), auna bashin fasaha (batu 4.5), da ma'aunan sarrafa rauni (batu 6.4). Idan lahani ko raunin
suna hauhawa yayin da kason flow item na "lahani" da "haɗari" yake tsaye ko raguwa, wannan rashin daidaito shi ne
mafi bayyanannen sigina da ke akwai cewa rarrabawa ta zame daga gaskiya.

### Sa ido musamman a kan tsarin masana'antar fasali

Idan flow distribution ya nuna fasalulluka suna ɗaukar kusan dukkan ƙarfi a kai-a-kai, rubu'i bayan rubu'i, yayin
da aikin bashi da haɗari bai taɓa hawa sama da kaso na alama ba, wannan tsari (wani lokaci ana kiransa "masana'antar
fasali") yawanci yana nufin ana hana bashi da haɗari ƙarfi, ba cewa tsarin da gaske ba ya buƙatar kulawa ba. Wannan
tsari yana da daɗi a gajeren lokaci kuma mai tsada a nan gaba, yana bayyana daga ƙarshe a matsayin rikicin inganci ko
tsaro da yake zuwa ba tare da gargaɗi a jadawalin flow-distribution ba, domin tarawar da ke ƙasa ba ta taɓa
bayyana ba.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Babu rarrabuwa ta hukuma (jerin ayyuka na gama gari) | Babu nauyin tsari | Aikin bashi, haɗari, da lahani yana zama ba a gani; wahalar karewa shawarwarin albarkatu |
| Rarraba flow-item nau'i huɗu | Yana sa rabon ƙarfi ya bayyana kuma mai yiwuwa a tattauna da masu ruwa da tsaki | Yana buƙatar ladabin shigarwa da ma'ana a rubuce da aka yarda ga kowane nau'i |
| Rarrabuwa mai ƙanƙanta (nau'ukan ƙasa da yawa) | Ƙarin cikakken bayanin bincike | Ƙarin ƙoƙarin rarrabawa; ƙarin lambobin da za a bayyana wa masu ruwa da tsaki |
| Rarrabawa daga baya | Mai sauƙin amfani, babu sauyin tsari na farko | Mai fallasa ga yaudara; rarrabawa tana karkata zuwa abin da ya fi kyau |

Babban saɓani shi ne **ladabin rarrabawa da nauyin tsari**. Rarrabuwar nau'i huɗu tana da kauri da gangan, kauri
isa ya sa rarraba item ya ɗauki sakanni, ba muhawara ba, amma wannan kauri yana tsayawa ne kawai idan ladabin
rarrabawa a shigarwa, bisa ma'ana a rubuce, an ci gaba da shi gaske. Warware saɓanin ta barin rarrabuwar daidai
haka mai sauƙi, nau'i huɗu, ba ƙari ba, ka saka kowane ƙarin tsanani a matakin bincike (tantancewa da hujja
mai zaman kanta) maimakon cikin tsarin rarrabawa mai ɗan lokaci da yake zaizayewa a ƙarƙashin ainihin nauyin aiki.

## Tambayoyin tattaunawa da tawagarka

1. **Idan muka rarraba duk abin da tawagarmu ta jigila rubu'in da ya wuce, yaya ainihin rabon tsakanin fasalulluka,
   lahani, haɗari, da bashi zai kasance, kuma zai ba masu ruwa da tsakinmu mamaki?** Yawancin tawagogi ba su taɓa
   yin wannan aikin da gaskiya ba. Gwada shi da bayanan gaske kafin ka ɗauka cewa ka riga ka san amsar.

2. **Muna da ma'ana a rubuce, da aka yarda, ta abin da ya ƙidaya a matsayin fasali da bashi da haɗari a mahallinmu
   takamaimai, ko rarrabawa tana dogara ga duk wanda ya sa wa tikitin lakabi?** Ma'ana ba bisa ƙa'ida ba, mara
   daidaito, tana samar da lambobin da suke kama da daidai amma ba a iya kwatanta su gaske lokaci bayan lokaci.

3. **Flow distribution ɗinmu ya taɓa karkata a tsayayye zuwa nau'in item guda ba tare da kowa ya yanke shawarar
   haka da gangan ba?** Karkatar jinkiri tana da sauƙin rasawa lokaci bayan lokaci amma a bayyane da zarar an
   zana ta a matsayin yanayi. Ɗauki bayanan lokuta da yawa, idan kuna da su, ku nemi wannan tsari da gaskiya.

4. **Yaya rabo mai lafiya zai kasance ga matakin samfurinmu na yanzu, kuma mun yarda da wannan manufa gaske da
   masu ruwa da tsaki na kasuwanci?** Yawancin ƙungiyoyi ba su taɓa sa wannan manufa ta bayyana ba, ma'ana babu
   tushe da aka raba don lura lokacin da ainihin rabon ya yi nesa da ita.

5. **Flow distribution ɗinmu ya dace da hujja mai zaman kanta, kamar ƙimar lahani da ya tsere ko ƙidayar rauni
   a buɗe, ko akwai rashin daidaito da ya cancanci bincike?** Rashin daidaito a nan shi ne mafi bayyanannen alamar
   cewa rarrabawa ta zame daga abin da aikin yake gaske.

6. **Wani a tawagarmu zai iya sake wa abin bashi ko haɗari lakabin fasali a ɓoye a ƙarƙashin matsin isarwa, kuma
   za mu lura yanzu idan ya yi?** Wannan shi ne babban haɗarin yaudarar batu da aka faɗa kai tsaye. Ku tattauna ko
   tsarinku na yanzu zai kama wannan gaske, ba ko wani zai yi da gangan kawai ba.

## Mahangar Ɓangarori

**Sabon kamfani.** Rarrabawa ta hukuma sau da yawa tana jin kamar nauyi lokacin da duk tawaga ta riga ta san abin
da kowa yake aiki a kai. Mafi ƙaranci mai amfani a wannan sikelin shi ne kawai faɗin rukunai huɗu da babbar murya
a lokacin tsarawa, don aikin bashi da haɗari kada ya zama ba a ba shi fifiko a shiru duk lokacin da wa'adin
fasali ya haifar da matsin lamba, tsarin da yake ƙara muni da zarar lamba da tawaga duka suka girma.

**Ƙaramar sana'a.** Filin keɓaɓɓe guda ko lakabi a kayan bin da kake amfani da su tuni ya isa kama nau'in flow
item ba tare da wani jarin kayan aiki na musamman ba. Ladabin rarrabawa da daidaito a shigarwa yana da muhimmanci
fiye da kowane ƙwarewar kayan aiki.

**Babban kamfani.** Rarraba flow-item shi ne inda wannan tsarin yake cancanta a sikelin girma, domin babbar ƙungiya
da take gudanar da value streams da yawa a lokaci guda ba ta da wata hanya ta dogaro, ta jimla, ta ganin yadda ake
raba ƙarfi gaske a tsakanin fasalulluka, lahani, haɗari, da bashi. Saka jari a rarrabawa da aka haɗa da kayan aiki
da tantancewa lokaci-lokaci da hujja mai zaman kanta; rarrabawa ta hannu, ba bisa ƙa'ida ba, ba ta tsira da sikelin
ƙungiya na gaske.

**Gwamnati.** Flow distribution yana ba shugaban fasaha na ɓangaren gwamnati amsa da za a iya karewa, ta ƙima, idan an
tambaye shi me ya sa ba a jigilar ƙarin sabbin fasalulluka na ɗan ƙasa, lokacin da amsar gaskiya ita ce nauyin
haɗari da bashin tsohon tsari yana cin kaso na ƙarfi na gaske, mai hujja. Sa wannan musaya ta bayyana kuma a
tattauna ta, maimakon a ɗauke ta a shiru, yawanci tana gina amincewa da hukumomin sa ido fiye da roƙon "larura ta
fasaha" mara ƙima.

## Misalai

**Babban kamfani.** Ƙungiyar dandalin e-commerce na wani babban kamfanin kantuna ta gaskata, bisa sprint velocity,
tana isar da fasalulluka a tsayayye. Aikin rarraba flow-item na farko na gaskiya ya gano cewa "fasalulluka" sun
kai 40% kawai na aikin da aka kammala, da bashi, mafi yawansa yana da alaƙa da tsohon tsarin biyan kuɗi, yana
cinye kusan kashi ɗaya bisa uku na ƙarfi ba tare da an taɓa ambatarsa haka ba a kowane rahoto na baya. Gabatar da
wannan raba ga shugabannin samfuri, tare da hauhawar ƙimar lahani da ya tsere da ta tabbatar da nauyin bashi, ya
samu kasafin sabuntawa na musamman da tawagar ta nema ba tare da nasara ba tsawon shekaru biyu ta amfani da hujjojin
ra'ayi kawai.

**Gwamnati.** Tawagar lasisin dijital ta hukumar motoci ta wata jiha ta rarraba jerin ayyukanta a karon farko
bayan wani katsewar jama'a ya jawo bincike a kan kwanciyar hankalin tsarin da yake ƙasa. Aikin ya bayyana cewa aikin
"haɗari," musamman gyaran tsaro da aka sha jinkirta shi domin fasalulluka da ɗan ƙasa yake gani, ya ragu zuwa ƙasa da
5% na ƙarfi a shekarar da ta gabata, tsarin da bai taɓa bayyana a rahoton tawagar na yau da kullum ba. Shugabannin
hukumar sun yi amfani da abin da aka gano wajen ba da umarnin mafi ƙarancin rabon aikin haɗari a gaba, da bayanan
flow-distribution suke goyon baya, ba bayanin manufa na gama gari kaɗai ba.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar rarraba flow-item ita ce tushe, da za a iya karewa kuma na ƙima, don shawarwarin albarkatu da a baya ake
tattaunawa da ra'ayi kuma sau da yawa ake rasawa ga duk aikin da ya fi bayyana ga masu ruwa da tsaki. Misalin kantuna
na sama, na samun kasafin sabuntawa da ainihin bayanan ƙarfi maimakon roƙon gama gari, shi ne tsarin da wannan ladabi
yake samarwa a dogaro: takamaiman lamba ta fi wahalar watsarwa nesa fiye da ra'ayi na gama gari cewa "muna buƙatar
ƙarin lokaci don kulawa."

Cikakken farashin mallaka yana ƙanƙanta da zarar an yarda da rarrabuwar da ma'anoninta: rarrabawa tana ƙara sakanni
a shigarwa, ba nauyin tsari mai ma'ana ba, kuma haɗa kayan aikin da ake buƙata don bin ta yawanci filin keɓaɓɓe ne
guda ko lakabi. Ainihin farashi mai ci gaba shi ne ladabin ci gaba da rarrabawa da gaskiya a ƙarƙashin matsin isarwa,
shi ya sa tantancewa lokaci-lokaci da hujja mai zaman kanta yake da muhimmanci kamar ɗaukar ladabin da farko.

## Mummunan Halaye da Tarkuna

- **Rarraba aiki daga baya, bayan an san sakamakon:** hanyar yaudarar da take tsakiyar wannan batu. A ƙarƙashin matsin
  isarwa, tawaga za ta iya sa wa aikin bashi ko haɗari lakabin fasali a ɓoye bayan faruwa, ko ta jujjuya item mara
  tabbas zuwa nau'in da ya fi kyau a jadawalin rabo, ba tare da kowace shawara guda ta yi kama da rashin gaskiya ita
  kaɗai ba. Shingen kariya shi ne rarrabawa a shigarwa bisa ma'ana a rubuce, tare da bincike lokaci-lokaci da yake
  kwatanta flow distribution da hujja mai zaman kanta kamar ƙimar lahani da ya tsere (batu 5.1) da ma'aunan rauni
  (batu 6.4), ladabin bincike-da-hujja-mai-zaman-kanta iri ɗaya da batu 1.2 yake nema ga kowane ma'auni a littafin
  nan.
- **Barin fasalulluka su ɗauki kusan dukkan ƙarfi a kai-a-kai (tsarin masana'antar fasali):** yana hana bashi da haɗari
  ƙarfi a shiru har sai ya bayyana a matsayin rikici.
- **Ɗaukar rabon lokaci guda a matsayin dukkan hoto:** yana rasa karkatar jinkiri da take taruwa da ganin yanayi
  yake bayyanawa a fili.
- **Kafa rabon manufa ba tare da masu ruwa da tsaki na kasuwanci ba:** yana rasa babbar darajar tsarin, fahimta da
  aka raba da aka tattauna ta musaya.
- **Amfani da ma'ana mara daidaito ko ba a rubuta ba ga kowane nau'i:** yana samar da lambobin da suke kama da daidai
  amma ba a iya kwatanta su gaske a tsawon lokaci.
- **Wuce gona da iri wajen tsara rarrabuwar da nau'ukan ƙasa da yawa:** yana ƙara nauyin rarrabawa da yake zaizaye
  ladabi ba tare da ƙarin fahimta daidai gwargwado ba.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ana bin aiki na gama gari, ba tare da rarraba flow-item ba; aikin bashi da haɗari ba a
  gani a rahoto.
- **Mataki na 2, Haɓakawa:** Wasu tawagogi suna rarraba flow items ba bisa ƙa'ida ba, amma ma'anoni ba su da daidaito
  kuma rarrabawa sau da yawa tana faruwa daga baya.
- **Mataki na 3, Daidaitawa:** Dukkan tawagogi suna rarrabawa a shigarwa bisa ma'ana a rubuce da aka raba, kuma ana
  bin flow distribution a matsayin yanayi.
- **Mataki na 4, Gudanarwa:** Ana tantance flow distribution lokaci-lokaci da hujja mai zaman kanta, kuma ana kafa
  rabon manufa da gangan tare da masu ruwa da tsaki na kasuwanci.
- **Mataki na 5, Tsarawa:** Bayanan flow-item suna sanar da shawarwarin albarkatu da jari kai tsaye a duk ƙungiya,
  kuma shugabanni za su iya nuna takamaiman shawarwari da aka yanke saboda rarrabawa ta sa musayar da a baya ba a
  gani ta bayyana a fili.

## Ra'ayoyin tattaunawa

1. Me rarraba flow-item ta gaskiya ta aikin rubu'in da ya wuce za ta nuna, kuma za ta ba wani mamaki?
2. Muna da ma'ana a rubuce ga kowane nau'in flow item huɗu, ko rarrabawa tana dogara ga wanda yake sa wa aikin lakabi?
3. Flow distribution ɗinmu ya taɓa karkata zuwa nau'in item guda ba tare da shawara ta da gangan a bayansa ba?
4. Wace hujja mai zaman kanta za mu iya tantance flow distribution ɗinmu da ita yau?

## Muhimman Abubuwan Koyo

- **Flow item** yana cikin nau'i guda daga huɗu, fasalulluka, lahani, haɗari, ko bashi, kuma rabon ƙarfi a tsakaninsu
  yana da **jimlar sifili**.
- **Babu rabo mai lafiya ga kowa**; haɗin da ya dace ya dogara da matakin samfuri, kuma ya kamata ya zama manufa da
  aka tattauna da gangan tare da masu ruwa da tsaki na kasuwanci.
- Hanyar yaudarar batu ta tsakiya ita ce **rarrabawa daga baya**, sake wa aikin bashi ko haɗari suna a ɓoye a matsayin
  fasali bayan faruwa; shingen kariya shi ne rarrabawa a shigarwa tare da bincike lokaci-lokaci da hujja mai zaman
  kanta.
- Sa ido musamman a kan **tsarin masana'antar fasali**, fasalulluka suna ɗaukar kusan dukkan ƙarfi a kai-a-kai, wanda
  yake hana bashi da haɗari har sai ya bayyana a matsayin rikici.
- Flow distribution ya fi daraja a matsayin **yanayi**, kuma babbar riba tana fitowa daga raba shi kai tsaye da
  masu ruwa da tsaki na kasuwanci.

## Majiyoyi da Ƙarin Karatu

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow
  Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, da George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*.
  Celeritas Publishing, 2009.
