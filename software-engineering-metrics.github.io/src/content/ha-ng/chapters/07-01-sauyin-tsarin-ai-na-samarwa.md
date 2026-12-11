# 7.1 Sauyin tsarin AI na samarwa

## Bayani da Dalili

Tsawon yawancin tarihin injiniyan software, rubuta lamba ya kasance a hankali kuma mai buƙatar ƙoƙari isa har yawan fitarwa tsantsa, layukan da aka rubuta, commits da aka yi, fasalolin da aka jigilar, yana da alaƙa aƙalla a sako-sako da ainihin ƙoƙari kuma, ba cikakke ba, da ainihin ƙima. Wannan alaƙa ba ta taɓa zama cikakke ba, batu 3.4 ya keɓe cikakken batu don dalilin da ma'aunan ayyuka suke ɓatarwa ko da a duniyar kafin AI, amma ta yi ƙarfi isa da ƙungiyoyi da yawa suka gina shirye-shiryen ma'auni a kan zato na ɓoye cewa ƙarin lamba da aka samar yawanci yana nufin ƙarin aiki da aka yi.
Mataimakan lamba na [AI na samarwa (Generative AI)](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) sun karya wannan zato a bayyane: kayan aiki yanzu zai iya samar da babbar yawan lamba mai kama da mai ma'ana cikin daƙiƙu, a ɗan ƙaramin kaso na farashin da ya gabata, kuma wannan yawa ba ya gaya maka kusan komai da kansa game da ko lambar da ta samu tana aiki, ana iya kula da ita, ko tana yi wa wani ainihin manufa hidima.

Babban iƙirarin wannan batu shi ne cewa wannan sauyin tsari ne, ba canjin kayan aiki a hankali ba. Sauyin tsari yana canza abin da kayan aikinka na yanzu suke aunawa a zahiri, ba kawai ƙimomin da suke ba da rahoto ba. Na'urar auna gudu har yanzu tana auna gudu bayan ka canza injin mota; ma'auni da yawa na wannan littafi ba sa tsira daga wannan sauyi da tsabta haka. Mitar tura aiki (batu 2.10) na iya hauhawa saboda AI ta hanzarta aiki mai daraja gaske, ko saboda AI ta sa ya zama mai sauƙi sosai a samar da ƙananan canje-canje masu yawa marasa ƙima; lamba kaɗai ba za ta iya bambanta biyun ba kuma, ta hanyar da gabaɗaya za ta iya, da taka tsantsan da ya dace, a da.
Ma'ana iri ɗaya tana aiki da ƙarfi har ma fiye ga ƙidayar commits tsantsa, layukan lamba, da yawan pull request, duka waɗanda batu 3.4 ya riga ya yi gargaɗi a kai a matsayin ma'aunan mutum ɗaya, yanzu an ƙara su zuwa haɗari da ya shafi matakin tawaga da ƙungiya ma.

Ga manyan tawagogi, wannan sauyi ya iso da sauri fiye da yadda ayyukan auna na yawancin ƙungiyoyi za su iya dacewa da shi, kuma gibin tsakanin saurin ɗauka da dacewar auna shi ne inda ainihin haɗarin wannan sashe yake. Ƙungiyoyin babban kamfani da suke ci gaba da ba da rahoton ma'aunan ayyuka na zamanin kafin AI ba tare da gyara ba suna haɗarin yin biki da ma'auni da ya daina yin alaƙa da ƙima a shiru; ƙungiyoyin gwamnati da suke kimanta jarin kayan aikin AI suna buƙatar fahimta mai tsabta ta ainihin ma'aunan da suka rage abin dogaro da waɗanda ba su ba kuma, kafin su jajirce ga siyayya ko shawarwarin manufa da aka gina a kan zaton auna da suka tsufa.

## Muhimman Ƙa'idoji

