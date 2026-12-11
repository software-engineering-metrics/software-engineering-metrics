# 4.3 Churn na lamba da nazarin hotspot

## Bayani da Dalili

**Code churn** yana auna sau nawa fayil ko kayan aiki yake canzawa a tsawon lokaci, layukan da aka ƙara, aka gyara, da aka share a commit da suke biyo juna. Shi kaɗai, churn sigina ce mai rauni: wasu fayiloli suna canzawa akai-akai domin suna ƙarƙashin ci gaba mai aiki, mai lafiya, wasu kuma da wuya suke canzawa domin sun tsaya
cak kuma daidai, ba domin an yi watsi da su ba. Ainihin ƙarfin bincike na hanyar wannan batu yana zuwa ne daga haɗa churn da sarƙaƙiya (batu 4.1): fayil da yake canzawa akai-akai kuma mai sarƙaƙiya sosai, **hotspot**, yana da babban yiwuwar zama tushen lahani da cikas ga saurin tawaga, kuma bincike na gwaji yana tabbatar da wannan a kai-a-kai a lambobi da ƙungiyoyi da yawa.

**Nazarin hotspot**, wanda aikin Adam Tornhill kan nazarin manhaja ya shahara da shi, yana da daraja musamman domin ba ya buƙatar bincike da hannu ko hukunci na son zuciya don gano abubuwan da yake nufa. Tarihin [sarrafa sigogi](https://en.wikipedia.org/wiki/Version_control) ya riga ya ƙunshi duk abin da ake buƙata don ƙididdige churn
da, tare da kayan nazarin tsaye, sarƙaƙiya, ga kowane fayil a cikin lamba ta atomatik. Wannan yana bari tawaga ko ƙungiya ta gano, da shaida ta gaske maimakon labari ko korafi mafi ƙarfi a bitar tawaga, daidai wane ƙaramin kaso na lamba ya cancanci kulawar sake tsarawa da farko.

Ga manyan tawagogi, nazarin hotspot yana warware matsalar rabon albarkatu ta gaske: lamba mai layuka dubun dubu ɗari tana da lamba fiye da yadda kowace tawaga za ta iya sake tsarawa gaba ɗaya, kuma hankali game da inda mafi munin matsaloli suke sau da yawa kuskure ne, wanda wanda ya yi korafi kwanan nan ko fayil da babban injiniya ya ƙi ya karkatar da shi. Ƙungiyoyin babban kamfani da gwamnati da suke kula da manyan lambobi, masu dogon rai suna dogara da wannan fifiko bisa bayanai don
karkatar da ƙarancin kasafin sake tsarawa zuwa lamba da za ta samar da babbar riba.

## Muhimman Ƙa'idoji

- **Churn shi kaɗai sigina ce mai rauni; churn da sarƙaƙiya haɗe sigina ce mai ƙarfi.** Haɗin, ba ɗaya daga cikin ma'aunan shi kaɗai ba, shi ne yake gano hotspot na gaske.
- **Nazarin hotspot ba ya buƙatar bincike da hannu.** Tarihin sarrafa sigogi ya riga ya ƙunshi duk abin da ake buƙata don ƙididdige shi ta atomatik.
- **Hotspot sigina ce ta fifiko, ba hukunci na atomatik ba.** Har yanzu ana buƙatar hukuncin ɗan adam don yanke shawarar wane mataki takamaiman hotspot ya cancanta.
- **Canji akai-akai ba mara kyau ba ne ta asali.** Wasu churn suna nuna ci gaba mai aiki, mai lafiya, ba matsalar inganci ba.
- **Wannan nazari yana girma daidai inda hankali ya kasa**: a manyan lambobi da suka yi girma fiye da yadda wani mutum zai iya bincika da fifita da ji kawai.

## Shawarwari

### Ƙididdige churn da sarƙaƙiya tare, ka jera ta haɗinsu

Ɗauko mitar canji ga kowane fayil daga tarihin sarrafa sigogi a tagar da ta dace, yawanci watanni shida zuwa shekara, ka haɗa ta da ma'aunin sarƙaƙiya (batu 4.1) ga fayilolin guda. Jera fayiloli bisa haɗin, yawanci ninkin churn da sarƙaƙiya, maimakon ɗaya daga cikin ma'aunan shi kaɗai, domin wannan haɗin shi ne bincike na ƙasa yake alaƙantawa a kai-a-kai da
ƙimar lahani mai girma da farashin kulawa.

### Bincika manyan hotspot da hukuncin ɗan adam kafin yin aiki

Jerin hotspot da aka jera yana gano ƴan takarar kulawa, ba jerin ayyuka na atomatik ba. Ga kowane daga manyan hotspot ɗinku, bincika da idon ɗan adam: lamba ce da aka tsara ba daidai ba da take buƙatar sake tsarawa gaske, ko fayil ne da yake buƙatar canji akai-akai ta halal domin yana tsakiyar dabarun kasuwanci masu aiki, masu bunƙasa, a cikin wannan yanayin
fifiko na iya zama mafi kyawun gwaji ko takardu masu bayyanawa maimakon sake rubuta tsari. Wannan yana kama da bambancin sarƙaƙiya ta asali-da-bazata na batu 4.1, da aka yi amfani da shi a nan ga siginar churn-sarƙaƙiya da aka haɗa.

### Kwatanta hotspot da bayanan matsaloli da lahani

Inda ake da su, duba ko hotspot ɗin da kuka gano suna da alaƙa da ainihin matsalolin production (batu 6.2) ko bayanan tserewar lahani (batu 5.1). Ƙaƙƙarfar alaƙa tana tabbatar da nazarin hotspot a matsayin mai hasashe gaske ga takamaiman lambarku kuma tana ƙarfafa shari'ar kasuwanci don yin aiki a kai; alaƙa mai rauni ko babu tana nuna ko dai matsalar ingancin bayanai ko cewa churn da sarƙaƙiya ba, a yanayin ku na musamman, su ne haɗin siginar da ya dace a fifita ta.

### Bi alkiblar hotspot a nazarin da suke biyo juna, ba hoto guda kawai ba

Sake gudanar da nazarin hotspot lokaci-lokaci, a rubu'i na kowa, ka bi ko hotspot da aka gano a baya suna inganta, suna lalacewa, ko an warware su, da ko sababbi suna fitowa. Hotspot da ya ci gaba a zagayen nazari da yawa duk da an yi masa alama akai-akai yana nuna ko dai ba a yi amfani da ƙoƙarin gyara ba gaske ko ƙoƙarin gyara na baya bai magance ainihin matsalar da ke ƙasa ba.

### Yi amfani da bayanan hotspot don sanar da, ba maye gurbin, tattaunawar fifiko ta tawaga

Gabatar da nazarin hotspot a matsayin shaida a cikin tattaunawar fifiko, ba umarni na atomatik da ya soke hukuncin tawaga na mahalli game da abin da ya fi muhimmanci yanzu ba. Tawaga na iya samun dalilai masu kyau, na halal na jinkirta sanannen hotspot na ɗan lokaci, sake rubutawa da aka shirya zai sa sake tsarawa a hankali ya zama ɓatar ƙoƙari, misali, kuma nazarin ya kamata ya sanar da wannan tattaunawar, ba ya maye gurbinta ba.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Fifiko bisa hankali | Mai sauri, babu kayan aiki da ake buƙata, yana amfani da ilimin mahalli na tawaga | Yana karkata ta sabo, abin da mutum ya fi so, da wanda ya fi korafi |
| Churn kaɗai | Mai sauƙin ƙididdigewa | Sigina mai rauni shi kaɗai; canji akai-akai ba mara kyau ba ne ta asali |
| Churn da sarƙaƙiya (nazarin hotspot) | Mai ƙarfi, bisa shaida, ta atomatik daga bayanai da ake da su | Yana buƙatar haɗa tushen bayanai biyu da fassara sakamako da hukunci |
| Nazarin hotspot da aka kwatanta da bayanan matsaloli | An tabbatar, mafi ƙarfin shaida don fifiko | Yana buƙatar alaƙar matsala-da-lamba abin dogaro, wadda ba kowace ƙungiya take da ita ba |

Babban saɓani shi ne **shaida da mahalli**. Nazarin hotspot yana ba da shaida ta gaske, mai girma da fifiko bisa hankali ba zai iya daidaitawa ba a girman babban lamba, wadda ba a sani ba, ko mai dogon rai, amma ba shi da hukuncin mahalli da tawaga take da shi game da dalilin da takamaiman hotspot yake da muhimmanci, ko ba haka ba, yanzu. Warware saɓanin ta ɗaukar nazarin
hotspot a matsayin tushen shaida ga tattaunawar fifiko, an haɗa shi da, ba tare da maye gurbin ba, hukuncin mahalli na tawagar game da lokaci da musaya.

## Tambayoyin tattaunawa da tawagarka

1. **Menene manyan hotspot biyar ɗinmu, da aka jera ta churn da sarƙaƙiya haɗe, kuma wannan jerin zai yi daidai da hankalin tawagarmu game da inda mafi munin matsalolinmu suke?** Gudanar da nazarin ka kwatanta sakamakon da abin da tawagarku za ta yi hasashe kafin ganin bayanan; saɓani sau da yawa shi ne binciken da ya fi daraja.

2. **Hotspot ɗin da muka gano suna da alaƙa da ainihin matsalolin production ko bayanan tserewar lahani?** Idan kuna da bayanan da za ku duba wannan, ku yi kai tsaye; idan ba ku da su, wannan gibi kansa ya cancanci a ambace shi a matsayin abin da za a gina zuwa gare shi.

3. **Ga babban hotspot ɗinmu yanzu, matsalar da ke ƙasa sarƙaƙiya ce ta asali da take buƙatar canji akai-akai ta halal, ko sarƙaƙiya ce ta bazata da sake tsarawa zai iya gyarawa gaske?** Bi fayil ɗin tare ku yi wannan hukunci a fili maimakon ɗaukar kowace amsa.

4. **Hotspot da aka gano a baya ya ci gaba a zagayen nazari da yawa duk da an yi masa alama?** Idan haka ne, bincika da gaskiya dalilin: ba a taɓa yin ƙoƙarin gyara ba, ko ƙoƙarin da ya gabata bai magance ainihin dalilin ba.

5. **Muna fifita aikin sake tsarawa bisa shaida a yanzu, ko bisa wanda ya yi korafi kwanan nan ko da ƙarfi?** Ku yi gaskiya game da ainihin tsarin fifikon tawagarku na yanzu da yadda yake kwatantawa da abin da nazarin hotspot bisa shaida zai ba da shawara.

6. **Menene zai kashe mu, a ƙimar lahani ko jinkirin isarwa, don barin babban hotspot ɗinmu na yanzu ba a magance shi ba tsawon wata shekara?** Wannan tambaya tana tilasta ƙididdigar farashi na zahiri da za ta iya ɗaure shawarar fifiko, maimakon barin hotspot a matsayin damuwa maras tabbas, mai sauƙin jinkirtawa.

## Mahangar Ɓangarori

**Sabon kamfani.** Nazarin hotspot na hukuma yawanci ba lallai ba ne ga ƙaramar lamba, matashiya da dukan tawagar har yanzu take riƙe ta a zuciyarta tare. Dabarar tana zama mai daraja musamman da zarar lambar ta girma fiye da girman da kowane mutum zai iya gano mafi munin wurare da tunawa kawai, sau da yawa wani wuri a shekara ɗaya ko biyu na farko na ci gaba mai ɗorewa.

**Ƙaramar sana'a.** Kayan aiki kyauta ko masu arha za su iya ɗauko bayanan churn kai tsaye daga tarihin sarrafa sigoginku da ake da shi da ƙaramin saiti; haɗa shi da duk bayanan sarƙaƙiya da kayan linter ko nazarin tsayenku na yanzu ya riga ya ba da rahoto, maimakon saka jari a manhajar nazarin hotspot ta kasuwanci a wannan sikelin.

**Babban kamfani.** Nazarin hotspot shi ne inda fifiko bisa shaida yake samun babbar riba, domin hankali yana kasawa gaske a girman lamba da ta ƙunshi ɗaruruwan sabis da dubban fayiloli. Saka jari wajen gudanar da wannan nazari akai-akai a duk lamba da kwatanta da bayanan matsaloli don gina shari'a, tabbatacciya, mai karewa don jarin sake tsarawa.

**Gwamnati.** Tsarin da suke daɗewa, wani lokaci shekaru goma-goma, sun dace da nazarin hotspot a zahiri, domin tarihin sarrafa sigogi da aka tara yana ba da sigina mai wadata, na dogon lokaci game da waɗanne sassan tsarin suka tabbatar da matsala gaske a tsawon lokaci. Wannan hanya bisa shaida kuma kayan aiki ne mai shawo kai, na zahiri don tabbatar da jarin sabuntawa ga masu ruwa da tsaki
da suke buƙatar fiye da ra'ayin injiniya ba bisa ƙa'ida ba don amincewa da kuɗi.

## Misalai

**Babban kamfani.** Dandalin sarrafa da'awa na wani kamfanin inshora, wanda ya haɗa da fiye da layuka miliyan biyu na lamba a sabis da yawa, ya tara shekaru na korafi ba bisa ƙa'ida ba game da "kayan aikin tabbatar da da'awa" yana da matsala, amma ba a taɓa yin wani fifiko na hukuma daga waɗannan korafe-korafe ba. Nazarin hotspot da ya haɗa watanni shida na bayanan churn da maki na sarƙaƙiya ya gano fayil daban gaba ɗaya, kayan aikin canza kuɗi da aka raba da aka binne
a cikin dogaro da ba a tattauna shi da wuya ba, a matsayin ainihin babban hotspot, wanda bai taɓa fitowa a kowane korafi na bita ba. Kwatanta da bayanan matsaloli ya tabbatar da cewa wannan kayan aiki yana da alaƙa da kaso mara daidai na lahani na lissafin kuɗi a shekarar da ta gabata, kuma sake tsarawa da aka nufa na wannan takamaiman kayan aiki, maimakon kayan aikin da kowa yake zargi ba bisa ƙa'ida ba, ya samar da raguwa a bayyane na matsaloli masu alaƙa a rubu'in da ya biyo baya.

**Gwamnati.** Tsarin lasisin hukumar motoci ta jiha mai shekaru da yawa ya shiga nazarin hotspot a matsayin ɓangare na shari'ar kasuwanci ta sabuntawa. Nazarin ya gano ƙaramin gungu na fayiloli, da suke wakiltar ƙasa da 3% na duk lambar, masu alhakin kaso mara daidai na churn da sarƙaƙiya duka, kuma kwatanta da rajistar matsalolin hukumar ya nuna wannan gungu ɗaya ya ɗauki kusan 40% na dukan lahani na tsarin da aka ba da rahoto
a shekaru uku da suka gabata. Wannan binciken na zahiri, bisa shaida, mafi shawo kai nesa fiye da da'awar gama gari cewa "tsarin tsoho ne kuma yana buƙatar sabuntawa," ya zama tsakiyar buƙatar kasafin kuɗi mai nasara don ƙoƙarin sabuntawa da aka nufa, a hankali da aka mai da hankali musamman a kan wannan gungu maimakon maye gurbin tsarin gaba ɗaya mai tsada fiye.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar nazarin hotspot ita ce jari da aka nufa, bisa shaida: duka misalan sama suna nuna lamari da nazarin hukuma ya karkatar da hankalin sake tsarawa nesa da inda korafi ba bisa ƙa'ida ba ya mai da shi kuma zuwa inda bayanan suka nuna matsalar tana zaune gaske, yana samar da riba mafi kyau a bayyane fiye da jari mara manufa ko bisa hankali.

Cikakken farashin mallaka ƙanƙanta ne, domin bayanan churn suna zuwa kai tsaye daga tarihin sarrafa sigogi da ake da shi kuma bayanan sarƙaƙiya yawanci ana da su tuni daga kayan nazarin tsaye (batu 4.4); babban jarin shi ne ƙoƙarin nazari lokaci-lokaci da lokacin hukuncin ɗan adam don fassara sakamako da yanke wane mataki kowane hotspot da aka gano ya cancanta.

## Mummunan Halaye da Tarkuna

- **Amfani da churn kaɗai ba tare da sarƙaƙiya ba:** sigina mai rauni shi kaɗai da za ta iya yin alamar lamba mai lafiya, mai ci gaba mai aiki a matsayin kuskuren tabbatacce.
- **Ɗaukar jerin hotspot a matsayin jerin ayyuka na atomatik ba tare da hukuncin ɗan adam ba:** yana rasa bambancin asali-da-bazata da yake ƙayyade daidaitaccen martani.
- **Fifita sake tsarawa bisa mafi ƙarfin korafi maimakon shaida:** sau da yawa yana karkatar da ƙoƙari nesa da inda bayanan suka nuna matsalar tana zaune.
- **Ba a taɓa kwatanta hotspot da bayanan matsaloli ko lahani ba:** yana rasa matakin tabbatarwa da yake ƙarfafa shari'ar yin aiki a kan nazarin.
- **Gudanar da nazarin sau ɗaya kuma ba a taɓa maimaita shi ba:** yana rasa ko ƙoƙarin gyara yana aiki a tsawon lokaci.
- **Watsi da hotspot da aka yi wa alama akai-akai ba tare da bincika dalilin da gyara bai tabbata ba:** yana ɓata ƙimar bincike na nazarin da aka maimaita.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ana kafa fifikon sake tsarawa ta hankali ko yawan korafi, ba tare da bayanan churn ko sarƙaƙiya da ke sanar da shawarar ba.
- **Mataki na 2, Haɓakawa:** Wasu tawagogi suna duba bayanan churn ko sarƙaƙiya ba bisa ƙa'ida ba, amma babu aikin nazarin hotspot mai daidaito, na duk ƙungiya.
- **Mataki na 3, Daidaitawa:** Nazarin hotspot da ke haɗa churn da sarƙaƙiya yana gudana akai-akai kuma yana sanar da fifikon sake tsarawa da daidaito a duk ƙungiya.
- **Mataki na 4, Gudanarwa:** Ana kwatanta hotspot da bayanan matsaloli da lahani don tabbatar da nazarin, kuma ana bin alkibla a zagayen da suke biyo juna a fili.
- **Mataki na 5, Tsarawa:** Ƙungiyar za ta iya nuna takamaiman ingantawar ƙimar lahani ko isarwa daga jarin sake tsarawa da hotspot ya sanar, kuma nazarin shigarwa ce ta yau da kullum, abin amincewa ga shawarwarin jarin injiniya.

## Ra'ayoyin tattaunawa

1. Yaya jerin manyan hotspot ɗinmu zai kasance idan muka gudanar da wannan nazarin yau?
2. Wannan jerin zai yi daidai, ko ya saɓa, da ra'ayin tawagarmu na yanzu na ba bisa ƙa'ida ba game da mafi munin wuraren matsalarmu?
3. Muna da bayanan da za mu kwatanta hotspot da ainihin matsaloli?
4. Wurin matsala da aka sani ya ci gaba duk da ƙoƙarin gyara da suka gabata, kuma me ya sa?
5. Menene zai kashe mu don barin babban hotspot ɗinmu na yanzu ba a magance shi ba tsawon wata shekara?

## Muhimman Abubuwan Koyo

- **Churn da sarƙaƙiya haɗe** suna gano hotspot na gaske fiye da aminci nesa fiye da ɗaya daga cikin ma'aunan shi kaɗai.
- Nazarin hotspot **ba ya buƙatar bincike da hannu**; ana iya ƙididdige shi ta atomatik daga tarihin sarrafa sigogi da bayanan nazarin tsaye da ake da su.
- Ɗauki jerin hotspot a matsayin **shaida don fifiko**, ba hukunci na atomatik ba; har yanzu ana buƙatar hukuncin ɗan adam.
- **Kwatanta hotspot da bayanan matsaloli da lahani** don tabbatar da nazarin da ƙarfafa shari'ar yin aiki a kai.
- Bi hotspot **a zagayen nazari da suke biyo juna** don tabbatar da gyara yana aiki gaske, ba sau ɗaya kawai a matsayin hoto ba.

## Majiyoyi da Ƙarin Karatu

- *Your Code as a Crime Scene*, na Adam Tornhill (rubutun tushe kan nazarin hotspot da ke haɗa churn da sarƙaƙiya daga bayanan sarrafa sigogi).
- *Software Design X-Rays*, na Adam Tornhill (ƙarin dabaru na nazarin lamba bisa hali ta amfani da tarihin sarrafa sigogi).
- Nagappan, Nachiappan, da Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): bincike na gwaji kan alaƙar churn da yawan lahani.
- *Refactoring: Improving the Design of Existing Code*, na Martin Fowler (dabarun magance sarƙaƙiya ta bazata da zarar an gano ta).
