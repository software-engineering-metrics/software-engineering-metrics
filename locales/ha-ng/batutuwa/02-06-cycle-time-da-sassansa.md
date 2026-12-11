# 2.6 Cycle time da sassansa

## Bayani da Dalili

**Cycle time** shi ne rarraba cikin gida na flow time na canji (batu 2.4) zuwa matakansa na injiniya: lokacin rubuta
lamba, lokacin bita, lokacin gwaji, da lokacin tura aiki, wani lokaci a ƙara raba shi zuwa lokacin ɗauka (tsawon lokacin
da canji yake jira kafin wani ya fara aiki a kai) da lokacin aiki (tsawon lokacin da yake ɗauka da zarar wani ya fara).
Inda flow time yake ba ka lamba guda ta tsawon lokacin da canji yake ɗauka daga farko zuwa ƙarshe ta duk value stream,
[cycle time](https://en.wikipedia.org/wiki/Cycle_time) yana gaya maka inda wannan lokaci yake tafiya gaske da zarar ya
kai injiniya, wanda shi ne matakin bincike da batu 2.4 ya yi alƙawarin yana ƙarƙashin lambar taƙaicensa.

Wannan bambanci yana da muhimmanci domin "lead time ya yi tsawo ƙwarai" ba abin da za a iya aiki a kai shi kaɗai ba ne.
Tawagar da lead time ɗinta yake mamaye da lokacin rubuta lamba tana buƙatar shiga tsakani daban da tawagar da lead time
ɗinta yake mamaye da layin bita na kwana uku, wadda take buƙatar shiga tsakani daban kuma da tawagar da take rasa yawancin
lokacinta ga gwajin da ya karye, mai jinkiri. Ba tare da rarraba cycle-time ba, tawagogi suna hasashen ƙulli, kuma hasashen
yakan kuskure sau da yawa har gyara matakin da ba daidai ba yake ɓata ƙoƙari na gaske yayin da ainihin ƙuntatawar ta tsaya
ba a taɓa ba.

Ga manyan tawagogi, rarraba cycle-time shi ne yake mayar da koma bayan lead-time na duk ƙungiya daga asiri zuwa matsala
takamaimai, mai yiwuwar gyarawa. Idan tawagogi da yawa suna raba kayayyakin more rayuwa guda, ƙulli na bita da aka raba ko
CI mai jinkiri da aka raba zai iya jawo lead time na kowace tawaga ƙasa iri ɗaya, kuma kwatancen cycle-time tsakanin
tawagogi kawai yake bayyana wannan tushen da aka raba, maimakon kowace tawaga ta yi hasashen bayaninta na gida ita kaɗai.

## Muhimman Ƙa'idoji

- **Cycle time yana bayyana lead time; ba ya maye gurbinsa.** Ba da rahoton duka biyu tare, da cycle time a matsayin
  bincike da lead time a matsayin taƙaitawa.
- **Lokacin jira yawanci yana mamaye lokacin aiki.** Mafi yawan jinkiri a isar da manhaja yana fitowa daga aiki da yake
  zaune babu aiki a layi, ba daga ƙoƙarin aiki ba (batu 2.5 yana rufe wannan kai tsaye ta flow efficiency).
- **Raba ta mataki kafin ba da shawarar gyara.** Gyaran da aka nufa ga matakin da ba daidai ba yana ɓata ƙoƙari kuma
  zai iya karya zuciyar tawagar da aka ce ta "yi aiki da sauri" alhali ainihin ƙulli yana wani wuri ne.
- **Ƙulli da aka raba tsakanin tawagogi da yawa dama ce ta jarin dandali,** ba jerin matsalolin tawaga ɗaiɗai kawai ba.
- **Bayanan cycle-time suna fallasa ga haɗarin yaudara iri ɗaya da flow time** (batu 2.4): sa ido a kan iyakokin mataki da
  suke canzawa a ɓoye don faranta wa lamba.

## Shawarwari

### Sa na'ura a kowace iyakar mataki a fili

Raba tafiyar canji zuwa matakai masu suna da iyakoki bayyanannu waɗanda za a iya sa wa na'ura: rubuta lamba (commit na
farko zuwa buɗe pull request), ɗauka (buɗe pull request zuwa bita ta farko), bita (bita ta farko zuwa amincewa), da tura aiki
(amincewa zuwa production). Kama hatimin lokaci na kowace sauyawa ta atomatik daga abubuwan sarrafa sigogi da CI/CD, ba daga
bin mataki da aka ba da rahoto da kai ba, ana amfani da ƙa'idar na'ura-a-kan-rahoton-kai iri ɗaya daga batu 1.5.