- **Wannan sauyin tsari ne a abin da ma'auni suke aunawa, ba canji a hankali ba.** Wasu ma'aunan da suke wanzuwa sun daina nufin abin da suka kasance suna nufi a shiru.
- **Yawan fitarwa bai taɓa zama wakili abin dogaro ga ƙima ba, kuma ya zama mara dogaro a zahiri yanzu.** Gargaɗin batu 3.4 ya kasance daidai koyaushe; wannan sauyin yana sa yin watsi da shi ya fi tsada nesa.
- **Gibin tsakanin saurin ɗaukar AI da saurin dacewar auna shi ne ainihin haɗarin.** Ƙungiyoyi suna ɗaukar kayan aikin da sauri fiye da yadda suke sake la'akari da ma'aunansu.
- **Ba kowane ma'auni a wannan littafi ne sauyin ya shafa daidai ba.** Ma'aunan sakamako (Sashe na 5) sun fi juriya nesa ga wannan sauyi fiye da ma'aunan ayyuka da fitarwa tsantsa.
- **Wannan sauyi na faɗin masana'antu ne kuma yana ci gaba, ba gyara na lokaci ɗaya ba.** Tsammanin ci gaba da canji yayin da kayan aikin da tsarin ɗaukarsa suke ci gaba da haɓaka.

## Shawarwari

### Duba saitin ma'aunanka na yanzu a fili don ingancin zamanin AI

Bi allon bayananku na yanzu ku tambayi, ga kowane ma'auni, kai tsaye: tawaga da take amfani da taimakon AI sosai amma ba ta samar da ƙarin ainihin ƙima fiye da da za ta nuna ingantaccen karatu a wannan ma'auni. Ƙidayar ayyuka, mitar commit, da mitar tura aiki tsantsa (ba tare da shingen kariya na kwanciyar hankali da aka haɗa ba, batu 2.10) su ne mafi fallasa. Ma'aunan sakamako daga Sashe na 5, ƙimar lahani da suka tsere, ɗaukar fasali, sakamakon kasuwanci, sun fi juriya a kwatance, domin suna auna ainihin sakamakon maimakon yawan aikin da ya samar da shi.

### Sake duba mitar tura aiki da lead time musamman, da ƙarin kulawar shingen kariya

Batu 2.10 ya riga ya yi gargaɗi game da yaudarar sauyawa, raba aiki mai ma'ana zuwa ƙananan tura aiki marasa muhimmanci don ƙara ƙidaya. AI ta samarwa tana sa wannan takamaiman tsarin yaudara ya zama mai arha sosai kuma mai sauƙin samarwa, ko da ba da gangan ba, domin ƙananan canje-canje da AI ke taimakawa yanzu kusan kyauta ne a samar da su. Tsaurara shingen kariyar ƙimar gazawar canji (batu 2.10) musamman daidai gwargwado da yadda tawaga ta ɗauki ci gaban da AI ke taimakawa sosai, ka kalli alkiblar girman tura aiki da ƙarin kulawa fiye da da.

### Ɗauki ƙarfin bitar lamba a matsayin sabon cikas mai muhimmanci

Idan taimakon AI yana ƙara yawan lambar da ake ba da shawara don bita sosai, matakin bita (batu 2.9), wanda sau da yawa yake zama babban mai bayar da lokacin jira a bututun isarwa, yana zama ƙuntatawa mafi kaifi har ma. Mai bita da aka nemi ya kimanta yawan lamba mai yawa sosai da AI ta samar da saurin da ya yi a da zai tabbata ko dai ya rage saurin bututun ko ya rage zurfin bita, daidai haɗarin tambarin roba da batu 2.9 ya riga ya yi gargaɗi a kai, yanzu a ƙarƙashin matsi mafi girma sosai. Kula da zurfin bita da shingen kariya na inganci da ƙarin kulawa yayin da yawan lambar da AI ta samar yake ƙaruwa.

### Kada ka ɗauka lambar da AI ta samar tana da irin bayanin lahani na lambar da mutum ya rubuta

Shaida ta farko da gogewar masu aiki suna nuna cewa lambar da AI ta samar na iya samun bayanin lahani daban da lambar da mutum ya rubuta: dabarar da take kama da mai ma'ana amma ba daidai ba a hankali, kulawar lamarin gefe da aka samar da tabbaci amma ba daidai ba, ko lambar da take wuce bita ta waje domin tana kama da ta al'ada kuma mai ma'ana, amma ba a yi tunani a kanta da ainihin fahimtar mahallin takamaiman tsarin ba. Ɗauki wannan a matsayin hasashe da ya cancanci gwadawa sosai a kan bayanan lahani da suka tsere naku (batu 5.1),
ana yi wa lahani alama ta ko lambar da ta samo asali ta fito galibi daga AI, maimakon ɗauka cewa alaƙar ƙimar lahani ta tarihi da ƙungiyarku ta gina ayyukan ingancinta a kai har yanzu tana riƙe ba tare da canji ba.

