# 7.3 Haɗarin ƙara ma'auni da raunin inganci

## Bayani da Dalili

Wannan batu yana ambaton, kai tsaye kuma musamman, hanyoyin gazawa biyu da batu 7.1 ya yi gargaɗi cewa dukan tsarin wannan littafi dole ne ya kare daga gare su yayin da ci gaban da AI ke taimakawa yake zama al'ada: **ƙara ma'auni (metric inflation)**, lambobi suna hauhawa ba tare da ƙima ta gaske mai dacewa ba, da **raunin inganci (quality dilution)**, raguwar ingancin lamba a hankali da take wuce ikon masana'antar na yanzu na ganowa ta hanyar ayyukan bita da gwaji da suke wanzuwa. Waɗannan ba sababbin rukunin haɗari ba ne da wannan littafi bai riga ya ambata ba, ƙara ma'auni shi ne dokar Goodhart ta batu 1.2 da yaudarar sauyawa ta batu 1.2 an yi amfani da su a sikeli, kuma raunin inganci shi ne gibin ingancin coverage na batu 4.2 da damuwar lahani da suka tsere ta batu 5.1, duka sun ƙaru.
Abin da ke sabo shi ne saurin da sikelin da AI ta samarwa za ta iya samar da hanyoyin gazawa biyun a lokaci guda, da sauri fiye da yadda yawancin shingen kariya na ƙungiyoyi da suke wanzuwa aka tsara su don kamawa.

Takamaiman tsarin da wannan batu yake damuwa da shi mai dabara ne: lambar da AI ta samar sau da yawa tana kama da daidai. Tana bin al'adun sananne, tana amfani da sunayen masu canji masu ma'ana, kuma tana wuce karatun waje da aminci fiye da lambar mutum da aka rubuta ba tare da kulawa ba, daidai domin an horar da ita a kan babbar tarin lamba da ta yi kama da daidai. Wannan yana sa lahani da AI ta samar su fi wuyar kamawa ga mai bita ɗan adam ta nau'in bita na daidaita tsari, "wannan yana kama da daidai?",
da take kama kwari da yawa da mutum ya gabatar, domin sigar da AI ta samar an inganta ta musamman, ta ma'anar ƙididdiga, don ta yi kama da daidai ko da kuwa ba daidai ba ce a zahiri.

Ga manyan tawagogi, haɗarin wannan batu yana taruwa da sikeli ta hanyar da ya kamata ta damu ƙungiyoyin babban kamfani da gwamnati musamman: ƙara ma'auni a gomman tawagogi a lokaci guda zai iya samar da siginar ƙarya ta duk ƙungiya ta ingantaccen samarwa da take ɗaukar lokaci mai yawa da nazari don warwarewa, daidai kamar yadda misalin kamfanin fasahar kuɗi na batu 7.1 ya nuna. Raunin inganci da ya wuce ikon ganowa ya fi tsanani har ma a yanayin da ake sarrafawa, masu mahimmancin aminci, ko amincewar jama'a, inda farashin lahani da ba a gano ba da ya isa production yake da sakamako fiye da damuwar injiniya ta nan take.

## Muhimman Ƙa'idoji

- **Ƙara ma'auni da raunin inganci nau'ikan haɗari ne da suka ƙaru da wannan littafi ya riga ya ambata**, ba cikakkun sababbin rukunai ba; shingen kariya da suke wanzuwa har yanzu suna aiki, amma suna buƙatar aiki da ƙarfi.
- **Halin "yana kama da daidai" na lambar da AI ta samar yana sa ya fi wuyar bitar daidaita tsari ta ɗan adam ta kama lahani masu dabara.** Wannan haɗari ne daban da kuskuren ɗan adam na yau da kullum.
- **Saurin wannan sauyi zai iya wuce ikon ƙungiya na daidaita shingen kariyarta**, yana haifar da taga bayyanawa ta gaske, mai iyakacin lokaci.
- **Ma'aunan inganci da suke wanzuwa (Sashe na 4) har yanzu suna da daraja amma suna iya buƙatar sake daidaitawa**, ba maye gurbi ba, bisa wannan sabon bayanin haɗari.
- **Ikon ganowa kansa yana buƙatar jari da gangan**, domin ayyukan bita da gwaji da wannan littafi ya rufe an tsara su kafin wannan takamaiman haɗari ya wanzu a wannan sikelin.