### Raba lokacin jira daga lokacin aiki a cikin kowane mataki

A cikin bita, misali, bambanta lokacin da pull request yake zaune ba a taɓa ba yana jiran mai bita ya fara (lokacin jira) da
lokacin da tattaunawar bita mai aiki take ɗauka da zarar ta fara (lokacin aiki). Wannan bambanci yawanci yana bayyana cewa
babban farashin shi ne layi, ba ƙoƙari ba, wanda yake nuna gyara daban sosai (ƙarin ƙarfin masu bita, mafi kyawun sanarwa,
ƙananan pull requests don a bita) fiye da gyaran da aka nufa don sa tattaunawar bita kanta ta yi sauri.

### Nemi ƙulli da aka raba kafin ganewa tawaga-tawaga

Lokacin da tawagogi da yawa suka nuna matakin guda a matsayin babban jinkirinsu, CI da aka raba mai jinkiri, tarin masu bita da
aka raba da ya cika nauyi, jirgin sakin da aka raba da ba shi da yawa, wannan tushen da aka raba dama ce ta jarin matakin dandali,
ba jerin matsalolin gida marasa alaƙa ba. Tara bayanan cycle-time a tsakanin tawagogi musamman don neman wannan tsari kafin ɗaukar
cewa ƙullin kowace tawaga na musamman ne ga wannan tawaga.

### Yi amfani da cycle time don kafa maƙasudan ingantawa na gaske, na matakin takamaimai

Maimakon maƙasudi guda na "rage lead time da 20%," wanda ba ya ba tawaga jagora a kan inda za ta mai da hankali, yi amfani da
rarraba cycle-time don kafa maƙasudi na takamaiman mataki: "rage matsakaicin lokacin jiran bita daga kwana biyu zuwa awa hudu." Maƙasudi
takamaimai, na matakin da aka nufa, ya fi sauƙi ga tawaga ta yi aiki a kai kuma ya fi sauƙin tabbatar an cim ma shi gaske ta sauyin
tsari na gaske ba wani sauyi mara alaƙa a wani wuri ba.

### Sa ido a kan yaudarar iyakar mataki

Kamar yadda wurin farawa da ƙarshen flow time zai iya zamewa (batu 2.4), iyakokin matakan cycle-time ɗaiɗai za su iya canzawa ta
hanyoyin da suke faranta wa lambar wani mataki ba tare da ingantawa ta gaske ba, misali, sa alama "an fara" bita da zarar an sa wa
mai bita aiki maimakon lokacin da ya fara karanta canjin gaske. Lokaci-lokaci bincika na'urorin iyakar mataki a kan ma'anarsu
da aka rubuta.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Cycle time mai kauri (matakai biyu ko uku) | Mai sauƙin sa wa na'ura da bayyanawa | Zai iya rashin gano ainihin ƙulli daidai isa don a yi aiki a kai |
| Cycle time mai ƙanƙanta (matakai da yawa, raba jira-da-aiki) | Ganewa daidai, maƙasudan matakin takamaimai da za a iya aiki a kai | Ƙarin ƙoƙarin sa na'ura; ƙarin lambobin da za a kula da bayyanawa |
| Bitar cycle-time tawaga-tawaga | An daidaita ga ainihin tsarin aikin kowace tawaga | Zai iya rasa ƙulli da aka raba tsakanin tawagogi da yake ɓoye a bayan lambobin gida masu kama |
| Bitar cycle-time da aka tara tsakanin tawagogi | Yana bayyana ƙullin dandali da aka raba | Yana buƙatar ma'anonin mataki da aka daidaita a duk tawagogi don ya zama mai ma'ana |

