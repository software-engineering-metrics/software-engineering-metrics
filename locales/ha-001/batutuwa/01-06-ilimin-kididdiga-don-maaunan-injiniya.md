# 1.6 Ilimin ƙididdiga don ma'aunan injiniya

## Bayani da Dalili

Ba ka buƙatar digiri a ƙididdiga don gudanar da shirin ma'auni da kyau, amma kana buƙatar ka kauce wa
ƙananan kurakurai takamaimai da suke yawan faruwa da suke sa ma'aunan da aka gudanar da kyau, aka sa
wa na'ura da kyau, su zama masu ɓatarwa gaske. Tawaga za ta iya yin komai daidai, ta faɗi shawara
bayyananniya, ta kauce wa dokar Goodhart, ta karkata zuwa sakamako, ta gudanar da mallaka, ta sa na'ura
da dogaro, kuma har yanzu ta zana ƙarshe da ba daidai ba domin ta karanta matsakaici inda take buƙatar
percentile, ta ɗauki hayaniya a matsayin yanayi, ko ta faɗa tarkon daidaituwar da aka yi wa ado a
matsayin dalili. Wannan batu shi ne mafi ƙarancin hukuncin ƙididdiga da littafin nan yake ɗauka cewa
mai karatun kowane batu na gaba yana da shi.

Babbar matsalar ita ce ma'aunan injiniya yawanci suna da hayaniya, karkata, da ƙananan samfura bisa
ma'aunin ƙididdiga ta hukuma. Ƙidayar tura aiki ta mako ta tawaga guda ba lankwasa mai santsi ba ce; ƙananan
wuraren bayanai ne kaɗan da manyan abubuwan waje lokaci-lokaci (babban fitarwa, jerin komawa baya da
matsala ta haddasa). Amfani da fahimtar gajeren hanya da aka gina don manyan tarin bayanai masu kyau ga
irin wannan bayanan yana samar da ƙarshe masu ƙarfin gwiwa amma ba daidai ba a kai-a-kai. Koyon gane lokacin
da lamba take da hayaniya ƙwarai da ba za a amince da ita ba, lokacin da matsakaici yake yi maka ƙarya, da
lokacin da abubuwa biyu da suke motsawa tare ba su faɗin komai game da dalili ba tsanani ne mara zaɓi ba,
shi ne abin da yake raba shirin ma'auni da yake koya wa ƙungiya wani abu na gaskiya daga wanda yake koya
mata abu mai kama da gaskiya amma ƙarya.

A matakin babban kamfani da gwamnati, kurakuran ƙididdiga suna taruwa domin ƙarshe mai ɓatarwa, da zarar
shugabanni sun karɓa, ana yin aiki da shi a tawagogi da yawa kafin kowa ya yi tunanin sake duba nazarin
ƙasa. Kwatancen da ba shi da basirar ƙididdiga tsakanin sassa biyu, ko tsakanin kafin da bayan babban sake
tsarawa, zai iya siffanta shawarwarin albarkatu na shekaru bisa hayaniya kawai ko abin cakuɗawa da ba wanda
ya sarrafa. Wannan batu yana nan don rage yiwuwar wannan gazawar.

## Muhimman Ƙa'idoji

- **Median ko percentile yawanci yana gaya maka fiye da matsakaici.** Bayanan injiniya a kai-a-kai suna
  karkata saboda abubuwan waje da matsakaici yake shanyewa, percentile kuwa ba ya sha.
- **Ƙananan samfura suna samar da lambobi masu hayaniya.** Kashi da aka ƙididdige daga abubuwa kaɗan yana
  lilo ƙwarai saboda dalilan da ba su da alaƙa da canji na gaske.
- **Komawa zuwa matsakaici yana yaudarar mutane kullum.** Karatu mai kyau ko mara kyau ƙwarai yakan biyo
  bayansa wanda ya fi al'ada, da shiga tsakani ko ba tare da shi ba.