## Shawarwari

### Sake daidaita ƙimar gazawar canji da iyakokin lahani da suka tsere ga aikin da AI ta yi yawa a ciki

Inda tawaga ko yankin lamba ya ɗauki taimakon AI sosai, yi amfani da bin diddigin da aka auna ta tsanani na batu 2.10 da batu 5.1 da ƙarin hankali, aƙalla har sai ƙungiyarka ta gina isasshiyar shaida (batu 7.2) don sanin ko alaƙar tarihi tsakanin waɗannan ma'auni da ainihin haɗari har yanzu tana riƙe ba tare da canji ba ga aikin da AI ke taimakawa musamman. Ɗauki wannan sake daidaitawa a matsayin matsayi na ɗan lokaci, na tara shaida, ba zato na dindindin, wanda ba a bincika ba a kowace hanya ba.

### Saka jari musamman a ikon ganowa da yake tsayayya wa matsalar "yana kama da daidai"

Bitar lamba ta gargajiya, wadda take dogara sosai a kan gane tsarin mai bita na abin da yake kama da daidai, tana da rauni musamman a kan lambar da AI ta samar mai kama da mai ma'ana amma ba daidai ba a hankali. Saka jari mafi yawa daidai gwargwado a hanyoyin ganowa da ba sa dogara da daidaita tsari na gani: [gwajin mutants (mutation testing)](https://en.wikipedia.org/wiki/Mutation_testing) (batu 4.2), wanda yake gwada ainihin halayya maimakon kamanni, da gwaji bisa dukiya ko invariant, wanda yake tabbatar da daidaiton ma'ana maimakon kamannin sama, duka suna zama mafi daraja ba daidai ba musamman saboda wannan sauyi.

### Kula da ƙara ma'auni a duk bututun isarwa, ba kawai a lokacin samar da lamba ba

Ƙara ma'auni daga ci gaban da AI ke taimakawa ba ya takaita ga matakin rubuta lamba; yana iya yaɗuwa ta duk sarkar cycle time (batu 2.6): yawan pull request da AI ta samar zai iya ƙara ma'aunan throughput na pull request (batu 2.9) ko da siginar mai amfani da aka tsara ma'aunin don kamawa, ainihin throughput na tawaga, yana tsaye ko ma yana raguwa da zarar an lissafa nauyin bita da farashin gyara yadda ya kamata. Duba duk saitin ma'aunanka don wannan tsarin yaɗuwa, ba kawai mafi bayyana, ma'aunan da suke da alaƙa kai tsaye da AI ba.

### Gina tsarin sake daidaitawa a bayyane, mai iyakacin lokaci maimakon matsayi na dindindin na shakku

Ƙarin bincike da wannan batu yake ba da shawara ya dace a lokacin ɗauka mai aiki da rashin tabbaci, amma bai kamata ya zama harajin dindindin, wanda ba a bincika ba a kan aikin da AI ke taimakawa har abada ba. Yayin da ƙungiyarka take gina ainihin shaida ta ladabin auna na batu 7.2, sake duba iyakoki da shingen kariya bisa abin da shaidar take nunawa gaske, tsaurara ƙari inda aka tabbatar da haɗari, sassauta inda ba a tabbatar ba, maimakon ko dai yin watsi da haɗarin gaba ɗaya ko ɗaukar kowace lambar da AI ke taimakawa da shakku na dindindin, marar bambanci ba tare da la'akari da shaida da take taruwa ba.

### Sadar da wannan haɗari a bayyane maimakon ɗaukar shi a matsayin dalilin tsayayya wa ɗaukar AI