### Sabunta takardar ma'aunanka da tsarin gudanarwa a fili don wannan sauyi

Bisa ladabin gudanarwa na batu 1.4, kada ka bar wannan sauyi ya faru ga shirin ma'aunanka a hankali. Sake duba takardar ma'aunanka a fili, ana ambaton waɗanne ma'auni suke buƙatar sabbin shingen kariya, waɗanne suke buƙatar ritaya, da waɗanne suka rage abin dogaro, a matsayin shawarar gudanarwa da gangan maimakon karkata da ba a bincika ba. Rubuta dalilin, domin wannan daidai irin sauyin ma'ana da mahalli ne da batu 1.4 yake gargaɗi zai iya faruwa a shiru kuma a gano shi bayan lokaci mai tsawo kawai.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Ci gaba da ba da rahoton ma'aunan kafin AI ba tare da canji ba | Babu damuwa, rahoto sananne | Yana haɗarin yin biki da ma'auni da suka daina yin alaƙa da ƙima a shiru |
| Cikakken binciken saitin ma'auni da sake duba da gangan | Yana dawo da auna abin dogaro | Yana buƙatar ainihin ƙoƙarin nazari da sarrafa canjin ƙungiya |
| Watsi da ma'aunan ayyuka da fitarwa gaba ɗaya | Yana cire haɗarin da ya fi fallasa kai tsaye | Yana rasa wasu siginar mahalli masu amfani na halal (gargaɗin batu 3.4) |
| Tsaurara shingen kariya ba tare da cikakken bincike ba | Mafi sauri a aiwatar | Zai iya rasa ma'aunan da fallasarsu ta fi rashin bayyana fiye da lamuran mafi bayyane |

Babban saɓani shi ne **ci gaban auna da ingancin auna**. Ƙungiyoyi suna fifita ci gaba da ba da rahoton ma'auni sananne ta hanyoyi sananne, ana fahimtar su, domin canza shirin ma'auni yana da ainihin farashin ƙungiya da damuwa. Amma ci gaba da ba da rahoton ma'auni da ya daina auna abin da ya kasance yana aunawa a shiru ya fi damuwa muni, ɓatarwa ne mai aiki. Warware saɓanin ta ɗaukar wannan a matsayin daidai irin canjin gudanarwa na da gangan, da aka rubuta da batu 1.4 ya bayyana, mai damuwa a gajeren lokaci amma wajibi don kiyaye ma'aunan ƙungiya da gaskiya.

## Tambayoyin tattaunawa da tawagarka

1. **Ga kowane ma'auni a allon bayananmu, tawaga da take amfani da taimakon AI sosai amma ba ta samar da ƙarin ainihin ƙima za ta nuna ingantaccen karatu?** Bi ma'aunanku a fili da wannan gwaji; waɗanda suka faɗi shi su ne 'yan takararku na farko don sake duba shingen kariya ko ritaya.

2. **Mitar tura aikinmu ko yawan commit ta hau tun da muka ɗauki mataimakin lamba na AI, kuma mun duba ko ƙimar gazawar canji ko ƙimar lahani ta motsa daidai?** Ɗauki ainihin bayanan da aka haɗa maimakon ɗaukar sakamako mai kyau ko mara kyau.

3. **Ƙarfin bitar lambarmu yana tafiya daidai da kowane ƙaruwar yawan lambar da AI ke taimakawa, ko zurfin bita yana raguwa a shiru a ƙarƙashin ƙarin matsi?** Duba ma'aunan matakin bita (batu 2.9) musamman don alamun haɗarin tambarin roba yana ƙaruwa.