Babban saɓani shi ne **daidaiton ganewa da farashin sa na'ura**. Bin cycle-time mafi ƙanƙanta yana ba da ganewa da za a iya aiki a kai
sosai amma yana cin kuɗi mafi yawa don ginawa da kulawa, kuma yana ƙara lambobin da tawaga take buƙatar fahimta da amincewa. Warware
saɓanin ta farawa da kauri (rubuta lamba, bita, tura aiki) ka ƙara ƙananan raba, jira-da-aiki a cikin takamaiman mataki, sai bayan an tabbatar
da cewa wannan matakin ƙulli ne na gaske, mai maimaituwa da ya cancanci ƙarin jarin sa na'ura.

## Tambayoyin tattaunawa da tawagarka

1. **Idan lead time ya koma baya yau, za mu iya faɗin cikin awa guda wane takamaiman mataki ne mai alhaki, ta amfani da bayanai ba hasashe ba?** Wannan
   shi ne ainihin gwajin ko na'urorin cycle-time ɗinmu suna yi wa manufar bincikensu hidima. Idan amsar gaskiya a'a ce, wannan gibi ya cancanci rufewa kafin
   koma bayan na gaba ya faru.

2. **A cikin matakin ƙullinmu mafi girma, nawa daga jinkirin lokacin jira ne kuma nawa lokacin aiki?** Yawancin tawagogi suna ɗaukar ƙoƙarin aiki ne ƙuntatawa
   kafin su duba, alhali layi yawanci shi ne babban farashi. Ɗauki ainihin rabon matakinku mafi jinkiri ka ga ko hasashen ya riƙe.

3. **Tawagogi da yawa suna raba matakin ƙulli guda, wanda yake nuna gyaran matakin dandali maimakon na matakin tawaga?** Tara bayanan cycle-time a tsakanin
   tawagogi ka nemi wannan tsari a fili kafin ka ɗauka cewa jinkirin kowace tawaga ya samo asali ne a gida.

4. **Mun kafa maƙasudan ingantawa na takamaiman mataki, ko maƙasudin lead-time na gaba ɗaya guda kawai ba tare da jagora a kan inda za a mai da hankali ba?**
   Maƙasudi maras tabbas yana barin tawaga tana hasashen inda za ta saka ƙoƙari; na takamaiman mataki ba ya yi. Duba maƙasudanku na yanzu bisa wannan bambanci.

5. **Wata iyakar mataki ta cycle-time a na'urorin aunawarmu ta taɓa zamewa daga ma'anarta da aka rubuta a tsawon lokaci?** Iyakokin mataki suna fallasa ga zamewar
   ma'ana iri ɗaya da flow time kansa (batu 2.4). Binciki samfurin abubuwan sauyawar mataki na kwanan nan a kan ma'anar da aka rubuta.

6. **Yaya al'adar bita mai nauyi a kan al'adar dogara mai nauyi take bayyana daban a bayanan cycle-time ɗinmu?** Tawaga mai bita mai zurfi, zagaye da yawa za ta
   nuna tsawon lokacin matakin bita fiye da tawagar da take amincewa da haɗa amincewa guda; ku tattauna ko daidaiton yanzu yana nuna zaɓi na da gangan ko tsohon
   yanayi da ba a bincika ba.

## Mahangar Ɓangarori

**Sabon kamfani.** Cycle time yawanci lokacin rubuta lamba ne yake mamaye shi maimakon matakan bita ko tura aiki, kawai domin tsari yana ƙasa. Yayin da tawaga take
girma fiye da injiniyoyi kaɗan, fara kallon lokacin jiran bita musamman, domin yawanci shi ne matakin farko da yake raguwa yayin da aikin ƙarin mutane yake buƙatar
wucewa ta ƙananan masu bita da suke samuwa.

**Ƙaramar sana'a.** Nazarin dandalin sarrafa sigogi na asali yawanci yana bayyana isasshen lokacin matakin (lokaci zuwa bita ta farko, lokaci zuwa haɗawa) ba tare da
na'urorin aunawa na musamman ba. Mai da hankali a matakin bita da farko, domin shi ne ƙullin farko mafi yawa kuma mafi sauƙin gyarawa da ƙaramin sauyin tsari kamar
juyawar masu bita.