Tsara jagorar wannan batu a matsayin sarrafa haɗari ga sabon ƙarfi mai daraja gaske, ba hujja a kan ci gaban da AI ke taimakawa gabaɗaya ba. Ƙungiyar da take sadar da waɗannan takamaiman haɗari, da aka ambata a bayyane kuma tana gina shingen kariya daidai gwargwado a kansu, daidai kamar yadda wannan littafi yake ba da shawara ga kowane ma'auni da fasaha da ya rufe, tana ɗaukar taimakon AI cikin aminci da ɗorewa fiye da wadda ko dai take yin watsi da haɗarin ko ta ɗauke shi a matsayin dalilin tsayayyar gama-gari ga saitin kayan aiki masu amfani gaske.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Babu sake daidaitawa, ɗaukar aikin da AI ke taimakawa daidai da lambar mutum | Mai sauƙi, babu canjin tsari | Yana rasa bayanin haɗari mafi girma da shaida ta nuna |
| Ƙarin bincike na gama-gari, na dindindin ga duk lambar da AI ke taimakawa | Yana ƙara rage haɗari na gajeren lokaci | Haraji mara ɗorewa a kan ƙarfi mai daraja gaske; yana watsi da shaida mai taruwa |
| Sake daidaitawa mai iyakacin lokaci, bisa shaida | Yana daidaita sarrafa haɗari da ɗauka mai ɗorewa | Yana buƙatar ladabin auna mai ci gaba (batu 7.2) don sanin lokacin sassauta bincike |
| Jari a hanyoyin ganowa masu tsayayya wa lahani na "yana kama da daidai" | Yana magance sabon haɗarin kai tsaye kuma na dindindin | Yana buƙatar jari na farko a kayayyakin gwajin mutants da na bisa dukiya |

Babban saɓani shi ne **taka tsantsan da saurin ɗauka**. Taka tsantsan mai yawa, na dindindin yana ɓata yawancin ƙimar ci gaban da AI ke taimakawa ta gaske; rashin isasshen taka tsantsan yana haɗarin ƙara ma'auni da raunin inganci da wannan batu ya ambata, mai yiwuwa a sikeli mai girma kafin a gano. Warware saɓanin ta hanyar da wannan batu yake ba da shawara, mai iyakacin lokaci, bisa shaida: ƙarin bincike yanzu, an daidaita ƙasa ko sama yayin da ainihin shaida daga ladabin auna na batu 7.2 take taruwa, maimakon ko dai manufa ta gama-gari ta dindindin ko zato da ba a bincika ba cewa babu abin da ya canza.

## Tambayoyin tattaunawa da tawagarka

1. **Mun sake daidaita iyakokin ƙimar gazawar canji ko lahani da suka tsere ga aikin da AI ta yi yawa a ciki, ko muna amfani da iyakokin zamanin kafin AI ba tare da canji ba?** Idan ba a canza ba, tattauna ko wannan yana nuna shawara da aka yi da gangan, bisa shaida ko rashin kulawa ga tambayar kawai.

2. **Muna da hanyoyin ganowa, kamar gwajin mutants, da ba sa dogara da daidaita tsari na gani na mai bita, ko tsarin bitarmu ya dogara gaba ɗaya a kan idanun ɗan adam da suke kimanta ko lamba "tana kama da daidai"?** Wannan takamaiman rauni ne da wannan batu ya gano; tantance ikon ganowarku na yanzu a kansa da gaskiya.

3. **Ƙara ma'auni ya yaɗu fiye da matakin rubuta lamba zuwa ma'aunan pull request ko tura aikinmu, kuma za mu lura a yanzu idan ya yaɗu?** Bi duk sarkar cycle time ɗinku kuna neman wannan tsarin yaɗuwa, ba kawai mafi bayyanar wurin asali ba.

4. **Ƙarin binciken lambar da AI ke taimakawa na yanzu, idan akwai, an gina shi bisa shaida da ta taru, ko tsoho ne da ba a bincika ba, marar iyaka da ba a taɓa sake la'akari da shi ba?** Tattauna wace shaida za ta buƙaci taruwa kafin ku yi la'akari da sassauta ko ƙara tsaurara shingen kariya na yanzu.

