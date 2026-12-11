# 4.4 Nazarin tsaye da ma'aunan code smell

## Bayani da Dalili

Kayan **[nazarin tsaye (static analysis)](https://en.wikipedia.org/wiki/Static_program_analysis)** suna bincika lambar tushe ba tare da aiwatar da ita ba, suna yin alama ga tsarin da aka sani yana da alaƙa da lahani, raunin tsaro, ko matsalolin kulawa: lamba da ba za a iya isa gare ta ba, albarkatu da ba a rufe ba, sauyin nau'i mai shakku, dabaru da aka maimaita,
da babban rukunin **code smells**, tsarin tsari da ba lallai ba ne kurakurai amma suna sa lamba ta fi wuyar fahimta, gwadawa, ko canzawa cikin aminci. Nazarin tsaye shi ne matakin atomatik, mai ci gaba a ƙarƙashin ma'aunan da aka nufa fiye da na sauran batutuwan wannan sashe, yana gudana a kowane commit yana bayyana matsaloli a lokacin da aka shigar da su
maimakon jiran bincike na lokaci-lokaci.

Babban damuwar wannan batu ita ce gibi tsakanin abin da kayan nazarin tsaye suke ba da rahoto da abin da yake da muhimmanci gaske. Kayan aiki na iya yin alamar dubban binciken a babban lamba, kuma adadin binciken kaɗai ma'auni ne mara kyau, domin yana haɗa abubuwan da suka fi son salo marasa muhimmanci da ainihin haɗari mai tsanani, kuma za a iya rage shi ta danne (suppression) cikin sauƙi
kamar ta gyara na gaske. Ƙimar nazarin tsaye ba ta zuwa daga ƙidayar binciken tsantsa ba amma daga yadda ƙungiya take rarrabe tsanani, hana koma baya, da ƙin jarabar ɗaukar hukuncin kayan aikin a matsayin maye gurbin bitar ɗan adam maimakon cikawarta.

Ga manyan tawagogi, nazarin tsaye ita ce hanya ɗaya mai amfani ta tilasta tushen ingancin lamba da tsaftar tsaro a cikin lamba da ta fi girma fiye da yadda kowace tawaga za ta iya bita gaba ɗaya da hannu. Ƙungiyoyin babban kamfani da gwamnati, da sau da yawa suke fuskantar buƙatun bin ƙa'ida game da ayyukan rubuta lamba mai tsaro, suna dogara da nazarin tsaye
a matsayin shaida da aka rubuta, wadda za a iya dubawa cewa an yi amfani da tushen bincike da daidaito, ba kawai lokacin da mai bita ɗan adam ya lura da matsala ba.

## Muhimman Ƙa'idoji

- **Ƙidayar binciken tsantsa ma'auni ne mara kyau shi kaɗai.** Yana haɗa abubuwa marasa muhimmanci da masu tsanani, kuma ana iya yaudararsa ta danne maimakon gyara na gaske.
- **Rarraba tsanani ya fi yawa muhimmanci.** Ƙaramin adadin binciken masu tsanani ya cancanci kulawa fiye da babban adadin marasa muhimmanci.
- **Nazarin tsaye yana cika bitar ɗan adam; ba ya maye gurbinta.** Kayan aiki suna kama tsari; ba sa fahimtar niyya ko mahallin kasuwanci.
- **Alkiblar "sababbin matsaloli da aka shigar" ta fi yiwuwar aiki a kai fiye da jimlar jerin da ya taru.** Tana gaya maka ko ayyukan yanzu suna inganta ko suna komawa baya.
- **Kuskuren tabbatacce (false positives) suna lalata amincewa da kayan aikin.** Ƙimar kuskuren tabbatacce da ba a sarrafa ba tana sa tawagogi su yi watsi da binciken gaba ɗaya, har da na gaske.

## Shawarwari

### Bi binciken da aka auna ta tsanani, ba ƙidaya tsantsa ba

Saita kayan nazarin tsayenka don rarraba binciken ta tsanani (mai tsananin gaske, babba, matsakaici, ƙarami, ko makamancin ma'auni), ka bi alkiblar da aka auna ta tsanani maimakon jimillar lamba mai lebur. Lamba da take da sifili na binciken mai tsananin gaske da shawarwarin salo ƙanana ɗari biyar tana cikin yanayi daban nesa da wadda take da hamsin na
masu tsananin gaske kuma babu matsalolin salo kwata-kwata, kuma ƙidaya tsantsa tana ɗaukar waɗannan a matsayin kusan daidai alhali ba haka ba ne.

### Sa ƙofa kan sabbin binciken da aka shigar, ba duk jerin tarihi da ya taru ba

Yawancin lambobi da aka kafa suna ɗauke da jerin binciken tarihi da suka riga ayyukan yanzu kuma gyara su duka a lokaci guda zai yi tsada sosai. Maimakon toshe duk aiki har sai an share duk jerin, sa ƙofar CI a kan ko wani canji na musamman yana gabatar da sabbin bincike sama da iyakar tsanani da aka amince da ita, yana bari jerin ya ragu a hankali ta kulawa ta yau da kullum yayin da
yake hana ƙarin taruwa. Wannan bambanci yana kama da shawarar tushen coverage na batu 4.2: kare daga koma baya maimakon neman gyara mara gaskiya, na duka a lokaci guda.

### Sarrafa ƙimar kuskuren tabbatacce a fili

Duba samfurin binciken lokaci-lokaci, musamman kowane rukuni mai yawan gaske, ka duba nawa kuskuren tabbatacce ne na gaske, lamurran da kayan aikin ya yi alama ga tsarin da ba matsala ba ne a mahalli. Daidaita saitin ƙa'idoji don danne rukunin ƙa'idoji masu hayaniya, marasa daraja musamman, maimakon barin tawagogi su ɓullo da al'adar watsi da fitarwar kayan aikin gaba ɗaya domin
yawancinta hayaniya ce. Ƙimar kuskuren tabbatacce mai girma, wadda ba a sarrafa ta ba, ita ce hanya mafi sauri guda ta lalata sunan shirin nazarin tsaye.

### Yi amfani da binciken nazarin tsaye a matsayin buƙatar bita, ba hukunci na atomatik ba

Ko da bincike na halal, ba kuskuren tabbatacce ba, ba koyaushe yake buƙatar gyara na atomatik, na tilas ba; wasu tsarin da aka yi wa alama abin karɓa ne bisa takamaiman mahalli da kayan aikin ba zai iya gani ba. Gina tsari mai sauƙi don ɗan adam ya bita ya ko dai gyara ko ya yafe, a fili, bincike da dalili da aka rubuta, maimakon ko dai tilasta kowane bincike a matsayin
na tilas a makance ko ba da damar danne shiru, ba tare da takarda ba da ke lalata ƙimar kayan aikin a tsawon lokaci.

### Haɗa nazarin tsaye da sauran ma'aunan ingancin lamba na wannan sashe

Binciken nazarin tsaye, makin sarƙaƙiya (batu 4.1), da bayanan hotspot (batu 4.3) shaidu ne masu cika juna, ba ma'aunai masu gasa ba. Fayil mai babban taruwar binciken nazarin tsaye da ba a warware ba wanda kuma hotspot ne na churn-sarƙaƙiya ɗan takara ne mai ƙarfi musamman don kulawa da aka fifita, domin sigina masu zaman kansu da yawa suna haɗuwa a kan ƙarshe ɗaya.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Ƙidayar binciken tsantsa a matsayin ma'auni | Mai sauƙin ba da rahoto | Yana haɗa abubuwa marasa muhimmanci da masu tsanani; ana yaudararsa cikin sauƙi ta danne |
| Alkibla da aka auna ta tsanani | Yana nuna ainihin haɗari daidai | Yana buƙatar kula da rarraba tsanani a ci gaba |
| Ƙofa kan duk jerin tarihi | Yana ƙara tsaftar lamba a ƙarshe | Sau da yawa ba mai yiwuwa ba ne ga lambobin da aka kafa; zai iya dakatar da duk aiki |
| Ƙofa kan sabbin bincike kawai | Mai amfani, yana hana koma baya, yana bari jerin ya ragu a hankali | Matsalolin tarihi suna dawwama da tsawo ba tare da shirin gyara da gangan ba |

Babban saɓani shi ne **cikawa da amfani**. Manufar nazarin tsaye da take buƙatar warware duk jerin tarihi kafin kowane sabon aiki ya ci gaba tana da cikawa amma yawanci ba mai yiwuwa ba ce ga kowace lamba mai tarihi na gaske, kuma tawagogi ƙarƙashin wannan matsin lamba suna son danne binciken gaba ɗaya maimakon gyara su gaske. Warware saɓanin ta sa ƙofa da tsauri kan sabbin bincike kawai yayin gudanar
da ƙoƙarin gyara daban, da aka yi da saurin da aka nufa, a kan jerin tarihi, da aka fifita ta amfani da dabarun tsanani da kwatantawa da wannan batu da batu 4.3 suke ba da shawara.

## Tambayoyin tattaunawa da tawagarka

1. **Muna bin alkibla da aka auna ta tsanani, ko jimillar ƙidayar binciken tsantsa kawai?** Ɗauki ainihin allon bayananku ka duba; ƙidayar tsantsa ta kowa ce ta asali a kayan aiki da yawa kuma sau da yawa tana buƙatar saiti da gangan don bayyana tsanani da kyau maimakon haka.

2. **Menene jerin binciken tarihinmu na yanzu da ba a warware ba, kuma muna da shiri da gangan, da saurin da aka nufa don rage shi, ko yana taruwa ba tare da ƙarewa ba?** Jerin da ba a magance ba, yana girma a shiru na kowa ne kuma ya cancanci a ambace shi da gaskiya maimakon barinsa ba a bincika ba.

3. **Menene ƙimar kuskuren tabbatacce da muke kimantawa ga rukunan binciken mu mafi yawan gaske, kuma mun daidaita saitin ƙa'idoji a martani?** Idan ba ku taɓa duba wannan ba, ɗauki gungu na binciken daga rukunin ku mafi hayaniya ka kimanta da gaskiya nawa ne za a iya yin aiki a kansu gaske.

4. **Injiniyoyi a tawagarmu suna amincewa da binciken nazarin tsaye, ko sun koyi yin watsi da su domin hayaniya ta yi yawa a fitarwar?** Wannan tambayar tabbatar da zuciya ce kai tsaye, mai gaskiya da ta cancanci tambayar tawagar, domin kayan aikin da ake yin watsi da shi ba ya ba da ƙima ta gaske ko da menene ƙarfinsa a ka'ida.

5. **Yaya muke sarrafa binciken halal da tawaga ke ganin ya kamata a yafe masa bisa takamaiman mahalli?** Duba ko tsarinku yana mai da wannan shawara a bayyane, da takarda, ko yana faruwa ta danne shiru, ba tare da takarda ba da yake lalata siginar kayan aikin a tsawon lokaci.

6. **A ina binciken nazarin tsaye, makin sarƙaƙiya, da bayanan hotspot suke haɗuwa a kan fayil ko kayan aiki ɗaya?** Kwatanta waɗannan sigina uku a fili; haɗuwa a tsakanin ma'aunai masu zaman kansu da yawa siginar fifiko ce mafi ƙarfi fiye da kowanne guda shi kaɗai.

## Mahangar Ɓangarori

**Sabon kamfani.** Kayan nazarin tsaye mai sauƙi, kyauta da aka haɗa cikin CI tun daga farko inshora ce mai arha kuma tana kama ainihin matsaloli da wuri, kafin jerin tarihi ya sami damar taruwa. Kiyaye saitin ƙa'idoji a mai da hankali kan rukunoni masu daraja, ƙarancin hayaniya maimakon kunna kowace ƙa'ida da ake da ita nan take.

**Ƙaramar sana'a.** Yawancin muhallin harshe suna ƙunshe da kayan nazarin tsaye masu ƙarfi, kyauta; kunna shi a CI da saitin ƙa'idoji mai ma'ana yana buƙatar ƙaramin jari. Mai da hankali kan sa ƙofa kan sabbin bincike maimakon ƙoƙarin warware duk wani jerin da ya riga ya wanzu a lokaci guda.

**Babban kamfani.** Sarrafa ƙimar kuskuren tabbatacce da rarraba tsanani da gangan yana zama wajibi a wannan sikelin, domin kayan aiki da ba a daidaita shi da kyau ba yana samar da hayaniya mai yawa a tawagogi da yawa za a yi watsi da shi a duk ƙungiya. Saka jari a mai mallaka da aka keɓe don saitin kayan aikin nazarin tsaye kansa, kana ɗaukar daidaita ƙa'idoji a matsayin ladabi
mai ci gaba maimakon aikin saiti na lokaci ɗaya.

**Gwamnati.** Binciken nazarin tsaye, musamman masu alaƙa da tsaro, sau da yawa suna da alaƙa kai tsaye da buƙatun bin ƙa'ida da bincike. Kula da tsari da aka rubuta, da za a iya dubawa na yadda ake rarrabe, gyara, ko yafe binciken a hukumance da dalili da aka rubuta, domin wannan takardu kansu sau da yawa su ne abin da mai bincike na waje zai so gani.

## Misalai

**Babban kamfani.** Allon bayanan nazarin tsaye na wani kamfanin manhaja ya tara fiye da bincike dubu arba'in da ba a warware ba a duk lambarsa bayan shekaru da yawa ba tare da rarraba tsanani ba, adadi mai girma har injiniyoyi sun daina duba allon gaba ɗaya kusan. Sabuwar hanya ta rarraba binciken ta tsanani, ta gano cewa ƙasa da ɗari biyu ne masu tsananin gaske, ta sa ƙofar CI musamman kan sabbin bincike masu tsananin gaske da manya
yayin da take barin jerin ƙananan tsanani ya ragu a hankali ta kulawar lamba ta yau da kullum. Cikin watanni shida, binciken masu tsananin gaske sun ragu zuwa lambobi guda, kuma, mafi muhimmanci, bayanan bincike na injiniyoyi sun nuna sabunta amincewa da fitarwar kayan aikin yanzu da yake bayyana sigina mai sauƙin sarrafawa, mai yiwuwar aiki a kai gaske maimakon jerin da ya cika da yawa, da aka yi watsi da shi.

**Gwamnati.** Manufar tsaron sarkar samar da manhaja ta hukumar tsaro ta buƙaci nazarin tsaye da sifili na binciken da ba a warware ba kafin kowane saki, manufar da, a aikace, ta jawo tawagogin haɓakawa su danne yawan bincike, har da wasu matsalolin tsaro na gaske, kawai don cika wa'adin saki ƙarƙashin ƙofar duka-ko-babu da ba za a iya aiki da ita ba. Sabuwar manufa ta buƙaci sifili na sabbin binciken masu tsananin gaske
ko manya da kowane saki ya shigar, tare da shirin gyara da lokaci da aka rubuta, aka bi, ga jerin tarihi, wanda hukumar gudanarwar tsaro take dubawa a rubu'i. Wannan hanya mai amfani, a matakai ta mayar da ainihin bincike na tsaro ga sabuwar lamba kuma ta samar da ci gaba na gaske, mai aunuwa a kan jerin tarihi cikin watanni sha takwas, ba kamar manufar da ta gabata, wadda ba za a iya aiki da ita ba, wadda galibi ta samar da danne maimakon gyara na gaske.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar nazarin tsaye da aka sarrafa da kyau ita ce kama ainihin lahani da raunin tsaro kafin su isa production, a farashi nesa ƙasa da ƙoƙarin bitar ɗan adam daidai da zai buƙata ga irin wannan rufi. Misalin hukumar tsaro na sama yana nuna farashin yin wannan ba daidai ba: manufar duka-ko-babu da ba za a iya aiki da ita ba ta rage ainihin bincike na tsaro
a zahiri ta hanyar jawo danne, akasin niyyarta.

Cikakken farashin mallaka ya ƙunshi kayan aikin kansa, sau da yawa kyauta ko mai arha ga muhallin harshe na kowa, da ladabin ci gaba na rarraba tsanani, sarrafa kuskuren tabbatacce, da shirin gyara jerin tarihi. Wannan ladabi mai ci gaba, fiye da kayan aikin kansa, shi ne yake ƙayyade ko shirin nazarin tsaye yana ba da ƙima ta gaske, ta amincewa ko yana lalacewa zuwa hayaniyar da aka yi watsi da ita.

## Mummunan Halaye da Tarkuna

- **Ɗaukar ƙidayar binciken tsantsa a matsayin ma'auni:** yana haɗa abubuwa marasa muhimmanci da masu tsanani kuma ana yaudararsa cikin sauƙi ta danne.
- **Buƙatar warware duk jerin tarihi kafin kowane sabon aiki ya ci gaba:** yawanci ba mai yiwuwa ba ne kuma yana jawo danne maimakon gyara na gaske.
- **Watsi da ƙimar kuskuren tabbatacce:** matakin hayaniya da ba a sarrafa ba yana sa tawagogi su yi watsi da fitarwar kayan aikin gaba ɗaya, har da ainihin bincike.
- **Danne binciken halal shiru, ba tare da takarda ba:** yana lalata siginar kayan aikin kuma ba ya bar hanyar bincike don bin ƙa'ida.
- **Ɗaukar binciken nazarin tsaye a matsayin hukunci na atomatik ba tare da bitar ɗan adam ba:** yana rasa mahallin da kayan aiki ba zai iya gani ba.
- **Ba a taɓa kwatanta binciken da bayanan sarƙaƙiya da hotspot ba:** yana rasa siginar fifiko mafi ƙarfi da shaida mai haɗuwa take bayarwa.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba a gudanar da nazarin tsaye, ko binciken suna taruwa ba a sarrafa su ba tare da rarraba tsanani ko bin alkibla ba.
- **Mataki na 2, Haɓakawa:** Wasu nazarin tsaye yana gudana a CI, amma rarraba tsanani bai da daidaito kuma ba a sarrafa ƙimar kuskuren tabbatacce ba.
- **Mataki na 3, Daidaitawa:** Ana auna binciken ta tsanani kuma CI yana sa ƙofa kan sabbin bincike masu tsananin gaske da manya, a duk ƙungiya.
- **Mataki na 4, Gudanarwa:** Ana daidaita ƙimar kuskuren tabbatacce a fili, jerin tarihi yana da shirin gyara da aka rubuta, da aka yi da saurin da aka nufa, kuma yafewa suna bayyane da aka rubuta.
- **Mataki na 5, Tsarawa:** Ana kwatanta binciken nazarin tsaye, bayanan sarƙaƙiya, da hotspot akai-akai don fifita jari, kuma ƙungiyar za ta iya nuna takamaiman ingantawar lahani ko tsaro da aka danganta ga shirin.

## Ra'ayoyin tattaunawa

1. Menene alkiblar da aka auna ta tsanani ta yanzu, kuma tana inganta ko tana lalacewa?
2. Yaya girman jerin binciken tarihinmu, kuma muna da shiri da gangan don rage shi?
3. Menene ƙimar kuskuren tabbatacce da muke kimantawa ga rukunin binciken mu mafi hayaniya?
4. Injiniyoyin tawagarmu suna amincewa ko suna watsi da fitarwar nazarin tsayenmu a yanzu?
5. A ina binciken nazarin tsaye suke haɗuwa da bayanan sarƙaƙiya ko hotspot a lambarmu?

## Muhimman Abubuwan Koyo

- Bi **alkibla da aka auna ta tsanani**, ba ƙidayar binciken tsantsa ba, wadda take haɗa abubuwa marasa muhimmanci da masu tsanani.
- Sa ƙofar CI kan **sabbin binciken da aka shigar**, ba duk jerin tarihi ba, don hana koma baya ba tare da neman gyara mara gaskiya na duka a lokaci guda ba.
- Sarrafa **ƙimar kuskuren tabbatacce** a fili; hayaniyar da ba a sarrafa ba tana lalata amincewa da kayan aikin kuma tana jawo a yi watsi da binciken gaba ɗaya.
- Ɗauki binciken a matsayin **buƙatar bitar ɗan adam**, da yafewa a fili, da aka rubuta, ba hukunci na atomatik ko danne shiru ba.
- Kwatanta nazarin tsaye da **bayanan sarƙaƙiya da hotspot** (batutuwa 4.1, 4.3) don shaida mai haɗuwa, mafi ƙarfin fifiko.

## Majiyoyi da Ƙarin Karatu

- *Static Program Analysis*, na Anders Møller da Michael I. Schwartzbach (tushen ka'ida da aiki na dabarun nazarin tsaye).
- Jagorar OWASP kan gwajin tsaron aikace-aikace na tsaye (SAST), ɓangare na mafi faɗin albarkatun OWASP Foundation kan ayyukan haɓaka manhaja mai tsaro.
- *Refactoring: Improving the Design of Existing Code*, na Martin Fowler (kundin code smell da yawancin kayan nazarin tsaye suke ɗauka daga gare shi).
- *Working Effectively with Legacy Code*, na Michael Feathers (sarrafa jerin matsalolin inganci na tarihi a lamba da aka kafa).