**Babban kamfani.** Ƙullalan da aka raba a tsakanin gomman tawagogi suna da yawa kuma masu tasiri sosai a gano: layin CI guda da aka raba mai cikawa ko matakin bita na
tsakiya na tilas zai iya sanya haraji a shiru ga lead time a duk ƙungiya. Saka jari musamman a tara cycle-time tsakanin tawagogi don bayyana waɗannan ƙuntatawa da aka raba
maimakon barin kowace tawaga ta gano da kanta.

**Gwamnati.** Bayanan cycle-time kayan aiki ne mai ƙarfi, na zahiri, don tabbatar da sabunta tsari ga masu ruwa da tsaki masu shakka, domin "matsakaicin lokacin jiran bita
kwana huɗu ne saboda matsayin amincewa guda da ya cika" hujja ce mafi shawo kai, takamaimai, ta saka jari fiye da da'awar "tsarinmu yana jinkiri" maras tabbas.

## Misalai

**Babban kamfani.** Shugabannin injiniya na wani kamfanin kayayyakin more rayuwa na girgije sun lura lead time yana ƙaruwa a kusan kowace tawaga a lokaci guda. Tara
cycle-time a tsakanin tawagogi ya bayyana cewa lokacin jiran bita, ba lokacin bita mai aiki ba, shi ne babban dalili kuma da aka raba: ƙaramar tawagar bitar tsaro ta
tsakiya ta zama ƙulli yayin da adadin tawagogin da suke buƙatar amincewarta ya girma da sauri fiye da tawagar kanta. Faɗaɗawa da horar da faɗin tarin masu bita masu
shaidar tsaro, maimakon neman tawagogi ɗaiɗai su rubuta lamba ko su gwada da sauri ta wani hali, ya warware ƙullin da aka raba ya mayar da lead time ƙasa a duk wuri cikin
rubu'i guda.

**Gwamnati.** Tawagar ayyukan dijital ta gwamnatin wata jiha tana ƙarƙashin matsin rage lead time, kuma ta fara amsawa ta neman injiniyoyi su yi aiki da sauri, ilhami na
halitta amma a ƙarshe mara amfani. Rarraba cycle-time ya nuna lokacin rubuta lamba na aiki da kyar ya canza a shekara-shekara; kusan duk koma bayan ya fito ne daga layin da yake
girma a matakin bitar gine-gine na tilas da aka gabatar watanni goma sha takwas da suka wuce a matsayin matakin bin ƙa'ida. Tawagar ta sake tsara wannan bita zuwa tsari mai sauƙi,
na rukunin haɗari, don canje-canje masu ƙarancin haɗari, ta rage lokacin jiran bita sosai yayin da ta kiyaye cikakken tsananin bita ga canje-canje masu babban haɗari gaske.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar rarraba cycle-time ita ce jari mai manufa, mai tasiri: ƙungiyar da ta san daidai wane mataki ne ƙulli za ta iya gyara wannan takamaiman matakin maimakon watsa ƙoƙari
a sirare a duk tsari da begen wani abu zai taimaka. Misalin bitar tsaro na sama na yau da kullum ne: gyara mai manufa daidai, faɗaɗa albarkatu ɗaya takamaimai da ya zama
ƙulli, ya warware matsalar duk ƙungiya da araha fiye da babban shirin "saurara isarwa" maras mai da hankali.

Cikakken farashin mallaka shi ne ƙoƙarin sa na'ura don kama hatimin lokaci na mataki da dogaro da ladabin bincika iyakokin mataki don zamewa lokaci-lokaci. Wannan farashi yana da
daraja domin madadinsa, hasashen ƙulli da gyara matakin da ba daidai ba, yana ɓata ƙoƙarin injiniya mai yawa fiye da farashin na'urorin aunawa kansu a tsawon lokaci.

## Mummunan Halaye da Tarkuna

