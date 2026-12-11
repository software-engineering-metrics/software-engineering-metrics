# 1.5 Majiyoyin bayanai da na'urorin aunawa

## Bayani da Dalili

Ma'auni yana da aminci ne gwargwadon bayanan da suke ƙarƙashinsa, kuma yawancin shirye-shiryen ma'auni
suna kashe ƙoƙari mai yawa wajen tsara allunan bayanai fiye da tabbatar da bututun da yake ciyar da su.
Wannan a juye yake. Jadawali da aka tsara da kyau da aka gina a kan na'urorin aunawa marasa daidaito,
na rahoton kai, ko da suka lalace a ɓoye, ya fi rashin jadawali muni, domin yana kama da mai iko alhali
yana kuskure. Wannan batu yana magana ne a kan tushen da ba shi da sheƙi da sauran littafin yake
ɗauka: daga ina bayanan injiniya suke fitowa gaske, yaushe za a amince da na'urar aunawa ta atomatik a
kan rahoton kai, da gazawar ingancin bayanai da suke lalata ma'auni a ɓoye kafin kowa ya lura.

Bayanan injiniyancin manhaja suna fitowa daga nau'ukan majiyoyi kaɗan, kowanne da halayen dogaro daban.
Sarrafa sigogi da bututun [CI/CD](https://en.wikipedia.org/wiki/CI/CD) suna samar da bayanai na gaske,
masu hatimin lokaci, masu wahalar jabu na abin da ya faru. Masu bin matsaloli da kayan gudanar da ayyuka
suna samar da bayanan da suke dogara da mutane su sabunta yanayi daidai da sauri, wanda sau da yawa ba
sa yi da daidaito. Bincike na ra'ayi yana samar da bayanan rahoton kai da suke da matuƙar amfani ga
abubuwan da babu tsarin da zai iya lura da su, kamar gamsuwa, amma yana fuskantar son tunawa da
tasirin son faranta wa jama'a. Dandalolin observability suna samar da telemetry na matakin tsari da
yake na gaske amma yana rufe abin da aka sa wa na'ura kawai. Sanin wane rukuni bayanan ma'auni suka
fito yana gaya maka nawa za ka amince da shi da wace gazawa za ka lura da ita.

A matakin babban kamfani da gwamnati, matsalolin ingancin bayanai suna taruwa domin nisan da ke tsakanin
asalin bayanai da amfaninsu na ƙarshe a allon bayanai yana girma ta tsare-tsare, haɗe-haɗe, da canje-
canje da yawa. Filin da yake nufin abu guda a tsarin asali zai iya nufin abu da ya ɗan bambanta zuwa
lokacin da ya kai matakin rahoto, kuma ba wanda a ƙasa yake lura domin lambar har yanzu tana kama da
mai yiwuwa. Daidaita na'urorin aunawa ba shi da daɗi kamar daidaita tsare-tsare, amma shi ne tushen da
duk sauran abubuwa a littafin nan suke tsaye a kai.

## Muhimman Ƙa'idoji

- **Fifita na'urar aunawa a kan rahoton kai duk inda tsarin zai iya lura da abin da ya faru kai tsaye.**
  Hatimin lokacin tura aiki daga bututu ya fi aminci fiye da ƙidayar tura aiki da tawaga ta ba da
  rahoto.
- **Yi amfani da rahoton kai kawai ga abin da ba a iya lura da shi kai tsaye.** Gamsuwa, cikas da ake
  ji, da jin daɗin rayuwa ba su da madadin tsarin rajista; tambaya kai tsaye ka tsara binciken da kyau
  (batu 3.7). Ajiye rahoton kai musamman ga wannan rukuni.
- **Bayanan kowane ma'auni suna da tsarin asali, hanyar tattarawa, da sananniyar gazawa.** Rubuta duka
  uku, ba ma'anar kawai ba.
- **Ingancin bayanai yana lalacewa a ɓoye.** Bututu da ya yi aiki daidai shekara da ta wuce zai iya
  lalacewa a ɓoye yau, kuma allon bayanai zai ci gaba da nuna lambar da ba daidai ba ba tare da ƙorafi
  ba.
- **Sa na'ura a wurin gaskiya, ba bayan fassara ba.** Kowane tsalle tsakanin abin da ya faru da allon
  bayanai dama ce ga ma'ana ta zame.

## Shawarwari

### Zana kowane ma'auni zuwa ainihin tsarin asalinsa kafin ka amince da shi

Ga kowane ma'auni a allon bayanai, faɗi tsarin takamaimai da yake samar da abin da ya faru a ƙasa:
bututun CI/CD ga abubuwan tura aiki, mai masaukin sarrafa sigogi ga abubuwan commit da merge, mai bin
matsaloli ga bayanan katsewa, dandalin bincike ga gamsuwar rahoton kai. Idan ba za ka iya faɗin tsarin
daidai ba, ba ka san gaske daga ina lambar take fitowa ba, kuma ba za ka iya tantance dogaronta ba.
Wannan zanen sharaɗi ne na farko ga yarjejeniyar gudanarwa ta batu 1.4, ba wani aiki daban ba.

### Sa na'ura a abin da ya faru, ba a rahoton ba

Bayanan mafi dogaro suna kama abin da ya faru ta atomatik a lokacin da yake faruwa: bututu yana rubuta
tura aiki a nan take da ya cika, tsarin sarrafa sigogi yana rubuta merge a nan take da ya sauka.
Bayanan da suke dogara da mutum ya tuna ya sabunta filin yanayi daga baya, sa alama "an gama" a tikiti,
rubuta tura aiki da hannu a maƙunsar lissafi, suna raguwa a daidaito gwargwadon yadda suke nesa da
ainihin abin da ya faru da yadda mutumin mai alhaki yake cikin aiki. Duk inda abin da ya faru na
atomatik yake nan, fifita shi a kan wakilin da mutum ya ba da rahoto ga gaskiyar guda.

### Ajiye bincike na ra'ayi ga abin da mutum kaɗai zai iya gaya maka

Wasu abubuwa gaske ba a iya lura da su daga telemetry na tsari ba: ko injiniya yana jin aikinsa yana da
ma'ana, ko tsari yana ba da haushi, ko haɗarin gajiya yana hauhawa. Waɗannan suna buƙatar tambaya kai
tsaye, kuma bincike da aka tsara da kyau (batu 3.7 ya rufe tsarin aiki) shi ne kayan da ya dace.
Kuskuren shi ne amfani da rahoton kai ga abubuwan da tsari zai iya lura da su kai tsaye, kamar tambayar
injiniyoyi su ƙiyasta yawan tura aikinsu maimakon ɗiban shi daga bututu, wanda yake shigar da hayaniya
da son zuciya marasa amfani cikin bayanan da za su iya zama na gaske.

### Gina duban ingancin bayanai cikin bututun kansa

Kula da bututun ma'auni da tsanani kamar lambar production: ƙara duban atomatik da suke nuna alama idan
majiya ta daina aika bayanai, idan rarrabuwar filin ta sauya ba zato, ko idan ƙidaya ta faɗi zuwa sifili
ba zato. Allon bayanai da yake nuna bayanan tsofaffi ko karyayyu a ɓoye kamar na yanzu ya fi muni da
allon bayanai da yake nuna a fili "babu bayanai," domin na farko yana lalata amincewa ba a gani alhali na
biyu aƙalla yana faɗin gaskiya game da iyakokinsa.

### Rubuta hanyar tattarawa tare da ma'anar

Ma'anar ma'auni ("lead time ga canje-canje") ba ta cika ba tare da hanyar tattarawarsa (ana auna daga
hatimin lokacin commit na farko a sarrafa sigogi zuwa hatimin lokacin tura production a bututu, ban da
rassan hotfix). Tawagogi biyu da ma'ana guda amma hanyoyin tattarawa daban za su ci gaba da samar da
lambobin da ba a iya kwatantawa. Rubuta duka biyu a yarjejeniyar ma'auni daga batu 1.4, ka ɗauki canji
ga ɗayansu a matsayin canjin da yake buƙatar bita ta rubutu iri ɗaya.

## Fa'idodi da Rashin Fa'idodi

| Nau'in majiya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Na'urorin aunawa ta atomatik na bututu (CI/CD, sarrafa sigogi) | Na gaske, masu hatimin lokaci, masu wahalar jabu, ƙaramin ƙoƙarin ci gaba | Yana buƙatar jarin injiniya na farko don ginawa da kulawa |
| Bayanan mai bin matsaloli da gudanar da ayyuka | Ana samun su ko'ina, tawagogi sun saba da su | Suna dogara da ƙwazon mutum; sau da yawa marasa daidaito tsakanin tawagogi |
| Bincike na ra'ayi da rahoton kai | Majiya kaɗai ta ƙwarewar zuciya (gamsuwa, jin daɗi) | Son tunawa, son faranta wa jama'a, gajiyar amsawa |
| Dandalolin observability da telemetry | Sigina mai wadata, ta ainihin lokaci, ta matakin tsari | Yana rufe abin da aka sa wa na'ura a fili kawai; zai iya tsada a babban sikelin |

Babban saɓani shi ne **gaskiya da rufewa**. Na'urar aunawa ta atomatik ita ce majiya mafi aminci amma
ba za ta iya lura da ƙwarewar zuciya ba ko kaɗan, alhali bincike na ra'ayi zai iya kaiwa daidai ga abin
da atomatik ba zai iya ba amma yana ɗauke da haɗarin son zuciya na gaske. Warware saɓanin ta amfani da
na'urar aunawa ta atomatik duk inda ana iya lura da abin da ya faru kai tsaye, ka ajiye rahoton kai
musamman kuma kawai ga abin da yake buƙatar tambayar mutum gaske, ba taɓa a matsayin madadin lalaci ga
bayanan da tsari zai iya bayarwa ba.

## Tambayoyin tattaunawa da tawagarka

1. **Ga ma'aunanmu biyar mafi muhimmanci, za mu iya faɗin tsarin asali daidai da hanyar tattarawa na
   kowanne, ko muna ɗaukar ma'ana ba tare da sanin daga ina bayanan suke fitowa gaske ba?** Wannan gibi ne
   mai yawa da mamaki: ana ɗaukar ma'auni daga tsari ko allon asali na mai sayarwa, kuma ba wanda a
   tawagar yanzu ya san gaske wane tsarin yake samar da bayanan ƙasa ko yadda. Bi kowanne zuwa asalinsa a
   matsayin aikin rukuni.

2. **Wanne daga ma'aunanmu yake dogara da rahoton kai ga abin da tsari zai iya lura da shi kai tsaye, kuma
   me zai ɗauka don maye wannan rahoton kai da na'urar aunawa ta gaske?** Ƙidayar tura aiki da aka ba da
   rahoto, sa'o'in aiki da aka ba da rahoto, da cycle time da aka ƙiyasta duk misalai ne na yau da
   kullum na amfani da majiyar da ba daidai ba ga abin da atomatik zai iya kamawa da dogaro. Gano
   waɗannan ka fifita maye waɗanda suke da babban haɗari.

3. **Yaya za mu sani idan ɗaya daga bututun bayananmu ya lalace a ɓoye?** Yawancin ƙungiyoyi suna gano
   karyayyen bututun ma'auni ne sai lokacin da wani ya lura lamba tana kama da ba mai yiwuwa, wanda zai
   iya ɗaukar watanni. Ku tattauna ko wani bututunku yana da duban lafiya ta atomatik yau, idan ba haka
   ba, waɗanne suka fi buƙatar su farko.

4. **A ina fassara tsakanin tsare-tsare ta canza ma'anar ma'auni ba tare da kowa ya yanke shawarar haka da
   gangan ba?** Filin da yake nufin abu guda a tsarin asali zai iya nufin abu da ya ɗan bambanta bayan
   haɗewa ko ƙaura, kuma lambar da take fitowa za ta iya kama da mai yiwuwa alhali tana kuskure. Bi
   cikakkiyar hanyar bayanan ma'aunanku mafi tasiri ku nemi wuraren fassara.

5. **Muna rubuta hanyoyin tattarawa, ba ma'anoni kawai ba, ga yarjejeniyar ma'aunanmu?** Tawagogi biyu za
   su iya raba suna da ma'anar ma'auni alhali suna ƙididdige shi daga hanyoyin tattarawa daban, suna
   samar da lambobin da ba a iya kwatantawa gaske. Binciki samfurin yarjejeniyoyinku bisa wannan gibi
   takamaimai.

6. **Yaya muke bambance yanayi na gaske da aibun ingancin bayanai idan lamba ta motsa ba zato?** Sauyi
   kwatsam a ma'auni sau da yawa shi ne alamar farko ta ko canji na gaske ko bututu mai karyewa, kuma
   bambance biyun yana buƙatar sanin majiyar bayanai sosai don bincike da sauri. Ku tattauna ainihin
   tsarin tawagarku ga sauyin ma'aunin da ba a bayyana ba na ƙarshe da kuka haɗu da shi.

## Mahangar Ɓangarori

**Sabon kamfani.** Da ƙaramin tarin kayan aiki, yawancin ma'aunanka za su iya fitowa kai tsaye daga mai ba
ka CI/CD, mai masaukin sarrafa sigogi, da kayan bincike mai sauƙi, ba tare da gina bututun kanka ba.
Haɗarin shi ne tsallake har ma duban lafiya na asali domin tawagar tana tafiya da sauri; duban atomatik na
minti biyar cewa majiyar bayanai har yanzu tana aika abubuwa inshora ce mai araha da tashi ba gani a ɓoye.

**Ƙaramar sana'a.** Dogara ga rahoton da aka gina na kayan aikinka na yanzu maimakon gina bututun
bayanai na kanka da ba ka da ƙarfin kulawa da su. Ka faɗi a fili waɗanne lambobi suke fitowa daga
tsare-tsare na atomatik da waɗanne ƙiyasi ne da wani yake rubutawa a maƙunsar lissafi, domin biyun suna
ɗauke da dogaro mai bambanci sosai, ko da sun ƙare a shafi guda.

**Babban kamfani.** Matsalolin ingancin bayanai suna taruwa a haɗe-haɗe, ƙaura, da iyakokin sassan
kasuwanci. Saka jari a bututun bayanai na tsakiya da ake sa ido a kansu da kyau ga ma'aunanka mafi tasiri,
gina duban ingancin bayanai ta atomatik a matsayin aiki na yau da kullum, ka binciki hanyoyin tattarawa,
ba ma'anoni kawai ba, duk lokacin da ake kwatanta ma'aunai tsakanin sassan kasuwanci.

**Gwamnati.** Asalin bayanai zai iya ɗauke da nauyin doka da bincike: adadin aiki da aka buga zai iya
buƙatar tsira da binciken waje ba kawai na darajarsa ba amma na dukkan sarkar tattarawarsa. Rubuta layin
asalin bayanai a fili, ajiye tarihin bayanan hanyar tattarawa ko bayan hanyar aiki ta canza, ka shirya
nuna daidai yadda aka samar da lamba, ba abin da take karantawa yanzu kawai ba.

## Misalai

**Babban kamfani.** Shugabannin injiniya na wani kamfanin ayyukan kuɗi sun yi shekaru biyu suna bin "lead
time ga canje-canje" kafin su gano cewa ƙaurar bututun bayanai watanni goma sha takwas da suka wuce ta
canza a ɓoye majiyar hatimin lokaci daga commit na farko zuwa ƙirƙirar pull request, ta gajarta lead
time na zahiri da matsakaicin sa'o'i da yawa a kowace tawaga ba tare da kowa ya lura ko ya amince da
canjin ba. Maganin ya kafa duban ingancin bayanai da yake kwatanta rarrabuwar kowane ma'auni mako da mako
yana nuna sauye-sauye marasa saba a ƙididdiga don bitar mutum, ya kama ƙarin matsalolin bututu biyu na
ɓoye a shekarar da ta biyo.

**Gwamnati.** Allon bayanan dogaron sabis na jama'a na wata hukumar sufuri ya dogara da haɗin telemetry
na firikwensi ta atomatik da rahotannin matsaloli da aka shigar da hannu daga ofisoshin yanki. Bincike ya
gano yankunan da ma'aikatansu kaɗan suna rage rahoton matsaloli ƙanana a tsare, ba don rashin gaskiya ba
amma kawai saboda shigarwa da hannu tana gasa lokaci da aiki mai gaggawa, wanda ya nuna adadin dogaro da
aka buga ya fi gaskiya daidai a yankunan da ba za su iya barin kulawar da ba ta da albarkatu ta wuce ba a
lura ba. Maganin hukumar ya maye shigarwar matsaloli da hannu da rajista ta atomatik da firikwensi yake
jawowa duk inda zai yiwu ya kuma ƙara ƙiyasi a rubuce na rufewar rahoton hannu tare da adadin da aka
buga.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar na'urorin aunawa masu ƙarfi ita ce amincewa da kai: shugabanni da suka amince da bayanansu za su iya
yin aiki da su da ƙudura, alhali tawagar da bututu mai karyewa a ɓoye ya ƙona ta fara shakkar kowace
lamba, wanda yake jinkirta kowace shawara da take dogara da ma'aunai. Wannan asarar amincewa tana da
tsada da wahalar gyara, sau da yawa tana ɗaukar lokaci mai tsawo fiye da jarin na'urorin aunawa na farko
zai ci.

Cikakken farashin mallakar na'urorin aunawa masu kyau ya haɗa aikin injiniya na farko don gina bututu
masu dogaro da farashin ci gaba na sa ido a kan ingancin bayanai, duka biyun suna da sauƙin rage jari a
kansu domin babu wanda yake samar da tayal na allon bayanai na kansa. Wannan ƙarancin jari tattalin arziki
na ƙarya ne: farashin gano bututu mai karyewa a ɓoye bayan watanni na shawarwari a kan bayanan marasa kyau
ya fi nesa ba kusa ba farashin gina duban lafiya da zai kama shi a rana ta farko.

## Mummunan Halaye da Tarkuna

- **Amincewa da lamba ba tare da sanin tsarin asalinta ba:** ma'auni da aka ɗauka daga tsari ko saitin
  asali na mai sayarwa ba tare da kowa yana bin daga ina bayanan suke fitowa gaske ba.
- **Rahoton kai na abin da tsari zai iya lura da shi kai tsaye:** yana shigar da hayaniya da son zuciya
  marasa amfani cikin bayanan da za su iya zama na gaske.
- **Babu duban ingancin bayanai ta atomatik a bututun ma'auni:** bututu mai karyewa a ɓoye zai iya nuna
  lambobin da ba daidai ba tsawon watanni ba a gano ba.
- **Rubuta ma'anar kawai, ba hanyar tattarawa ba:** tawagogi biyu masu sunan ma'auni guda za su iya ci gaba
  da ƙididdige lambobin da ba a iya kwatantawa.
- **Allon bayanai da yake nuna "0" ko tsofaffin bayanai kamar na yanzu, ba tare da alamar gazawar majiya
  ba:** ya fi muni da saƙon "babu bayanai" da ake gani.
- **Yankuna ko tawagogin da ba su da albarkatu suna rage rahoto a tsare saboda nauyin shigarwa da hannu:**
  gibin ingancin bayanai da yake da alaƙa da daidai wuraren da suka fi buƙatar kulawa.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba wanda zai iya bin ma'auni da dogaro zuwa tsarin asalinsa; bututu ba su da
  duban lafiya kuma gazawa tana wucewa ba a lura ba.
- **Mataki na 2, Haɓakawa:** Wasu ma'aunai suna da majiyoyi a rubuce, amma hanyoyin tattarawa ba su da
  daidaito kuma duban ingancin bayanai na gaggawa ne a mafi kyau.
- **Mataki na 3, Daidaitawa:** Kowane ma'auni da ake gudanarwa yana rubuta tsarin asali da hanyar
  tattarawarsa; ana fifita bututu na atomatik a kan rahoton kai duk inda ana iya lura da abin da ya faru
  kai tsaye.
- **Mataki na 4, Gudanarwa:** Duban ingancin bayanai ta atomatik suna sa ido a kan kowane bututu mai
  tasiri, suna nuna abubuwan da ba su saba ba don bita, kuma an rubuta layin asalin bayanai kuma ana iya
  bincikawa.
- **Mataki na 5, Tsarawa:** Ƙungiyar tana ɗaukar ingancin bayanai a matsayin ladabin injiniya na farko da
  sa ido da amsar matsaloli na kansa, kuma za ta iya nuna cikakken asali ga kowane ma'auni da aka buga
  idan aka nema.

## Ra'ayoyin tattaunawa

1. Za mu iya bin ma'aunanmu uku na farko zuwa tsarin asalinsu daidai yanzu, kai tsaye, a wannan taron?
2. Wanne daga ma'aunanmu na yanzu yake dogara da rahoton kai ga abin da tsari zai iya aunawa kai tsaye?
3. Shin wani bututunmu na ma'auni yana da duban lafiya ta atomatik yau?
4. Yaushe muka gano bututun bayanai mai karyewa a ɓoye na ƙarshe, kuma tsawon wane lokaci ya yi kuskure?
5. A ina shigarwar bayanai da hannu take haifar da gibi tsakanin abin da aka ba da rahoto da ainihin gaskiya?

## Muhimman Abubuwan Koyo

- Fifita **na'urorin aunawa na atomatik** a kan rahoton kai duk inda tsari zai iya lura da abin da ya faru
  kai tsaye; ajiye rahoton kai ga ƙwarewar zuciya ta gaske.
- Kowane ma'auni yana buƙatar **tsarin asali da hanyar tattarawa** a rubuce, ba ma'ana kawai ba.
- Ingancin bayanai **yana lalacewa a ɓoye**; gina duban atomatik cikin bututun kansa maimakon gano karyewa
  da sa'a.
- Sa na'ura **a abin da ya faru**, ba bayan fassara ba, don rage zamewa tsakanin abin da ya faru da abin da
  allon bayanai yake nunawa.
- Farashin bututu mai karyewa a ɓoye, watanni na shawarwari a kan bayanan marasa kyau, ya fi nesa farashin
  duban lafiya da zai kama shi.

## Majiyoyi da Ƙarin Karatu

- *Observability Engineering*, na Charity Majors, Liz Fong-Jones da George Miranda (ƙa'idojin tsara
  na'urorin aunawa da telemetry).
- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (hanyar
  na'urorin aunawa da take bayan ma'aunan DORA).
- *Data Quality: The Accuracy Dimension*, na Jack E. Olson (ra'ayoyin ingancin bayanai da suka dace da
  bututun ma'auni).
- *How to Measure Anything*, na Douglas W. Hubbard (hanyoyin aunawa ga adadin da yake kama da mai wahalar
  lura kai tsaye).
