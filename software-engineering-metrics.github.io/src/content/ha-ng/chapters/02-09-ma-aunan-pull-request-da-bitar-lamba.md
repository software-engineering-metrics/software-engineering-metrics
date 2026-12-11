# 2.9 Ma'aunan pull request da bitar lamba

## Bayani da Dalili

[Bitar lamba](https://en.wikipedia.org/wiki/Code_review) yawanci ita ce mafi girman mai ba da gudummawar lokacin jira a cikin rarraba cycle-time na batu 2.6, kuma ita ce matakin da tawaga take da
iko kai tsaye mafi yawa don inganta shi, ba kamar ƙullin dandali da aka raba ko dogaro na waje ba. Wannan batu yana rufe takamaiman ma'aunan da suke cikin matakin bita: lokaci zuwa bita ta farko,
girman pull request, ƙidayar zagayen bita, da rabon nauyin masu bita, da yadda ake amfani da su don inganta saurin bita ba tare da sadaukar da ainihin fa'idar inganci da bita take nufin bayarwa ba.

Haɗarin da wannan batu ya fi lura da shi shi ne wanda littafin nan bai rufe kai tsaye ba tukuna: ingantawa don saurin bita na iya lalata ingancin bita a shiru idan aka yi ba da hankali ba. Tawagar da ta rage
lokaci zuwa bita ta farko rabi ta hanyar amincewa da komai da tambarin roba ta inganta ma'auni yayin da take lalata ainihin darajar al'adar. Kowace shawara a wannan batu an rubuta ta da wannan sasantawa a zuciya,
domin ma'aunan pull request suna cikin mafi sauƙin yaudara a littafin nan ta hanyar da take yi wa allon bayanai kyau yayin da take sa lambar da ke ƙasa ta yi muni a bayyane.

Ga manyan tawagogi, ma'aunan bita suna bayyana matsalolin daidaita nauyi da ba a ganinsu: ƙaramin adadin manyan injiniyoyi da suke shanye kason nauyin bita da bai dace ba, takamaiman tawaga ko yankin lamba
da bita take tsayawa a kai kullum, ko tsarin pull request masu girma fiye da kima da suke sa cikakkiyar bita ta zama kusan ba zai yiwu ba ko da menene himmar mai bita. Waɗannan tsare-tsare suna taruwa a babban
sikeli fiye da yadda suke a ƙaramar tawaga, inda kowa zai iya ganin rashin daidaiton kai tsaye ba tare da buƙatar ma'auni don bayyana shi ba.

## Muhimman Ƙa'idoji

- **Lokaci zuwa bita ta farko yawanci shi ne babban lever, ba cikakkiyar bita kanta ba.** Yawancin jinkiri yana fitowa ne daga pull request da yake jiran a duba shi, ba daga tattaunawar bita da take ɗaukar
  lokaci da zarar ta fara ba.
- **Ƙananan pull request ana bita su da sauri kuma sosai, ba da sauri kawai ba.** Girma wuri ne na leverage don sauri da inganci a lokaci guda.
- **Saurin bita da ingancin bita ba su saɓa wa juna ta atomatik ba, amma ana iya musayarsu ba da hankali ba.** Kare daga wannan musaya a fili.
- **Rashin daidaiton nauyin masu bita na kowa ne kuma yawanci ba a gani ba tare da ma'auni ba.** Ƙaramin adadin mutane sau da yawa suna shanye kason da bai dace ba.
- **Waɗannan ma'aunai suna fallasa ga haɗarin yaudarar tambarin roba.** Amincewa mai sauri ba tare da ainihin bincike ba tana lalata dukan manufar bita.

## Shawarwari

### Bi lokaci zuwa bita ta farko a matsayin ma'aunin sauri na farko

Auna tazarar daga buɗe pull request zuwa sharhi mai ma'ana na farko na mai bita ko amincewa, da na'ura ta atomatik daga dandalin sarrafa sigogi naka. Wannan yawanci shi ne babban mai ba da gudummawar lokacin jira
a cikin matakin bita (batu 2.5, batu 2.6), kuma inganta shi, ta hanyar ƙa'idodin sa wa mai bita aiki a bayyane, ayyukan sanarwa, ko tubalan lokacin bita da aka keɓe, yawanci yana samar da mafi girman ingantawa guda
ga cycle time gabaɗaya da tawaga take da ita.

### Bi girman pull request kuma ƙarfafa ƙananan canje-canje a fili

Auna layukan da aka canza ko fayiloli da aka taɓa a kowace pull request, ka ɗauki girman matsakaici mai girma kullum a matsayin alama da ta cancanci magancewa kai tsaye. Ƙananan pull request ana bita su da
sauri, ana bita su sosai (mai bita zai iya riƙe canjin gaba ɗaya a kansa), kuma sun fi sauƙin mayarwa idan wani abu ya tafi ba daidai ba, wanda yake haɗuwa kai tsaye da ƙa'idar girman rukuni a bayan mitar tura
aiki a batu 2.10. Ƙarfafa raba manyan canje-canje zuwa jerin ƙananan pull request da za a iya bita su daban a duk inda aikin ya ba da dama.

### Sa ido kan rabon nauyin masu bita a fili

Bi adadin bita da kowane mutum ya kammala a taga mai birgima, ka kalli musamman ƙaramin adadin mutane da suke shanye kason da bai dace ba. Wannan tsari na kowa ne, sau da yawa yana faɗuwa a kan manyan injiniyoyi
ko waɗanda aka fi amincewa da su, kuma yana haifar da ƙulli (samuwarsu tana iyakance throughput na bitar tawagar gabaɗaya) da haɗarin ƙonewa (batu 3.2 yana rufe ma'aunan jin daɗi dalla-dalla). Juya alhakin bita da gangan
maimakon barin shi ya taru ta tsohuwar hanya a kusa da duk wanda ya fi sauri amsawa.

### Kare daga haɗarin yaudarar tambarin roba a fili

Haɗa lokaci-zuwa-bita-ta-farko da siginar inganci: ƙimar lahani ko matsaloli da aka bi diddigin su zuwa canje-canje da aka amince da su ba tare da sharhin bita ba, ko ƙimar gyare-gyaren bayan haɗawa da ake buƙata ga lamba
da aka bita kwanan nan. Tawagar da ta inganta saurin bita ta amincewa ba tare da ainihin bincike ba ya kamata ta ga wannan shingen kariya yana lalacewa, wanda shi ne ainihin ƙa'idar haɗawa daga batu 1.2 da aka yi amfani da ita
ga wannan rukunin ma'auni. Kada ka bi saurin bita ba tare da wannan ma'aunin-adawa a gani ba.

### Yi amfani da ƙidayar zagayen bita don gano gogayya, ba don hukunta mutane ba

Adadin zagayen bita da pull request take wucewa kafin haɗawa na iya nuna gogayya ta gaske, bukatu marasa tabbas, saɓani game da hanya, tsammanin salo marasa daidaito, da ya cancanci bincike a matakin tsari. Ka guji amfani
da wannan lamba don hukunta marubuta ko masu bita ɗaiɗai kai tsaye; ƙidayar zagaye mai yawa ta fi sau da yawa alamar tsari ko sadarwa fiye da ta mutum, kuma ɗaukarta a matsayin katin ƙima na mutum yana haɗarin daidai zamewar
kimantawa da batu 1.1 yake gargaɗi a kai.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Ingantawa don lokaci zuwa bita ta farko kawai | Sigina mai sauri, mai bayyana, mai sauƙin sa wa na'ura | Zai iya ƙarfafa bita ta zahiri, ta tambarin roba idan ba a kare ba |
| Ingantawa don rage girman pull request kawai | Yana inganta sauri da cikakken bincike a lokaci guda | Ba duk aiki yake raba tsabta zuwa ƙananan ƙari ba |
| Juya nauyin bita daidai | Yana rage ƙulli da haɗarin ƙonewa | Zai iya rage saurin bita ga lamba ta musamman, mai wuyar bita da take buƙatar ƙwarewa ta musamman |
| Tara bita a hannun manyan injiniyoyi | Zurfin ƙwarewar yanki da ake amfani da ita da daidaito | Yana haifar da ƙulli da haɗarin ƙonewa a tsawon lokaci |

Babban saɓani shi ne **sauri da zurfin bincike**. Kowace dabara a wannan batu don saurin bita, amsa ta farko mai sauri, ƙananan pull request, nauyin masu bita da aka rarraba, tana ɗauke da haɗarin musayar ainihin bincike
idan an bi ta ba tare da shingen kariyar inganci da wannan batu ya ba da shawara ba. Warware saɓanin ta haɗa kowane ma'aunin sauri da siginar inganci, da aka bi a lokaci guda, don tawaga ta bambanta ingantawar tsari ta gaske
daga ma'aunin bita da yake lalacewa a shiru.

## Tambayoyin tattaunawa da tawagarka

1. **Menene ainihin lokacinmu zuwa bita ta farko, kuma nawa daga cycle time ɗinmu gabaɗaya matakin bita yake cinyewa?** Ɗauki lambar gaske maimakon dogara da ji; lokacin jiran bita yawanci ya fi yadda tawagogi suke
   tsammani, daidai domin yana da sauƙin raina lokacin da ake kashewa ana jira maimakon aiki.

2. **Menene matsakaicin girman pull request ɗinmu, kuma nawa daga jinkirin bitarmu zai ragu idan wannan girman ya sauko?** Manyan pull request suna da jinkirin bita da kuma suna da yiwuwar samun bita ta zahiri kawai
   domin mai bita ba zai iya riƙe duka a kansa a lokaci guda ba. Duba ainihin rarraba girmanku, ba matsakaici kawai ba.

3. **Nauyin bita ya taru a hannun ƙaramin adadin mutane, kuma me zai faru da throughput na bitarmu idan ɗayansu ba ya samuwa tsawon makonni biyu?** Wannan tambaya tana bayyana haɗarin ƙulli da na ƙonewa a lokaci guda.
   Ɗauki ainihin bayanan nauyin masu bita maimakon dogara da ji.

4. **Mun taɓa inganta ma'aunin saurin bita ta hanyar da, idan muka yi tunani, ta rage ainihin bincike?** Ku yi gaskiya a nan; wannan daidai haɗarin tambarin roba ne da wannan batu ya ambata, kuma yana da sauƙin zamewa
   cikinsa ba tare da wata shawara ta da gangan ba.

5. **Me ƙidayar zagayen bita mai yawa yawanci take nunawa a tawagarmu: saɓani na gaske, buƙatu marasa tabbas, ko tsammanin salo marasa daidaito?** Duba samfurin pull request masu ƙidayar zagaye mai yawa sosai ka gano ainihin
   tsarin, maimakon ɗauka cewa yana nuna rashin kyau ga marubuci ko mai bita.

6. **Muna da shingen kariyar inganci da aka haɗa da ma'aunan saurin bitarmu, ko muna bin sauri shi kaɗai?** Idan amsar gaskiya ita ce babu irin wannan shingen kariya, wannan gibi ya cancanci rufewa kafin a ƙara tura
   saurin bita, bisa ƙa'idar haɗawa ta batu 1.2.

## Mahangar Ɓangarori

**Sabon kamfani.** Bita sau da yawa tana da sauri ta asali da ƙaramar tawaga, wani lokaci kusan da sauri fiye da kima, bitar mai amincewa guda da ƙaramin bincike domin kowa yana amincewa da kowa. Haɗarin da za a lura
da shi yayin da tawaga take girma shi ne ingancin bita ya kasa girma tare da girman tawaga, domin amincewar da ba bisa ƙa'ida ba da ta yi aiki ga injiniyoyi biyar ba ta aiki ta atomatik ga hamsin.

**Ƙaramar sana'a.** Yawancin dandalin sarrafa sigogi suna ba da rahoton lokaci-zuwa-haɗawa da ƙididdigar ƙidayar bita a shirye; yi amfani da su maimakon gina na'ura ta musamman. Babban ladabin da ya cancanci ɗauka
shi ne lura ko nauyin bita ya taru a shiru a kan mutum ɗaya ko biyu yayin da tawaga ta girma.

**Babban kamfani.** Rashin daidaiton nauyin masu bita da ƙullalan ilimi na musamman suna da yawa musamman a nan, inda zurfin ƙwarewar yanki a tsarin mai muhimmanci zai iya tara alhakin bita a hannun ƙaramar ƙungiya
ko da menene girman tawaga. Saka jari a rabon ilimi da juya bita da gangan don yaɗa ƙwarewa, rage ƙulli da haɗarin bus-factor na ƙwarewar da take zaune a hannun mutane kaɗan.

**Gwamnati.** Tsarin bita a nan sau da yawa yana ɗauke da nauyin bin ƙa'ida tare da maƙasudan inganci, wanda zai iya sa pull request su fi girma kuma bita ta yi jinkiri ta ƙira. Inda ainihin buƙatun bin ƙa'ida suke
buƙatar cikakkiyar bita, mai da hankalin ƙoƙarin ingantawa a rage lokacin jira (sa wa mai bita aiki da sauri, rarrabewa mafi bayyana) maimakon sadaukar da zurfin bitar kanta, kuma rubuta musayar a fili idan dole bincike
ya kasance mai nauyi saboda dalilan ƙa'ida.

## Misalai

**Babban kamfani.** Ƙungiyar injiniya ta wani kamfanin tsaron yanar gizo ta gano cewa ƙaramin adadin manyan injiniyoyi suna kammala fiye da 40% na dukan bitar lamba a ƙungiya ta mutane ɗari biyu, rashin daidaito da ba wanda
ya auna kai tsaye har sai da aka ɗauko bayanan nauyin masu bita. Wannan taruwa ƙulli ne, domin samuwar waɗannan injiniyoyi tana iyakance throughput na bita ga dukan ƙungiya, kuma haɗarin ƙonewa ne da binciken jin ra'ayi
ya yi alama daban (batu 3.2). Ƙungiyar ta gabatar da shirin juya bita mai tsari tare da zaman rabon ilimi da aka nufa, kuma cikin rubu'i biyu nauyin bita ya yaɗu a faɗin ƙungiya mafi girma sosai, da lokaci zuwa bita ta
farko yana inganta a matsayin sakamakon kai tsaye na rage ƙulli.

**Gwamnati.** Tawagar injiniya ta hukumar haraji, da take ƙarƙashin matsin inganta saurin isarwa, ta kafa maƙasudin rage lokaci zuwa bita ta farko rabi. Cikin rubu'i guda an cim ma maƙasudin, amma binciken inganci da ya
biyo baya ya gano tsalle mai kaifi a pull request na gyaran lahani bayan haɗawa, wanda ya taru a canje-canje da aka amince da su da sharhi guda, gajere. Gyaran tawagar ya haɗa maƙasudin saurin da shingen kariyar inganci
a fili, ƙimar gyare-gyaren bayan haɗawa da ake buƙata cikin makonni biyu na bita, kuma ta sake horar da tawagar kan abin da bita mai ma'ana take buƙata, ta dawo da ainihin bincike yayin da take ci gaba da mafi yawan
ingantawar saurin da ta fito daga mafi kyawun sa wa mai bita aiki da ƙananan pull request.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar ma'aunan bita da aka sarrafa da kyau ita ce isarwa da sauri ba tare da sadaukar da inganci ba, haɗin da ba kasafai ba: yawancin ingantawar isarwa suna musayar sauri da haɗari a wani wuri, amma ingantawar matakin bita,
ƙananan pull request, mafi kyawun rabon nauyi, amsa ta farko mafi sauri, suna inganta duka biyun a lokaci guda idan aka bi su da shingen kariyar inganci da wannan batu ya ba da shawara. Misalin kamfanin tsaron yanar gizo
na sama na yau da kullum ne: gyara ƙulli ya inganta sauri yayin da ingancin bita, idan wani abu, ya inganta yayin da ƙwarewa ta yaɗu sosai.

Cikakken farashin mallaka ƙanƙanta ne: yawancin waɗannan ma'aunai suna zuwa kai tsaye daga bayanan dandalin sarrafa sigogi da ake da su da ƙarancin ƙarin na'ura, kuma sauye-sauyen tsarin da suke nunawa, juya bita,
ƙarfafa ƙananan pull request, suna cin ladabi galibi ba jarin kayan aiki ba.

## Mummunan Halaye da Tarkuna

- **Inganta lokaci zuwa bita ta farko ba tare da shingen kariyar inganci da aka haɗa ba:** yana gayyatar amincewar tambarin roba da take lalata manufar bita.
- **Watsi da taruwar nauyin masu bita:** yana haifar da ƙulli da haɗarin ƙonewa da suke zama ba a gani har sai an auna.
- **Ɗaukar ƙidayar zagayen bita a matsayin katin ƙima na mutum:** sau da yawa alamar tsari ko sadarwa ce fiye da ta mutum.
- **Karɓar manyan pull request kullum a matsayin ba za a iya kauce musu ba:** yawancin manyan canje-canje za a iya raba su fiye da yadda tawagogi suke tsammani da farko.
- **Amfani da zurfin bita iri ɗaya ba tare da la'akari da haɗarin canji ba:** yana ɓata bincike a kan canje-canje masu ƙarancin haɗari yayin da mai yiwuwa ba a bincika masu babban haɗari sosai ba.
- **Auna saurin bita amma ba a taɓa bincika ko ainihin bincike ya ragu tare da shi ba:** hanya mafi yawa guda da wannan rukunin ma'auni ake yaudara ba da gangan ba.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba a bin ma'aunan bita; rabon nauyin bita da girman pull request ba a gani.
- **Mataki na 2, Haɓakawa:** Wasu bayanan saurin bita suna wanzuwa daga abubuwan da dandali ya saba bayarwa, amma babu shingen kariyar inganci kuma babu sarrafa nauyin masu bita mai aiki.
- **Mataki na 3, Daidaitawa:** Ana bin lokaci zuwa bita ta farko, girman pull request, da nauyin masu bita da daidaito, da shingen kariyar inganci a fili da aka haɗa da ingantawar sauri.
- **Mataki na 4, Gudanarwa:** Ana sake daidaita nauyin masu bita da gaske ta juyawa da rabon ilimi; ana bincika tsarin ƙidayar zagaye a matakin tsari maimakon na mutum.
- **Mataki na 5, Tsarawa:** Ma'aunan matakin bita kai tsaye suna sanar da jarin tsari, kuma ƙungiyar za ta iya nuna ingantawa a lokaci guda a saurin bita da sakamakon inganci da suka shafi bita a tsawon lokaci mai ɗorewa.

## Ra'ayoyin tattaunawa

1. Menene matsakaicin lokacinmu zuwa bita ta farko yanzu, kuma ina wannan lokaci yake tafiya gaske?
2. Nauyin bitarmu ya taru a hannun ƙaramin adadin mutane, kuma menene haɗarin idan ɗayansu ba ya samuwa?
3. Mun taɓa inganta saurin bita da asarar ainihin bincike, ko da ba da gangan ba?
4. Menene matsakaicin girman pull request ɗinmu, kuma nawa ƙanƙanta yawancin canje-canje za su iya zama a zahiri?
5. Muna ɗaukar ƙidayar zagayen bita mai yawa a matsayin sigina ta tsari ko hukunci na mutum?

## Muhimman Abubuwan Koyo

- **Lokaci zuwa bita ta farko** yawanci shi ne babban lever guda a cikin matakin bita, fiye da tsawon tattaunawar bita kanta.
- **Ƙananan pull request** suna inganta saurin bita da cikakken bincike a lokaci guda.
- **Rashin daidaiton nauyin masu bita** na kowa ne kuma yawanci ba a gani ba tare da aunawa kai tsaye ba; yana haifar da ƙulli da haɗarin ƙonewa.
- Haɗa kowane ma'aunin saurin bita da **shingen kariyar inganci** a fili don kama haɗarin yaudarar tambarin roba da wannan rukunin ma'auni ya fi fuskanta.
- Yi amfani da **ƙidayar zagayen bita** don gano gogayya ta matakin tsari, ba don hukunta marubuta ko masu bita ɗaiɗai ba.

## Majiyoyi da Ƙarin Karatu

- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (ayyukan bitar lamba da alaƙarsu da aikin isarwa).
- Binciken *Modern Code Review* na Alberto Bacchelli da Christian Bird (nazarin gwaji na ayyukan bitar lamba a babban sikeli).
- *Peer Reviews in Software: A Practical Guide*, na Karl E. Wiegers (tsara tsarin bita da musayarsa).
- *The Principles of Product Development Flow*, na Donald G. Reinertsen (tunanin girman rukuni da aka yi amfani da shi ga girman pull request).