- **Alaƙa ba dalili ba ce, kuma abubuwan cakuɗawa suna ko'ina.** Ma'aunai biyu da suke motsawa tare za su
  iya raba dalili na uku ɓoyayye maimakon ɗaya yana tura ɗayan.
- **[Jadawalin sarrafawa](https://en.wikipedia.org/wiki/Control_chart) ya fi kwatancen kafin-da-bayan guda.**
  Ganin iyakar bambanci ta al'ada ita ce take ba ka damar bambance sauyi na gaske da hayaniya.

## Shawarwari

### Yi amfani da median da percentile a matsayin asali ga bayanai masu karkata

Ma'aunan injiniya na lokaci, lead time, lokacin farfaɗowa daga matsala, jinkirin amsawa, kusan koyaushe
suna karkata dama: yawancin ƙimomi suna tattarewa ƙasa, da doguwar wutsiya ta manyan abubuwan waje lokaci-
lokaci. Matsakaicin da wannan wutsiya ta jawo zai iya zana hoton da babu wani yanayi na al'ada da yake kama
da shi. Ba da rahoton **median** (ƙimar tsakiya, inda rabin abubuwan da aka lura suna sama rabi suna ƙasa)
tare da **percentile na 90** ko **95** (ƙimar da 90% ko 95% na abubuwan suke ƙasa da ita), waɗanda tare suke
nuna yanayin al'ada da wutsiyar muni da tawaga take fuskanta gaske. Batun KPI na littafin ƙanin
`software-engineering-guide`, da kowane batun ma'aunin isarwa a Sashe na 2 na littafin nan, suna ɗaukar
wannan al'ada a ko'ina.

### San lokacin da samfurin yake ƙarami ƙwarai da ba za a amince da shi ba

Ƙimar gazawar canji da aka ƙididdige daga tura aiki uku a mako mai shiru ba sigina mai ma'ana ba ce; gazawa
guda tana matsar da kashin daga 0% zuwa 33% cikin dare saboda dalilan da za su iya rashin alaƙa da haɗarin
ƙasa. Kafin yin martani ga ma'aunin kashi, duba ƙidayar da take ƙasa. A matsayin ƙa'idar aiki, ɗauki ƙimar
da aka ƙididdige daga ƙasa da abubuwa ƙasa da kusan ashirin zuwa talatin a matsayin mai hayaniya da yake
buƙatar tagar lura mai tsawo kafin zana ƙarshe, ka faɗi haka a fili a allon bayanai maimakon gabatar da
kashin ƙaramin samfuri mai lilo da irin amincewar na babban samfuri tsayayye.

### Sa ido a kan komawa zuwa matsakaici kafin ka ba shiga tsakani yabo

Idan mafi munin makon matsaloli na tawaga ya biyo bayan hankalin shugabanni da gyara na gaba, jarabawa ce a
ba shiga tsakanin yabo. Sau da yawa, wani ɓangare na gyaran zai faru ko ta yaya, domin karatu mai nisa
ƙwarai yakan biyo bayansa wanda ya fi al'ada a matsayin abu na ƙididdiga kawai, abin da ake kira **komawa
zuwa matsakaici**. Kiyaye haka ta hanyar kwatanta da tushe na tarihi mai tsawo maimakon wurin bayanai mai
nisa guda da ya jawo hankali, da kasancewa mai tawali'u yadda ya dace game da nawa na kowane gyara da aka
lura za a jingina ga aiki takamaimai.

### Nemi abubuwan cakuɗawa kafin ka da'awar ma'auni ya haifar da sakamako

Idan ma'aunai biyu suka motsa tare, yawan tura aiki yana hauhawa tare da gamsuwar abokan ciniki, ka ƙi
halin da'awar ɗaya ya haifar da ɗayan kafin la'akari da **abin cakuɗawa**: dalili na uku ɓoyayye da yake
tura duka biyu. Fitar da sabon fasali zai iya ƙara duka yawan tura aiki (ƙarin gyare-gyaren da suke biyo
baya) da gamsuwa (fasalin kansa) da kansu, ba tare da alaƙar dalili tsakanin ma'aunan biyu ko kaɗan ba.
Kafin gabatar da alaƙa a matsayin hujjar dalili, tambaya da gangan me kuma ya canza a lokaci guda da zai
iya bayyana motsin biyu.

### Yi amfani da jadawalin sarrafawa, ba hoton kafin-da-bayan guda ba

**Jadawalin sarrafawa** yana zana ma'auni a kan lokaci da iyakar bambancinsa ta al'ada a fili, yawanci a
matsayin bandeji kewaye da matsakaicin tsakiya. Wannan yana ba ka damar bambance sauyi na gaske, wurin
bayanai ko jerin dawwama a wajen iyakar al'ada, daga hayaniyar yau da kullum da kwatancen kafin-da-bayan
guda ba zai iya bambancewa ba. Kafin ayyana "lambar ta inganta bayan canjin," zana isassun bayanan tarihi
don ganin yadda bambancin al'ada yake kama, ka duba ko karatun bayan canji ya faɗi gaske a wajensa.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Matsakaici | Mai sauƙi, sananne, mai sauƙin ƙididdigewa | Abubuwan waje suna gurɓata shi a bayanan injiniya masu karkata |
| Median da percentile | Suna jure abubuwan waje, suna nuna yanayin al'ada da wutsiya tare | Ɗan rashin sanin ga masu sauraro marasa fasaha |
| Kwatancen kafin-da-bayan guda | Sauri, mai sauƙin fahimta, mai sauƙin gabatarwa | Mai rauni ga komawa zuwa matsakaici da hayaniya |
| Jadawalin sarrafawa da tushe mai tsawo | Suna bambance sauye-sauye na gaske da hayaniya da dogaro | Suna buƙatar ƙarin bayanan tarihi da ƙarin bayani ga masu sauraro marasa fasaha |

Babban saɓani shi ne **sauƙi da tsanani**. Matsakaici da kwatancen kafin-da-bayan guda suna da sauƙin
ƙididdigewa da bayyanawa, shi ya sa suka mamaye rahoton gaggawa, amma su ne kuma dabaru biyu da suka fi
yiwuwar samar da ƙarshe mai ƙarfin gwiwa amma ba daidai ba a kan irin bayanan masu hayaniya da karkata da
ma'aunan littafin nan suke samarwa. Warware saɓanin ta amfani da dabarun da suka fi tsanani a matsayin
asali, median, percentile, da jadawalin sarrafawa, ga kowace shawara mai sakamako na gaske, ka ajiye
dabarun da suka fi sauƙi ga kallon bincike mara muhimmanci inda kuskuren karatu ba ya cin komai da yawa.

## Tambayoyin tattaunawa da tawagarka

1. **Wanne daga tayal ɗin allon bayananmu suke ba da rahoton matsakaici inda median ko percentile zai ba da
   labari mafi gaskiya?** Ma'aunan injiniya na lokaci kusan koyaushe suna karkata, kuma matsakaici a kan
   bayanai masu karkata zai iya kama da lafiya alhali yanayin al'ada, ko wutsiyar muni, yana ba da labari
   daban gaba ɗaya. Binciki tayal ɗinku na lokaci musamman don wannan maye.

2. **Ƙaramin samfurin da yake ƙarƙashin ma'aunanmu na kashi nawa ne, kuma muna ɗaukar ma'auni daga abubuwa
   goma da irin amincewar da muke ɗaukar wanda ya fito daga dubu?** Ƙimar ƙaramin samfuri mai lilo da aka
   gabatar ba tare da ƙidayar ƙasa ba tana gayyatar yin martani fiye da kima ga hayaniya. Duba tayal ɗin
   ƙimar gazawar canji da makamantansu na kashi don wannan gibi.

3. **Mun taɓa ba shiga tsakani yabo saboda gyaran da komawa zuwa matsakaici zai samar ko ta yaya?** Wannan
   ɗaya ne daga kurakuran ƙididdiga mafi sauƙin yi da mafi wahalar lurawa daga baya, domin shiga tsakani da
   gyaran gaske sun faru a wannan tsari. Koma ga labarin "mun gyara shi" na kwanan nan ka tambaya da gaskiya
   ko kwatancen tushe ya yi tsawo isa don cire wannan.

4. **A ina muka ɗauka cewa ma'auni ɗaya ya haifar da wani ba tare da duba abin cakuɗawa ba?** Abubuwa biyu
   da suke motsawa tare suna da yawa; ɗaya yana haifar da ɗayan da'awa ce mafi ƙarfi da take buƙatar ƙarin
   hujja. Zaɓi alaƙar da tawagarka take gaskatawa yanzu ka gwada ambatar abin cakuɗawa mai yiwuwa da zai
   bayyana ta ba tare da alaƙar dalili ko kaɗan ba.

5. **Muna da isassun bayanan tarihi don sanin yadda bambancin al'ada yake ga ma'aunanmu mafi muhimmanci,
   ko muna kwatanta wurare guda ne?** Ba tare da fahimtar iyakar al'ada ba, kowane karatu guda yana kama da
   mai tada hankali ko kwantar da hankali bisa yanayin zuciya maimakon hujja. Ku tattauna ko ma'aunin da kuke
   kallo mafi yawa an taɓa zana shi a matsayin jadawalin sarrafawa maimakon lamba guda.

6. **Yaya muke isar da rashin tabbas ga masu ruwa da tsaki marasa fasaha a yanzu, kuma shin allon bayananmu
   yana nuna daidaito fiye da abin da bayanan suke tallafawa gaske?** Jadawali ba tare da alamar bambancin
   al'ada ko girman samfuri ba zai iya sa shugabanni su yi martani fiye da kima ga hayaniya ko, sau da
   yawa kamar haka, su watsar da sigina ta gaske a matsayin hayaniya. Ku tattauna yadda rahotonku zai iya
   isar da wannan da gaskiya ba tare da zama ba a karantawa ba.

## Mahangar Ɓangarori

**Sabon kamfani.** Ƙananan tawagogi suna samar da ƙananan samfura kusan ko'ina, ma'ana taka tsantsan na
ƙaramin samfuri a batun nan yana da muhimmanci kullum. Ka ƙi zana ƙarshe mai ƙarfi daga mummunan mako guda
ko mai kyau guda; da wurare kaɗan na bayanai, amsar gaskiya ga "shin wannan yanayi ne" sau da yawa ita ce
"ba mu sani ba tukuna."

**Ƙaramar sana'a.** Allunan bayanan da aka gina a kayan aikin da aka shirya sau da yawa suna asali ga
matsakaici da kwatancen lokaci guda domin su ne mafi sauƙin ƙididdigewa da nunawa. Inda kayan aikin ya
yarda, canza zuwa median don ma'aunan lokaci, ka yi shakkar kowane kanun "ya hau 40% a wannan wata" da aka
ƙididdige daga ƙaramar ƙidayar ƙasa.

**Babban kamfani.** Kurakuran ƙididdiga a wannan matakin ana gasa su cikin shawarwarin albarkatu da sake
tsarawa da suke shafar ɗaruruwan mutane. Saka jari a masu nazari ko ƙwararrun bayanai da suke cikin tawagogi
da za su iya gina jadawalin sarrafawa daidai su duba abubuwan cakuɗawa kafin a gabatar wa shugabanni
kwatancen tsakanin sassan kasuwanci ko kafin-da-bayan babban canji a matsayin tabbatacciyar gaskiya.

**Gwamnati.** Kwatancen mara basirar ƙididdiga da yake ciyar da rahoton jama'a ko hujjar kasafi zai iya
samun babban sakamako a duniyar gaske kuma yana gayyatar irin binciken da yake fallasa nazari mara tsari a
fili. Yi amfani da dabarun da suka fi tsanani, jadawalin sarrafawa, girman samfuran da aka rubuta, duban
cakuɗawa, a matsayin aiki na dindindin ga duk abin da za a buga a waje, ba kawai ƙoƙarin lokaci-lokaci ba.

## Misalai

**Babban kamfani.** Shugabannin wani kamfanin manhaja sun yi murna da gyaran kashi 25% a ƙimar gazawar
canji watan bayan fitar da sabon manufar bitar lamba, suna ba manufar yabo kai tsaye. Duba da kyau ya gano
watan "kafin" ya kasance mara kyau da ba a saba ba, wanda ƙaurar tawaga guda da ta yi muni ta jawo, kuma
girman samfurin da yake ƙasa a duka watanni biyu ya kasance ƙasa da tura aiki talatin a faɗin kamfanin.
Jadawalin sarrafawa ta amfani da watanni goma sha biyu na tarihi ya nuna sabon karatun yana cikin
bambancin al'ada sosai, ba matakin canji na gaske ba, kuma ainihin tasirin manufar, ko da yake gaske, ya fi
ƙanƙanta nesa ba kusa ba fiye da lambar kanun ta nuna.

**Gwamnati.** Wata hukumar sufurin jama'a ta ba da rahoton babban gyara na shekara zuwa shekara a aikin kan
lokaci ga sabon tsarin jadawali na dijital, tana kwatanta rubu'in "kafin" guda da rubu'in "bayan" guda.
Bita mai zaman kanta ta gano rubu'in "kafin" ya yi daidai da rufewar gini mara alaƙa da ta saukar da aiki a
dukkan hanyar sadarwa, kuma tushe mai tsawo ya nuna aikin kan lokaci ya riga yana farfaɗowa kafin sabon
tsarin ya ƙaddamar. Rahoton da aka sake dubawa na hukumar ya yi amfani da cikakken jadawalin sarrafawa na
shekaru da yawa ya jingina gyaran da ya fi matsakaici, amma mafi karewa, ga sabon tsarin musamman.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar ilimin ƙididdiga ita ce karkatar hanya da aka kauce: ƙungiyar da ta jingina gyara daidai, ko ta gane
hayaniya a matsayin hayaniya, tana kashe jarinta na gaba inda zai taimaka gaske maimakon bin tasirin
fatalwa. Misalin kantuna na sama na yau da kullum ne: kamfanin da ya gaskata manufar bitarsa kaɗai ta haifar
da gyaran kashi 25% zai iya rage jari a sauran masu ba da gudummawa na gaske, ko ya zuguiguta darajar
manufar ta yadda zai ɓatar da shawarwarin gaba.

Cikakken farashin tsananin ƙididdiga yawanci sauyin al'ada ne maimakon sababbin kayan aiki: zaɓar median a
kan matsakaici, duba girman samfuri kafin yin martani, zana tushe mai tsawo kafin ayyana nasara. Waɗannan
al'adu suna da araha a karɓa kuma suna hana farashi mafi girma da wahalar ganowa na shawarwari da aka yanke
a kan ƙarshe masu ƙarfin gwiwa amma ba daidai ba.

## Mummunan Halaye da Tarkuna

- **Ba da rahoton matsakaici a kan bayanan lokaci masu karkata:** yana ɓoye yanayin al'ada da wutsiya a
  bayan lamba mai ɓatarwa guda.
- **Yin martani ga kashi ba tare da girman samfuri da ake gani ba:** yana ɗaukar hayaniya daga abubuwa kaɗan
  kamar yanayi tsayayye mai ma'ana.
- **Ba shiga tsakani yabo ba tare da cire komawa zuwa matsakaici ba:** kuskure na kowa, mai sauƙin yi, mai
  wahalar lurawa.
- **Da'awar dalili daga alaƙa ba tare da la'akari da abubuwan cakuɗawa ba:** yana zuguiguta abin da bayanai
  suke tallafawa gaske.
- **Kwatanta hoton kafin-da-bayan guda maimakon zana tushe mai tsawo:** ba zai iya bambance sauyi na gaske
  da bambancin yau da kullum ba.
- **Nuna daidaito fiye da abin da bayanai suke tallafawa a rahoton da shugabanni suke gani:** yana gayyatar
  yin martani fiye da kima ga hayaniya ko watsar da sigina ta gaske.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ana ba da rahoton ma'aunai a matsayin matsakaici ɗanye da hotunan kafin-da-bayan
  guda ba tare da hankali ga girman samfuri, karkata, ko bambancin tushe ba.
- **Mataki na 2, Haɓakawa:** Wasu masu nazari suna amfani da median ko percentile ba bisa ƙa'ida ba, amma
  babu aikin ƙungiya mai daidaito kuma da wuya ake duba abubuwan cakuɗawa.
- **Mataki na 3, Daidaitawa:** Median da percentile su ne asali ga ma'aunan lokaci masu karkata; ana nuna
  girman samfura tare da ma'aunan kashi a duk ƙungiyar.
- **Mataki na 4, Gudanarwa:** Jadawalin sarrafawa da tushen tarihi su ne aiki na yau da kullum ga kowace
  da'awar sauyi na gaske; ana la'akari da abubuwan cakuɗawa da gangan kafin da'awar dalili a rahoto.
- **Mataki na 5, Tsarawa:** An gina tsananin ƙididdiga cikin kayan aikin kansa, allunan bayanai suna nuna
  percentile da bandeji na sarrafawa ta asali, kuma ƙungiyar za ta iya nuna cewa an gyara wata shawara ta
  baya saboda an kama karatun mara basirar ƙididdiga kafin ya siffanta dabaru.

## Ra'ayoyin tattaunawa

1. Wanne daga kanun allon bayananmu na yanzu zai bambanta idan muka maye matsakaici da median?
2. Mun taɓa canza shawara domin kashi ya fito yana tsaye a kan samfurin da ya fi ƙanƙanta nesa fiye da yadda muka ɗauka?
3. Wane labarin "mun inganta wannan ma'auni" na kwanan nan ya kamata mu sake dubawa don komawa zuwa matsakaici?
4. A ina biyu daga ma'aunanmu za su iya samun alaƙa ta dalili na uku ɓoyayye maimakon ɗaya yana tura ɗayan?
5. Jadawalinmu mafi muhimmanci suna nuna iyakar bambanci ta al'ada, ko layin yanayi guda kawai?

## Muhimman Abubuwan Koyo

- Fifita **median da percentile** a kan matsakaici ga ma'aunan injiniya na lokaci masu karkata.
- Ɗauki **kashi daga ƙaramin samfuri** a matsayin mai hayaniya, ka faɗi haka a fili maimakon yin martani gare
  shi kamar yanayi tsayayye.
- Sa ido a kan **komawa zuwa matsakaici** kafin ka ba shiga tsakani yabo saboda gyaran da ya biyo bayan karatu
  mara kyau da ba a saba ba.
- **Alaƙa ba dalili ba ce**; nemi abubuwan cakuɗawa da gangan kafin yin da'awar dalili.
- Yi amfani da **jadawalin sarrafawa da tushen tarihi na gaske**, ba hoton kafin-da-bayan guda ba, don bambance
  sauyi na gaske da hayaniyar yau da kullum.

## Majiyoyi da Ƙarin Karatu

- *The Signal and the Noise*, na Nate Silver (bambance sigina ta gaske da hayaniya a bayanai marasa cikawa).
- *How to Measure Anything*, na Douglas W. Hubbard (tunanin ƙididdiga don auna ƙungiya).
- *Understanding Variation: The Key to Managing Chaos*, na Donald J. Wheeler (jadawalin sarrafawa da bambanci
  tsakanin bambancin dalili na kowa da na musamman).
- *Thinking, Fast and Slow*, na Daniel Kahneman (son zuciyar tunani har da komawa zuwa matsakaici da ruɗin
  labarin dalili).
- *The Visual Display of Quantitative Information*, na Edward R. Tufte (gabatar da bayanan adadi da gaskiya
  da mutunci).