4. **Muna yi wa lahani alama ta ko lambar da ta samo asali galibi AI ce ta samar da ita, kuma idan haka ne, me bayanan suke nunawa zuwa yanzu?** Idan ba ku yi alama ta wannan a halin yanzu ba, tattauna abin da zai ɗauka don farawa, domin wannan bayanan yana da alaƙa kai tsaye da ko zaton ingancinku na tarihi har yanzu yana riƙe.

5. **Mun sake duba takardar ma'aunanmu (batu 1.4) da gangan bisa wannan sauyi, ko ayyukan aunarmu kawai sun ci gaba ba tare da canji ba?** Idan amsar gaskiya ita ce na biyu, wannan gibi daidai abin da wannan batu yake ba da shawarar rufewa da farko.

6. **Yaya zai yi kama ga ƙungiyarmu a kama ta ba shiri da wannan sauyi, tana yin biki da ma'auni da ya riga ya daina nufin abin da muka zata?** Wannan gwajin tunani na zahiri, mai ɗan rashin daɗi yana taimakawa wajen motsa binciken da wannan batu yake ba da shawara kafin, ba bayan, wannan yanayi ya faru gaske ba.

## Mahangar Ɓangarori

**Sabon kamfani.** Saurin ɗaukar kayan aikin AI ya zama ruwan dare kuma sau da yawa fa'idar gasa ta gaske, amma saurin da yake sa ɗauka ya zama mai jan hankali yana sa karkatar ma'auni da ba a bincika ba ta fi yiwuwa. Gina al'adar duba ma'aunan sakamako (Sashe na 5) tare da duk wani ingantawar inganci da kuka ba da rahoto daga ɗaukar AI, maimakon ba da rahoton ingantawar sauri kaɗai.

**Ƙaramar sana'a.** Taimakon lamba na AI zai iya faɗaɗa ƙarfin ƙaramar tawaga sosai, amma ƙi jarabar ba da rahoton ƙaruwar fitarwa tsantsa a matsayin nasara maras shakka ba tare da duba shingen kariya na inganci ba; ƙaramar tawaga tana da ƙarancin ƙarfin shanye matsalar inganci da ba a gano ba fiye da babbar ƙungiya mai ƙarin madadin.

**Babban kamfani.** Girman wannan haɗari yana ƙaruwa sosai a nan, domin ɗaukar AI a gomman ko ɗaruruwan tawagogi a lokaci guda zai iya canza ingancin ma'auni a duk ƙungiya kafin kowace tawaga ta lura da tsarin a cikin gida. Gudanar da binciken saitin ma'auni da wannan batu yake ba da shawara a matakin ƙungiya, ba tawaga bayan tawaga kawai ba, ka sabunta gudanarwa (batu 1.4) a tsakiya kuma a fili.

**Gwamnati.** Ƙungiyoyin ɓangaren gwamnati sau da yawa suna ɗaukar sabuwar fasaha da taka tsantsan, amma ma'auni da ma'aunin kwatanci da ake amfani da su don kimanta shirye-shiryen fasahar gwamnati yawanci ana ɗaukar su ne ko ana kwatanta su da bayanan masana'antar masu zaman kansu da su kansu suke canzawa ƙarƙashin wannan matsi. Fahimci a fili waɗanne ma'aunan masana'antu da kuke kwatantawa da su sauyin ya shafa kafin amfani da su don kafa tsammani ko kimanta aiki.

## Misalai

**Babban kamfani.** Shugabannin injiniya na kamfanin fasahar kuɗi sun lura mitar tura aiki ta hau kusan 40% cikin rubu'i biyu bayan ɗaukar mataimakin lamba na AI da yawa, kuma da farko sun ba da rahoton wannan a matsayin nasarar samarwa kai tsaye a gabatarwar hukumar. Binciken bin diddigi mai kulawa fiye, wanda tambayar memban hukuma mai shakku ta motsa game da ko an duba inganci, ya gano cewa ƙimar gazawar canji ta hau kusan daidai da mitar tura aiki, tana kawar da ribar ta zahiri gaba ɗaya da zarar an duba ma'aunin kwanciyar hankali da aka haɗa gaske.
Rahoton kamfanin da aka sake gyarawa yanzu yana gabatar da mitar tura aiki da ƙimar gazawar canji tare a fili a duk lokacin da aka yi iƙirarin samarwa da AI ke taimakawa, yana kauce wa iƙirari na baya, kusan na bainar jama'a, mai ɓatarwa.