5. **Yaya muke sadar da haɗarin wannan batu a cikin gida: a matsayin dalilin taka tsantsan da shingen kariya daidai gwargwado, ko a matsayin hujja ba ta fili ba a kan ɗaukar AI gabaɗaya?** Ku yi gaskiya game da yadda wannan tattaunawa take sauka a tawagarku, domin saƙon da aka karɓa a matsayin tsayayyar gama-gari da wuya yake samar da martani daidai gwargwado, bisa shaida da wannan batu yake ba da shawara.

6. **Yaya zai yi kama ga ƙungiyarmu ta gano, bayan sikeli mai girma kawai, cewa duka ƙara ma'auni da raunin inganci sun kasance suna faruwa a lokaci guda ba a gano ba?** Wannan yanayi na zahiri, mai ɗan rashin daɗi ya cancanci a ambace shi a fili a matsayin takamaiman gazawar da shingen kariyar wannan batu aka gina don hanawa.

## Mahangar Ɓangarori

**Sabon kamfani.** Saurin ɗauka tare da iyakantaccen ƙarfin bita yana sa haɗarin wannan batu ya zama mai tsanani musamman ga ƙaramar tawaga; matsalar ganowa ta "yana kama da daidai" ta fi wuyar kamawa da ƙarancin masu bita, marasa ƙwarewa ta musamman. Saka jari da wuri a aƙalla gwajin mutants mai sauƙi a kan hanyoyin lambarka mafi mahimmanci, ko da cikakken coverage bai yiwu ba tukuna.

**Ƙaramar sana'a.** Tsarin sake daidaitawa na hukuma yawanci ba lallai ba ne a wannan sikelin, amma sani mai sauƙi, a fili cewa lambar da AI ta samar ta cancanci karatu mai shakku kaɗan fiye da na yau da kullum, musamman domin tana kama da daidai da ƙarin tabbaci fiye da yadda take a zahiri, ba ya kashe komai kuma yana magance babban damuwar wannan batu kai tsaye.

**Babban kamfani.** Ƙara ma'auni da raunin inganci duka suna taruwa sosai a sikeli, domin siginar ƙarya ko matsalar inganci da ba a gano ba a gomman tawagogi a lokaci guda ta fi sakamako nesa kuma ta fi wuyar warwarewa fiye da matsala iri ɗaya a tawaga ɗaya. Saka jari da gangan a haɓaka ikon ganowa na duk ƙungiya (kayayyakin gwajin mutants, ɗaukar gwaji bisa dukiya) da ladabin sake daidaitawa mai iyakacin lokaci da wannan batu yake ba da shawara, ana bin sa a tsakiya.

**Gwamnati.** Sakamakon raunin inganci da ba a gano ba yana da tsanani musamman a yanayin da ake sarrafawa, masu mahimmancin aminci, ko amincewar jama'a da suka zama ruwan dare a tsarin gwamnati. Yi amfani da bincike mai ƙarin hankali, bisa shaida musamman ga canje-canjen da AI ke taimakawa a hanyoyin lamba masu sakamako mai girma (dabarar auna bayyanawa da yiwuwar amfani ta batu 6.4 tana aiki a nan ma), ka shirya nuna wa mai bincike ko hukumar sa ido daidai wane ikon ganowa yake wanzuwa a kan wannan takamaiman haɗari.

## Misalai

**Babban kamfani.** Tawagar injiniya ta sarrafa da'awar kamfanin inshora ta ɗauki taimakon lamba na AI sosai kuma, bayan watanni shida, ta lura da hauhawa a hankali amma mai aunuwa a lahani da suka tsere musamman a dabarar sharaɗi mai sarƙaƙiya, nau'in lambar da kulawar lamarin gefe mara daidai a hankali yake mafi sauƙi ga kayan aikin AI su samar da shi da kamannin ma'ana kuma mafi wuya ga mai bita ya kama ta dubawa kaɗai. Bincike ya tabbatar da tsarin "yana kama da daidai" da wannan batu ya bayyana: lambar mai lahani ta yi amfani da tsarin al'ada, sananne akai-akai da ya wuce bita
ba tare da jawo irin bincike da wani yanki na lambar mutum da ya bayyana ba-na-al'ada ko mai ban mamaki zai iya samu ba. Martanin tawagar ya nufi gwajin mutants musamman a dabarar sharaɗi mai sarƙaƙiya a duk kamfani, hanyar ganowa mai tsayayya wa matsalar kamannin sama, kuma ya auna raguwa mai muhimmanci a wannan takamaiman rukunin lahani cikin rubu'i biyu.