- **Amsawa ga koma bayan lead-time ba tare da ganewar cycle-time ba:** yakan kai ga gyara matakin da ba daidai ba.
- **Ɗauka cewa ƙoƙarin aiki, ba lokacin jira ba, shi ne babban farashi:** yawanci kuskure ne; layi yana mamaye a yawancin bututun isarwa na gaske (batu 2.5).
- **Rasa ƙulli da aka raba tsakanin tawagogi ta bitar cycle time tawaga-tawaga kawai:** yana barin gyaran dandali mai tasiri ba a gano ba.
- **Kafa maƙasudin lead-time na gaba ɗaya maras tabbas ba tare da jagorar takamaiman mataki ba:** yana barin tawagogi suna hasashen inda za su mai da hankali.
- **Zamewar ma'anar iyakar mataki:** yana faranta wa lambar wani mataki ba tare da ingantawa ta gaske ba.
- **Sa na'ura a kowane mataki mai ƙanƙanta mai yiwuwa kafin tabbatar da ɗayansu ƙulli ne na gaske:** yana ɓata ƙoƙarin sa na'ura a kan cikakkun bayanai da ba su sanar da
  shawara ba tukuna.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba a raba cycle time ko kaɗan; tawagogi suna hasashen ƙulli lokacin da lead time ya koma baya.
- **Mataki na 2, Haɓakawa:** Wasu tawagogi suna bin lokacin mataki mai kauri ba bisa ƙa'ida ba, amma babu na'urar aunawa mai daidaito ko kwatancen tsakanin tawagogi.
- **Mataki na 3, Daidaitawa:** Ana sa na'ura a iyakokin mataki da daidaito a duk ƙungiya, da lokacin jira da aka raba daga lokacin aiki a manyan matakan ƙulli.
- **Mataki na 4, Gudanarwa:** Tara cycle-time tsakanin tawagogi yana bayyana ƙullalan da aka raba; maƙasudan ingantawa na takamaiman mataki suna maye gurbin maƙasudan
  lead-time na gaba ɗaya marasa tabbas.
- **Mataki na 5, Tsarawa:** Bayanan cycle-time suna jagorantar fifikon jarin dandali kai tsaye, kuma ƙungiyar za ta iya nuna takamaiman gyare-gyare masu manufa, faɗaɗa tarin
  masu bita, bututu da aka raba mafi sauri, da suka inganta lead time a bayyane a tawagogi da yawa a lokaci guda.

## Ra'ayoyin tattaunawa

1. Menene matakin ƙullinmu mafi girma na yanzu, kuma nawa muke da tabbaci a wannan amsa?
2. Nawa daga lokacin wannan matakin ƙulli lokacin jira ne a kan lokacin aiki?
3. Wasu tawagoginmu suna raba ƙulli iri ɗaya, wanda yake nuna gyaran matakin dandali?
4. Yaushe muka kafa maƙasudin ingantawa na takamaiman mataki na ƙarshe, ba na gaba ɗaya ba?
5. Ma'anar iyakar mataki a kayan aikinmu ta taɓa canzawa ba tare da rubutu ba?

## Muhimman Abubuwan Koyo

- Cycle time **yana raba flow time** zuwa matakan injiniya, rubuta lamba, bita, gwaji, tura aiki, kuma shi ne matakin bincike a ƙarƙashin wannan lambar taƙaitawa.
- Raba **lokacin jira daga lokacin aiki** a cikin kowane mataki; layi yawanci yana mamaye ƙoƙarin aiki (batu 2.5).
- Nemi **ƙullalan da aka raba tsakanin tawagogi** kafin ɗaukar cewa jinkirin na takamaiman tawaga ne; tushen da aka raba sau da yawa dama ce ta jarin dandali.
- Kafa **maƙasudan ingantawa na takamaiman mataki**, ba maƙasudan gama gari marasa tabbas ba, don tawagogi su san daidai inda za su mai da hankali.
- Iyakokin mataki suna fallasa ga haɗarin **zamewar ma'ana** iri ɗaya da flow time kansa; bincika su lokaci-lokaci.
- Batu 2.7 yana ba da lissafin ƙasa, dokar Little, na dalilin da aiki a cikin tsari da cycle time suke motsawa tare.

## Majiyoyi da Ƙarin Karatu

- *The Principles of Product Development Flow*, na Donald G. Reinertsen (ka'idar layi da tunanin girman rukuni da suke ƙarƙashin nazarin cycle-time).
- *Actionable Agile Metrics for Predictability*, na Daniel S. Vacanti (auna cycle-time da bisa gudana ga isar da manhaja).
- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (lead time da alaƙarsa da aikin isarwa).
- *The Goal*, na Eliyahu M. Goldratt (ka'idar ƙuntatawa, da ƙa'idar nemo da gyara ainihin ƙulli maimakon ingantawa a ko'ina).