**Gwamnati.** Sashen IT na gwamnatin wata jiha da ke gwajin taimakon lamba na AI don ƙaramin rukunin tawagoginsa na injiniya ya gano cewa fitarwar lamba tsantsa ga kowane injiniya ta ƙaru sosai, lambar da aka ambata da kyau da farko a bitar gwaji ta cikin gida. Nazari mafi kusa, wanda aka motsa ta shigar da jagorar wannan littafi cikin tsarin kimanta sashen, ya duba ƙimar lahani da suka tsere ga aikin da AI ke taimakawa da wanda ba ta taimaka ba musamman, ya gano ƙimar lahani da ta ɗan hau a rukunin da AI ke taimakawa, ta taru a kulawar lamarin gefe don yanayin 'yan ƙasa da ba a saba ba da kayan aikin AI ba su fuskanta ba yayin horo.
Wannan binciken bai dakatar da gwajin ba amma ya kai ga ƙarin tsananin bita da aka nufa, takamaiman, ga canje-canjen da AI ke taimakawa da suke taɓa dabarar lamarin gefe na cancanta, yana magance ainihin haɗarin da ma'aunin fitarwa tsantsa kaɗai ba zai taɓa bayyana ba.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar gudanar da wannan bincike da wuri ita ce kauce wa kunya ta bainar jama'a ko ta matakin hukuma daga ba da rahoton ma'auni da ya zama, a ƙarƙashin bincike, bai auna komai na gaske ba, daidai yanayin da misalin kamfanin fasahar kuɗi na sama ya kusa samarwa. Ƙungiyar da take wuce gaban wannan sauyi tana kiyaye amincewa da masu ruwa da tsaki; wadda aka kama tana ba da rahoton ma'auni mara ciki tana biyan farashin suna na gaske, wanda ake iya kauce masa sosai.

Cikakken farashin mallaka shi ne ƙoƙarin nazari don duba saitin ma'aunan da suke wanzuwa, tsaurara shingen kariya, da sabunta takardun gudanarwa, jari na lokaci ɗaya, matsakaici idan aka kwatanta da haɗarin mai ci gaba na ci gaba da ba da rahoton ma'auni da suka daina auna abin da suka yi iƙirarin aunawa a shiru. Wannan farashi yana maimaituwa a ƙaramin matakin ma, domin wannan sauyi yana ci gaba, ba lamari na lokaci ɗaya ba, kuma sake dubawa lokaci-lokaci yayin da kayan aiki da tsarin ɗauka suke ci gaba da haɓaka ƙari ne mai ma'ana, na dindindin ga tsarin gudanar da ma'auni.

## Mummunan Halaye da Tarkuna