**Gwamnati.** Hukumar haraji da ke gwajin ci gaban da AI ke taimakawa don ƙaramin rukunin aikin kula da injin lissafinta ta gina ladabin sake daidaitawa mai iyakacin lokaci da wannan batu yake ba da shawara tun daga farko, tana kafa lokacin tara shaida na watanni shida a bayyane da ƙarin buƙatun bita ga canje-canjen da AI ke taimakawa ga dabarar lissafi musamman. Shaidar da aka tara ta nuna babu bambanci mai ma'ana ta ƙididdiga a ƙimar lahani ga canje-canje masu iyaka, ƙanana, amma ta tabbatar da haɗari mafi girma ga canje-canje masu faɗi, masu muhimmanci na gine-gine da AI ke taimakawa.
Manufar da hukumar ta samu ta sassauta ƙarin bincike ga rukunin canji mai iyaka yayin da ta kiyaye har ma ta ƙarfafa shi ga canje-canje masu muhimmanci na gine-gine, sakamako daidai gwargwado, bisa shaida da ba "babu sake daidaitawa" ko "bincike na gama-gari, na dindindin" ba zai samar da shi ba.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar kare ƙara ma'auni da raunin inganci da gangan ita ce kauce wa daidai yanayin da misalin kamfanin inshora na sama ya nuna: matsalar inganci da ba a gano ba, mai taruwa a hankali da take kashe nesa fiye da a gano da gyara bayan faruwa fiye da farashin jarin ganowa, kayayyakin gwajin mutants da aka nufa musamman a kan lambar da ta fi haɗari, da zai kashe a gaba.

Cikakken farashin mallaka ya haɗa da jarin ikon ganowa da wannan batu yake ba da shawara da ladabin sake daidaitawa mai ci gaba, bisa shaida maimakon kowanne matsananci, shakku na dindindin ko rashin kulawa na dindindin. Wannan farashi ƙanƙani ne kuma yana da iyakacin lokaci idan aka kwatanta da haɗarin babbar matsalar inganci, mai sikeli da ke tafiya ba a gano ba musamman domin an ƙera ta, ta yadda waɗannan kayan aikin suke samar da lamba, don ta yi kama da daidai ga ayyukan bitar da ƙungiya ta riga ta samu.

## Mummunan Halaye da Tarkuna

- **Amfani da iyakokin zamanin kafin AI da hanyoyin ganowa ba tare da canji ba:** yana rasa bayanin haɗari mafi girma da shaida ta nuna.
- **Dogaro gaba ɗaya a kan bitar daidaita tsari ta ɗan adam ga lambar da AI ta samar:** yana da rauni musamman ga matsalar "yana kama da daidai" da wannan batu ya gano.
- **Rasa yaɗuwar ƙara ma'auni fiye da wurin samar da lamba:** siginar ƙarya na iya yaɗuwa ta duk bututun isarwa ba a gano ba.
- **Bincike na gama-gari, na dindindin, wanda ba a bincika ba, ba tare da sake daidaitawa bisa shaida ba:** yana ɓata yawancin ƙimar ci gaban da AI ke taimakawa ta gaske ba tare da ɗorewa ba.
- **Sadar da haɗarin wannan batu a matsayin tsayayyar gama-gari ga ɗaukar AI maimakon sarrafa haɗari daidai gwargwado:** yana lalata aminci da ɗauka duka.
- **Babu jarin ikon ganowa da aka nufa musamman ga wannan sabon bayanin haɗari:** yana barin ƙungiya tana dogara da hanyoyin bita da wannan batu ya nuna suna da rauni musamman a kansa.

