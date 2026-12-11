# 2.10 Tsarin ma'aunan DORA

## Bayani da Dalili

**[Ma'aunan DORA](https://dora.dev/guides/dora-metrics/)** sun fito daga shirin DevOps Research and Assessment ([DevOps](https://en.wikipedia.org/wiki/DevOps)), ƙoƙarin bincike na shekaru da yawa, da daga baya aka wallafa shi
a littafin *Accelerate* na Nicole Forsgren, Jez Humble, da Gene Kim, wanda ya bincika dubun dubatan ƙwararrun injiniya don gano waɗanne ayyukan isarwa ne suke da alaƙa da aikin ƙungiya. Sakamakon ma'aunai huɗu ne, da aka haɗa
biyu-biyu: mitar tura aiki da lead time na canje-canje suna auna sauri; ƙimar gazawar canji da lokacin murmurewa daga gazawar tura aiki, wanda sau da yawa ake taƙaita shi zuwa matsakaicin lokacin murmurewa (MTTR), suna
auna kwanciyar hankali. Binciken da ya sa tsarin ya zama mai muhimmanci shi ne cewa ƙwararrun masu aiki sun kasance masu sauri da kwanciyar hankali a lokaci guda, abin da ya karyata zaton cewa sauri da aminci suna musayar
juna, kuma wannan bincike har yanzu shi ne mafi bayyanannen misalin aiki da littafin nan yake da shi na ƙa'idar haɗa shingen kariya ta batu 1.2: ma'aunin sauri da aka ƙarfafa, tare da shingen kariyar kwanciyar hankali, shi ne
abin da ƙungiyoyi mafi kyawun aiki suke yi gaske.

Littafin nan yana rufe DORA a ƙarshe a wannan sashe, da gangan, maimakon a matsayin tsarin da ke tsara sashen. Wannan wuri ba kin bincike ba ne, wanda har yanzu yana da tsanani gaske kuma ya cancanci amfani. Yana nuna wani
iyaka takamaimai, na gaske: DORA tana auna yadda sauri da yadda lafiya bututu yake motsawa, amma tana shiru game da abin da yake motsawa ta bututun. Tawaga za ta iya buga kyawawan lambobin DORA yayin da ainihin fitarwarta ta
karkata a shiru zuwa sake aikin lahani ko ta hana bashin fasaha da aikin tsaro ƙarfi, tsarin da Flow Framework na batutuwa 2.1 zuwa 2.4 aka gina musamman don bayyanawa kuma DORA ba za ta iya gani ba. Yi amfani da DORA kamar yadda
wannan batu ya gabatar da ita: ma'aunin tunani da aka tabbatar da kyau, mafi ƙanƙanta, na injiniyoyin bututu, ba cikakken hoton lafiyar isarwa ba.

Ga manyan tawagogi, sauran ainihin darajar DORA ita ce kwatantawa. Ma'auni da aka ƙididdige da daidaito daga bayanan bututu da na matsala yana bari ƙungiya ta kwatanta ƙwarewar isarwa a tsakanin tawagogi da yawa da suke aiki a
fannoni daban-daban ba tare da matsalar kwatanta abubuwa daban-daban da take addabar yawancin kwatancen tsakanin tawagogi ba. Ƙungiyoyin babban kamfani har yanzu suna amfani da ita don fifita jarin dandali; ƙungiyoyin gwamnati
har yanzu suna amfani da ita don nunawa, da shaida, cewa shirin sabuntawa ya inganta injiniyoyin isarwa a bayyane. Ɗauki wannan a matsayin aikin DORA na gaskiya, mai iyaka, ka yi amfani da batutuwan Flow Framework na farko na
wannan sashe don babbar tambayar ko ana isar da abubuwan da suka dace kwata-kwata.

## Muhimman Ƙa'idoji

- **DORA tana auna bututu, ba darajar da take gudana ta cikinsa ba.** Batu 2.1 yana ambaton wannan gibi kai tsaye; yi amfani da flow distribution (batu 2.3) don ganin abin da DORA ba za ta iya gani ba.
- **Ana auna sauri da kwanciyar hankali tare, ba daban ba.** Allon bayanai da aka sanar da DORA ba tare da rabi biyu ba ba ya amfani da tsarin gaske.
- **Daidaiton ma'ana ya fi lambar kanta muhimmanci.** Tawaga da ta koma daga "matsakaici" zuwa "babba" a ma'auni da aka ayyana da daidaito sigina ce ta gaske; kwatanta tawagogi biyu da aka ƙididdige daban ba haka ba ne.
- **DORA tana auna tsarin, ba mutane ba.** Amfani da waɗannan ma'aunai ga injiniyoyi ɗaiɗai yana karya tushen ƙididdigar tsarin kuma yana gayyatar daidai yaudarar da batu 1.2 yake gargaɗi a kai.
- **Duka ma'aunai huɗu wakilai ne, ba maƙasudai ba.** Suna da alaƙa da aikin ƙungiya; bin lambar kanta, da aka raba da ingantawar isarwa ta gaske, yana lalata manufar tsarin.

## Shawarwari

### Sa na'ura ga mitar tura aiki daga bututu, kana ƙidaya sakin production kawai

**Mitar tura aiki** tana auna sau nawa tawaga take yin sakin production cikin nasara. Ƙidaya kawai nasarar tura aiki zuwa production, da na'ura ta atomatik daga bayanan CI/CD, ba rahoton kai ba. Kalli musamman
yaudarar sauyawa, raba canji mai ma'ana guda zuwa tura aiki da yawa marasa muhimmanci don ƙara ƙidaya kawai, ta bin girman tura aiki tare da mita: matsakaicin girma mai raguwa kusa da ƙidaya mai hauhawa shi ne mafi bayyanannen alamar
cewa wannan yana faruwa.

### Sa na'ura ga lead time na canje-canje daga commit na farko zuwa production

**Lead time na canje-canje** yana auna lokaci daga commit na farko na canjin lamba zuwa nasarar tura shi a production. Ba da rahoton matsakaici da percentile mai girma, ba matsakaicin lissafi kawai ba, bisa jagorar batu 1.6
game da bayanan lokaci masu karkata, kuma kalli zamewar ma'ana a kowane ƙarshe, wanda yake faranta wa lambar ba tare da ingantawa ta gaske ba.

### Ayyana ƙimar gazawar canji a rubuce kafin kwatantawa tsakanin tawagogi

**Ƙimar gazawar canji** tana auna kashin tura aiki da suke haifar da gazawa mai buƙatar gyara, mayarwa, hotfix, ko matsala. Wannan shi ne mafi wahalar ayyanawa da daidaito cikin ma'aunai huɗu, domin "gazawa" ba ta bayyana
a matsayin abu mai gaskiya ba da kanta. Amince da ma'ana da aka rubuta kafin kwatanta tawagogi; ba tare da ita ba, kwatancen da yake kama da adalci zai iya ɓatar da mutane sosai. Kalli ingantawa mai sauri da ake shakka ba tare da
sauyin tsari a bayanta ba, mafi bayyanannen alamar yaudarar ma'ana maimakon ci gaba na gaske.

### Auna lokacin murmurewa daga ganowa, ba daga abin tura aiki ba

**Lokacin murmurewa daga gazawar tura aiki** yana auna tsawon lokacin da yake ɗauka don dawo da sabis da zarar tura aiki ya haifar da gazawa. Fara agogo a ganowa, ba a abin tura aikin kansa ba, don lambar ta nuna ainihin
jinkirin murmurewa maimakon gibin sa ido. Saka jari musamman a ƙarfin mayarwa ta atomatik, lever guda mafi yawa don inganta wannan ma'auni gaske maimakon ta bayyana matsala a matsayin an warware ta da wuri.

### Yi amfani da ma'aunan gudana, ba DORA ba, don gano dalilin da lamba ta motsa

Idan ma'aunin DORA ya canza, lambobi huɗun kaɗai da wuya su bayyana dalilin. Yi amfani da rarraba cycle-time (batu 2.6), flow load (batu 2.4), da flow distribution (batu 2.3) a matsayin matakin bincike a ƙarƙashin lambobin
taƙaitawa na DORA, kuma kada ka yi amfani da ma'aunin DORA a bitar aikin mutum ɗaiɗai, mafi lalata ɓatar da wannan tsarin yake fallasa ga ita.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Cikakken tsarin DORA, duk ma'aunai huɗu a haɗe | An tabbatar da bincike, yana tsayayya wa yaudara ta haɗawa, yana ba da damar kwatancen adalci tsakanin tawagogi | Yana shiru game da irin darajar da ake isarwa; yana buƙatar Flow Framework tare da shi don wannan hoton |
| DORA a matsayin kawai saitin ma'auni da ke tsara wannan sashe | Mai sauƙi, saba ga yawancin shugabannin injiniya | Yana rasa tambayar haɗin daraja gaba ɗaya, dalilin littafin nan na rage mata fifiko a nan |
| DORA tare da Flow Framework | Injiniyoyin bututu da haɗin daraja duka ana gani | Yana buƙatar kula da ƙamusan ma'auni biyu maimakon ɗaya |
| DORA da aka yi amfani da ita a matakin mutum | Yana jin yana da amfani kai tsaye ga wasu manajoji | Yana karya ingancin ƙididdigar tsarin; babban fallasa ga dokar Goodhart |

Babban saɓani shi ne **tsananin injiniya da fahimtar kasuwanci**. Ma'aunai huɗun DORA an ayyana su daidai kuma an tabbatar da su ta bincike, wanda yake sa su zama masu kyau don kwatanta aikin bututu tsakanin tawagogi,
amma wannan daidaito iri ɗaya an taƙaita shi ga bututun kansa kuma ba ya faɗin komai game da ko ana isar da aikin da ya dace ta cikinsa. Warware saɓanin ta kiyaye DORA a matsayin matakin tunani don lafiyar bututu, wurin da ya dace
na batu 2.10 a tsarin littafin nan, yayin amfani da batutuwan Flow Framework na farko na wannan sashe don tambayar haɗin daraja ta kasuwanci, maimakon ƙoƙarin sa DORA ta amsa tambayar da ba a taɓa tsara ta don ita ba.

## Tambayoyin tattaunawa da tawagarka

1. **Muna sa na'ura ga duk ma'aunan DORA huɗu daga bututu, ko wasu daga cikinsu ƙididdigar rahoton kai ne?** Tsarin da aka gina a kan aunawa mai gaskiya, da aka tabbatar ta bincike yana rasa yawancin darajarsa da zarar
   lamba ta zama hasashe. Binciki ainihin tushen bayanai na kowane ma'auni (batu 1.5).

2. **Duk tawagogin da muke kwatantawa ta amfani da ma'aunan DORA suna raba ma'anar tura aiki, canji, da gazawa iri ɗaya?** Kwatanta tsakanin tawagogi da ke amfani da ma'anoni daban ba kwatanta ba ne gaske, kuma zai iya samar
   da hukunci mara adalci game da aikin dangi.

3. **Wani a ƙungiyarmu ya taɓa amfani da ma'aunin DORA a bitar aikin mutum, a hukumance ko ba bisa ƙa'ida ba?** Wannan shi ne mafi lalata ɓatar da tsarin kuma sau da yawa yana faruwa a shiru. Tambaya kai tsaye ka shirya
   don amsa mai daɗi amma wajibi.

4. **Lambobin DORA ɗinmu za su iya zama masu kyau yayin da flow distribution ɗinmu (batu 2.3) ya karkata a shiru zuwa sake aiki ko nesa da fasaloli?** Wannan daidai gibi ne da DORA ita kaɗai ba za ta iya gani ba. Ɗauki saitin
   lambobi biyu tare ka duba ko suna ba da labari daidai.

5. **Idan ɗaya daga ma'aunan DORA ɗinmu ya motsa, muna da bincike na ma'aunan gudana don bayyana dalilin?** Lambar DORA kaɗai tana gaya maka cewa wani abu ya canza, ba menene ba. Duba ko tawagoginku za su iya amsa "me ya sa
   lead time ya ƙaru a wannan wata" da bayanai, ko da hasashe kawai.

6. **Yaya lambobin DORA huɗun mu za su canza idan muka yi ƙoƙarin yaudarar kowanne da gangan, kuma za mu lura?** Bi mitar tura aiki, lead time, ƙimar gazawar canji, da lokacin murmurewa ɗaya bayan ɗaya, amfani na zahiri
   na ainihin ladabin batu 1.2 ga wannan tsarin musamman.

## Mahangar Ɓangarori

**Sabon kamfani.** Ma'aunan sauri na DORA yawanci suna zuwa da sauƙi ga ƙaramar tawagar da take tura aiki akai-akai; ladabin da ya fi wahala shi ne sa na'ura ga ƙimar gazawar canji da lokacin murmurewa da gaskiya maimakon
ɗaukar kwanciyar hankali domin babu abin da ya karye sosai tukuna. Haɗa DORA da ko da rabon flow-item ba bisa ƙa'ida ba (batu 2.2) da wuri yana kauce wa gina ƙarya ta lafiyar isarwa a kan saurin bututu kaɗai.

**Ƙaramar sana'a.** Yawancin dandalin CI/CD da sarrafa sigogi na zamani suna fitar da bayanan mitar tura aiki da lead time da ƙaramin saitawa; haɗa tura aiki da matsaloli don ƙimar gazawar canji yawanci yana buƙatar ƙarin
aikin hannu. Fara da ma'aunan sauri biyu ka ƙara bin kwanciyar hankali da zarar rajistar matsala ba bisa ƙa'ida ba ta wanzu da za a haɗa da ita.

**Babban kamfani.** Babbar ƙimar DORA da ta rage a wannan sikelin ita ce kwatancen adalci, mai daidaito tsakanin tawagogi don shawarwarin jarin dandali. Daidaita ma'anoni a duk ƙungiya (batu 1.4), sarrafa na'ura ta
tsakiya ta atomatik, ka haɗa kowane rahoton DORA da ganin flow distribution don shugabanni su ga saurin bututu da haɗin daraja tare, ba ɗaya ba tare da ɗayan ba.

**Gwamnati.** Ma'aunan DORA har yanzu suna ba shirin sabuntawa hanya mai karewa, bisa bincike, ta nuna ingantawar injiniyoyin isarwa ga hukumomin sa ido. Ba da rahoton duk ma'aunai huɗu tare, kada ka zaɓi rabin da yake
faranta, ka haɗa su da flow distribution don rahoton ya amsa tambaya mafi wuya, mafi muhimmanci ta abin da bututu mai sauri yake isarwa gaske.

## Misalai

**Babban kamfani.** Shirin sabunta dandali na wani babban kamfanin sadarwa ya sa na'ura ga duk ma'aunan DORA huɗu da daidaito a tawagogin samfuri arba'in kuma ya nuna ainihin motsi daga rukunin masu ƙarancin aiki zuwa masu
babban aiki cikin watanni sha takwas, mitar tura aiki ta hau kusan sau goma, lead time ya sauko daga makonni zuwa kwanaki, ƙimar gazawar canji ta tsaya. Wani memba na hukumar, yana duba gabatarwar, ya yi tambayar da lambobin
DORA kaɗai ba za su iya amsawa ba: nawa daga wannan isarwa mafi sauri sabuwar darajar abokin ciniki ce a kan sake aiki. Ƙungiyar injiniya ba ta da amsa har sai da ta ɗauki rarraba flow-item a rubu'in da ya biyo baya, wanda
ya nuna cewa aikin fasali ya faɗi a zahiri a matsayin kashin jimlar fitarwa ko da lambobin saurin DORA sun inganta, abin da ya sake fasalin fifikon shirin shekara mai zuwa.

**Gwamnati.** Ofishin sabunta IT na gwamnatin wata jiha ya ɗauki ma'aunan DORA a matsayin sharuɗɗan kwangila don kwatanta ƙwarewar isarwa na tawagogin masu kaya da yawa masu fafatawa, amfani mai tasiri na kwatancen tsarin.
An bayyana cewa babbar mitar tura aiki ta mai kaya ɗaya, da zarar an buƙaci ƙimar gazawar canji tare da ita, tana da alaƙa da ƙimar gazawa kusan sau uku fiye da takwarorinta, bayanan da suka sanar kai tsaye da shawarar
sabunta kwangila na ofishin. Daga baya ofishin ya ƙara buƙatar flow-distribution ga waɗannan kwangiloli bayan gano cewa mai kaya mai mafi kyawun lambobin DORA shi ne kuma wanda yake kashe mafi ƙanƙantar kashin ƙarfi ga
aikin gyaran tsaro da kwangilar ta buƙata musamman.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar ɗaukar DORA da kyau, a cikin iyakarta, ita ce amsa mai karewa, bisa shaida ga "bututun isarwarmu yana ƙara sauri da aminci," wanda yake ci gaba da kasancewa ɗaya daga tambayoyin injiniya da suka fi sauƙin amsawa da
tabbaci. Wannan amsa tana tabbatar da jarin dandali da kayan aiki da lambobi na gaske, kuma tana bari shugabanni su kwatanta jari masu fafatawa a kan tushe mai adalci, daidai, kamar yadda ta kasance koyaushe.

Cikakken farashin mallaka shi ne aikin haɗawa da ke ɗaure abubuwan tura aiki da bayanan matsala don ƙimar gazawar canji da lokacin murmurewa, mai nauyi a faffadan yanayin kayan aiki da ba iri ɗaya ba. Ƙarin farashin haɗa
DORA da batutuwan Flow Framework na farko na wannan sashe ƙanƙanta ne a kwatanta, domin rarraba flow-item yarjejeniyar rahoto ce da aka shimfiɗa a kan aikin da ake da shi, ba tsarin aunawa a layi daya ba, kuma ribar, kama
ainihin makantar haɗin daraja da misalin kamfanin sadarwa na sama yake nunawa, ta cancanci wannan ƙaramin ƙarin jarin.

## Mummunan Halaye da Tarkuna

- **Ɗaukar DORA a matsayin cikakken hoton lafiyar isarwa:** hanyar yaudarar da wurin wannan batu aka tsara don yaƙar ta. Ƙungiya za ta iya gabatar da kyawawan lambobin DORA, tura aiki mai sauri, akai-akai, mai
  kwanciyar hankali, yayin da ainihin darajar da ta isar ta karkata a shiru zuwa sake aiki ko nesa da fasaloli, kuma ma'aunai huɗun DORA kaɗai ba za su taɓa bayyana wannan karkata ba domin ba a taɓa tsara su don auna ta
  ba. Shingen kariya shi ne haɗa kowane rahoton DORA da flow distribution (batu 2.3), don bututu mai sauri, mai kwanciyar hankali da yake isar da haɗin aiki mara kyau ya zama a bayyane maimakon a ɗauke shi lafiyar isarwa ta gaske.
- **Ba da rahoton rabin saurin DORA kaɗai:** yana lalata babban binciken tsarin cewa sauri da kwanciyar hankali suna tafiya tare a masu babban aiki.
- **Amfani da ma'aunan DORA a bitar aikin mutum:** yana karya ingancin ƙididdigar tsarin kuma yana gayyatar yaudara mai ƙarfi.
- **Kwatanta tawagogi da ma'anoni marasa daidaito:** yana samar da kwatancen da suke kama da adalci amma ba haka ba ne.
- **Lambobin DORA da aka ba da rahoto da kai maimakon waɗanda aka sa wa na'ura daga bututu:** yana gabatar da daidai son zuciyar da aka tsara tsarin don kawar da shi.
- **Ɗaukar DORA a matsayin bincike maimakon taƙaitawa:** yana barin tawaga ba ta iya bayyana dalilin da lamba ta motsa ba tare da matakin ma'aunan gudana a ƙarƙashinta ba.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ma'aunan DORA, idan an bi su kwata-kwata, ana ba da rahoton su da kai, ba a ayyana su da daidaito ba, kuma ba a taɓa haɗa su da bayanan gudana ba.
- **Mataki na 2, Haɓakawa:** Wasu tawagogi suna sa na'ura ga DORA daga bututu, amma ma'anoni sun bambanta kuma babu abokin hamayyar flow-distribution da za a duba a kai.
- **Mataki na 3, Daidaitawa:** Ana sa na'ura ga duk ma'aunan DORA huɗu da daidaito daga bayanan bututu da matsala, da ma'anoni da aka raba, kuma ana nuna su akai-akai tare da flow distribution.
- **Mataki na 4, Gudanarwa:** Ana duba DORA da ma'aunan gudana tare a matsayin haɗin yau da kullum a kowane matakin ƙungiya, kuma ba a taɓa amfani da DORA don kimanta mutum ba.
- **Mataki na 5, Tsarawa:** Ƙungiyar za ta iya nuna takamaiman lamuran da flow distribution ya kama matsalar haɗin daraja da kyawawan lambobin DORA kaɗai suka ɓoye, kuma tana amfani da tsarin biyu da gangan don
  tambayoyi daban-daban da kowanne yake amsawa.

## Ra'ayoyin tattaunawa

1. A ina ma'aunan DORA huɗu namu suke sanya mu a bakan matakin aiki, da gaskiya?
2. Lambobin DORA ɗinmu za su iya zama masu kyau yayin da flow distribution ɗinmu ya karkata a shiru? Mun taɓa dubawa?
3. Wani ya taɓa amfani da lambar DORA don hukunta mutum, ko da ba bisa ƙa'ida ba?
4. Idan mai fafatawa ya buga lambobinsa na DORA, namu za su kwatanta da kyau, kuma wannan kwatancen zai gaya mana ainihin wane ne yake isar da ƙarin ainihin daraja?

## Muhimman Abubuwan Koyo

- Ma'aunai huɗun DORA, **mitar tura aiki, lead time, ƙimar gazawar canji, da lokacin murmurewa**, suna haɗa sauri da kwanciyar hankali ta ƙira kuma suna ci gaba da kasancewa da inganci ta bincike gaske.
- Littafin nan yana sanya DORA **a ƙarshen wannan sashe** domin tana auna bututu, ba darajar da take gudana ta cikinsa ba; haɗa ta da flow distribution (batu 2.3) don cikakken hoto.
- Hanyar yaudarar batu ta tsakiya ita ce **ɗaukar kyawawan lambobin DORA a matsayin cikakkiyar lafiyar isarwa**; shingen kariya shi ne koyaushe ba da rahoton DORA tare da flow distribution.
- **Kada a taɓa amfani da ma'aunan DORA a bitar aikin mutum**; ingancin tsarin ya dogara ne da aunawa a matakin tsari, ba na mutum ba.
- Yi amfani da **ma'aunan gudana a matsayin matakin bincike** a ƙarƙashin lambobin taƙaitawa na DORA lokacin da ɗayansu ya motsa.

## Majiyoyi da Ƙarin Karatu

- Forsgren, Nicole, Jez Humble, da Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. Shirin DevOps Research and Assessment. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, da George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, da John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