- **Ci gaba da ba da rahoton ma'aunan ayyuka na zamanin kafin AI ba tare da canji ba kuma ba tare da bincike ba:** yana haɗarin yin biki da ma'auni da ya daina yin alaƙa da ainihin ƙima a shiru.
- **Ba da rahoton ƙaruwar mitar tura aiki ko yawan fitarwa ba tare da shingen kariya na kwanciyar hankali da aka haɗa ba:** yana maimaita gargaɗin batu 2.10 da mafi girman jari sosai a ƙarƙashin ci gaban da AI ke taimakawa.
- **Ɗauka lambar da AI ta samar tana da bayanin lahani iri ɗaya da lambar da mutum ya rubuta ba tare da dubawa ba:** zato da ba a gwada ba da zai iya zama kuskure a zahiri.
- **Barin zurfin bita ya ragu a shiru a ƙarƙashin ƙaruwar yawan lambar da AI ta samar:** haɗarin tambarin roba na batu 2.9, ya ƙaru.
- **Ɗaukar wannan sauyi a matsayin gyara na lokaci ɗaya maimakon damuwa mai ci gaba:** kayan aikin da tsarin ɗaukarsa suna ci gaba da haɓaka, kuma ayyukan auna suna buƙatar ci gaba da tafiya daidai.
- **Kwatantawa da ma'aunan masana'antu ba tare da fahimtar ko su kansu sun canza ƙarƙashin matsi iri ɗaya ba:** yana haɗarin ji na ƙarya na aiki na kwatance.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ana ba da rahoton ma'aunan kafin AI ba tare da canji ba, ba tare da sani cewa ɗaukar AI na iya shafar ingancinsu ba.
- **Mataki na 2, Haɓakawa:** Wani sani game da sauyin yana wanzuwa, amma ba a gudanar da bincike na tsari na saitin ma'aunan da suke wanzuwa ba.
- **Mataki na 3, Daidaitawa:** An gudanar da cikakken binciken saitin ma'auni, an tsaurara shingen kariya kuma an rubuta ma'auni a matsayin waɗanda abin ya shafa ko masu juriya, a duk ƙungiya.
- **Mataki na 4, Gudanarwa:** Ana yi wa lahani da sakamakon inganci alama sosai kuma ana bin su ta matakin taimakon AI don gwada, ba ɗauka ba, ko alaƙar ingancin tarihi ta ƙungiya har yanzu tana riƙe.
- **Mataki na 5, Tsarawa:** Ƙungiyar tana da ayyuka masu girma, masu ci gaba na sake duba ma'aunanta yayin da kayan aikin AI da tsarin ɗauka suke ci gaba da haɓaka, kuma za ta iya nuna takamaiman shawarwarin gudanarwa da aka yi da wuri bisa wannan sauyi maimakon bayan matsala ta bayyana.

## Ra'ayoyin tattaunawa

1. Waɗanne daga cikin ma'aunanmu na yanzu za su fi faranta wa tawaga da take amfani da taimakon AI sosai amma ba ta samar da ƙarin ainihin ƙima?
2. Mitar tura aikinmu ta hau tun da muka ɗauki AI, kuma ƙimar gazawar canji ta motsa tare da ita?
3. Muna yi wa sakamakon inganci alama ta matakin taimakon AI, kuma me bayanan za su nuna?
4. Ƙarfin bitarmu yana tafiya daidai da kowane ƙaruwar yawan lambar da AI ta samar?
5. Wane ma'aunin masana'antu muke kwatantawa da shi a yanzu, kuma shi kansa ya canza ƙarƙashin wannan matsi?

## Muhimman Abubuwan Koyo

- AI ta samarwa **sauyin tsari ne a abin da ma'auni da yawa suke aunawa**, ba canjin kayan aiki a hankali ba; wasu ma'auni sun daina nufin abin da suka kasance suna nufi a shiru.
- **Ma'aunan ayyuka da fitarwa tsantsa su ne mafi fallasa**; ma'aunan sakamako (Sashe na 5) sun fi juriya a kwatance.
- **Tsaurara shingen kariya, musamman ƙimar gazawar canji**, daidai gwargwado da ɗaukar ci gaban da AI ke taimakawa.
- **Gwada, kada ka ɗauka, ko lambar da AI ta samar tana da bayanin lahani daban** da lambar da mutum ya rubuta, ta amfani da bayanan lahani da suka tsere da aka yi wa alama.
- Ɗauki wannan a matsayin **damuwar gudanarwa mai ci gaba, ba ta lokaci ɗaya ba** (batu 1.4), domin kayan aikin da tsarin ɗaukarsa suna ci gaba da haɓaka.

## Majiyoyi da Ƙarin Karatu

- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (tushen auna bisa sakamako da wannan batu yake jayayya ya zama mafi, ba ƙasa ba, muhimmanci a ƙarƙashin wannan sauyi).
- Binciken GitHub kan AI pair programming da ingancin mai haɓakawa (binciken masana'antu kan tasirin ci gaban da AI ke taimakawa da za a iya aunawa).
- Shirin Google Cloud na DevOps Research and Assessment, [dora.dev](https://dora.dev/) (ci gaba da binciken State of DevOps da ya haɗa da binciken ɗaukar AI a shekarun baya-bayan nan).
- *The Tyranny of Metrics*, na Jerry Z. Muller (hujjar gama-gari ta shakku ga ma'aunan da suka dogara da yawa, mai alaƙa kai tsaye yayin da yawan fitarwa ke zama mai arha).