## Matakan Balaga

- **Mataki na 1, Farawa:** Babu sani game da haɗarin ƙara ma'auni ko raunin inganci na musamman ga ci gaban da AI ke taimakawa; ana amfani da shingen kariya da hanyoyin ganowa da suke wanzuwa ba tare da canji ba.
- **Mataki na 2, Haɓakawa:** Wani sani yana wanzuwa, amma sake daidaitawa ba bisa ƙa'ida ba ne kuma ba a yi jarin ikon ganowa na musamman ga wannan haɗari ba.
- **Mataki na 3, Daidaitawa:** Ana amfani da iyakokin da aka sake daidaita su da hanyoyin ganowa masu tsayayya wa matsalar "yana kama da daidai" (gwajin mutants da na bisa dukiya) da daidaito ga aikin da AI ke taimakawa.
- **Mataki na 4, Gudanarwa:** Ladabin sake daidaitawa mai iyakacin lokaci, bisa shaida yana daidaita bincike sosai bisa bayanan da suka taru, kuma ana sa ido sosai kan yaɗuwar ƙara ma'auni a duk bututun.
- **Mataki na 5, Tsarawa:** Ƙungiyar tana da matsayin sarrafa haɗari mai girma, daidai gwargwado, mai ci gaba da haɓaka ga ci gaban da AI ke taimakawa, ana sadar da shi a bayyane, wanda ba ya ɓata ƙimarsa ta taka tsantsan mai yawa ko bayyana ƙungiyar ga raunin inganci da ba a gano ba.

## Ra'ayoyin tattaunawa

1. Mun ga wata shaida ta farko ta tsarin lahani na "yana kama da daidai" a lambarmu da AI ke taimakawa?
2. Wace hanyar ganowa ce za ta fi magance takamaiman haɗarin wannan batu kai tsaye a gare mu?
3. Ƙara ma'auni daga taimakon AI ya yaɗu zuwa wasu daga cikin ma'aunan bututunmu na ƙasa?
4. Binciken lambar da AI ke taimakawa na yanzu bisa shaida ne ko tsoho da ba a bincika ba?
5. Yaya ake karɓar jagorar wannan batu a tawagarmu: a matsayin sarrafa haɗari ko tsayayya wa ɗaukar AI?

## Muhimman Abubuwan Koyo

- Ƙara ma'auni da raunin inganci **nau'ikan haɗari ne da suka ƙaru da wannan littafi ya riga ya ambata**, suna buƙatar shingen kariya da suke wanzuwa su yi aiki da ƙarfi, ba cikakkun sababbin tsare-tsare ba.
- Halin lambar da AI ta samar na **"yana kama da daidai"** yana raunana bitar lamba ta gargajiya ta daidaita tsari ta ɗan adam musamman.
- Saka jari a **hanyoyin ganowa masu tsayayya wa kamannin sama**, musamman gwajin mutants da na bisa dukiya.
- Yi amfani da matsayin **sake daidaitawa mai iyakacin lokaci, bisa shaida**, ba shakku na gama-gari na dindindin ko amincewa da ba a bincika ba na dindindin.
- **Sadar da wannan haɗari a matsayin sarrafa haɗari daidai gwargwado**, ba hujja a kan ɗaukar AI ba, don tallafa wa aminci da amfani mai ɗorewa.

## Majiyoyi da Ƙarin Karatu

- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (ladabin saurin-da-kwanciyar hankali da aka haɗa da wannan batu yake amfani da shi ga sabon rukunin haɗari).
- Jia, Yue, da Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): hanyar ganowa da wannan batu yake jayayya ta zama mafi daraja ba daidai ba.
- Binciken GitHub kan AI pair programming da ingancin mai haɓakawa (bayanan masana'antu kan sakamakon ci gaban da AI ke taimakawa da haɗari).
- *The Tyranny of Metrics*, na Jerry Z. Muller (ƙaƙƙarfan ma'auni da haɗarin yaudara, mai alaƙa kai tsaye da damuwar ƙara ma'auni da wannan batu ya ambata).
