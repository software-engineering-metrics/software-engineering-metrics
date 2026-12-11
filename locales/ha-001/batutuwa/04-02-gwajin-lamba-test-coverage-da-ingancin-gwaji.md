# 4.2 Gwajin lamba (test coverage) da ingancin gwaji

## Bayani da Dalili

**[Test coverage](https://en.wikipedia.org/wiki/Code_coverage)** yana auna kashin lamba da saitin gwaji ke aiwatarwa: line coverage, branch coverage, ko path coverage mai tsauri. Yana ɗaya daga cikin ma'aunan da aka fi bi a duk wannan littafi, mai arha a ƙididdige, mai sauƙin gani a matsayin kashi guda, kuma saboda haka ɗaya daga cikin waɗanda aka fi yaudara,
daidai yadda batu 1.2 yake hasashe ga kowane ma'aunin da ya zama maƙasudi. Saitin gwaji zai iya kaiwa babban coverage yayin da yake tabbatar da kusan komai maras ma'ana, domin coverage yana auna ko lamba ta aiwatu a lokacin gudanar da gwaji, ba ko gwajin ya duba cewa lambar ta yi aiki daidai ba.

Wannan gibi tsakanin coverage da ainihin ingancin gwaji ba ƙaramar bayanin ƙasa ba ne; shi ne babban damuwar wannan batu. Gwajin da yake kiran aiki amma ba ya tabbatar da komai game da sakamakonsa yana ƙara coverage daidai da gwajin da yake tabbatar da halin aikin sosai a kan lamurran gefe. Gyaran da wannan batu yake ba da shawara, **mutation testing**,
wanda yake shigar da ƙananan kurakurai na wucin gadi cikin lamba da gangan sannan ya duba ko saitin gwaji yana kama su gaske, shi ne amsa kai tsaye ga wannan gibi, kuma wannan batu yana ɗaukar shi a matsayin cikon coverage wanda ya zama dole, ba ƙari na zaɓi ba.

Ga manyan tawagogi, ana ɗaukar maƙasudan coverage sau da yawa a matsayin ƙofar inganci a duk ƙungiya, daidai irin ma'aunin da aka ƙarfafa, mai bayyana sosai da batu 1.2 yake gargaɗi cewa ya fi fallasa ga yaudara. Ƙungiyoyin babban kamfani da gwamnati da suka kafa buƙatar kashi coverage gabaɗaya ba tare da dubawar tasiri da aka haɗa ba, a zahiri, suna ƙarfafa
daidai tsarin yaudarar iyaka da wannan littafi ya bayyana: gwaji marasa daraja da aka rubuta kawai don kaiwa lamba, ba tare da ingantawa mai kama a hana lahani na gaske ba.

## Muhimman Ƙa'idoji

- **Coverage yana auna aiwatarwa, ba tabbatarwa ba.** Layin da gwaji ya gudanar ba ya faɗin ko gwajin ya duba komai mai ma'ana game da shi.
- **Maƙasudin coverage ba tare da dubawar tasiri ba saiti ne na misali na dokar Goodhart** (batu 1.2): lambar tana inganta yayin da ainihin inganci ba ya inganta.
- **Mutation testing cikon coverage ne wanda ya zama dole**, ba maye gurbinsa ba; yi amfani da duka biyu tare.
- **Coverage ya fi amfani a matsayin tushe fiye da maƙasudin da za a ƙara zuwa matsakaici.** Ƙaramar lamba tana bayyana lamba da ba a gwada ba gaske; bin 100% sau da yawa yana samar da ƙarancin riba ko riba mara kyau.
- **Coverage na hanyoyi masu muhimmanci ya fi daidaitaccen coverage gabaɗaya muhimmanci.** Ba duk lamba ba ce take ɗaukar haɗari iri ɗaya idan ta gaza.

## Shawarwari

### Yi amfani da coverage don nemo lamba da ba a gwada ba, ba a matsayin maƙasudin da za a ƙara zuwa matsakaici ba

Ɗauki rahoton coverage da farko a matsayin taswirar abin da ba shi da gwaji kwata-kwata, wanda bayani ne mai amfani gaske, maimakon maki da za a tura zuwa 100%. Lamba mai coverage sifili gibi ne na gaske da ya cancanci rufewa; ƙimar marginal ta tura coverage daga 85% zuwa 95% yawanci ta fi ƙasa nesa kuma sau da yawa ba ta cancanci ƙoƙarin da yake ɗauka ba, musamman idan wannan ƙoƙarin yana samar da
gwaji marasa daraja kawai don kaiwa mafi girman lamba.

### Haɗa kowane maƙasudin coverage da mutation testing

Kayan aikin **mutation testing** suna shigar da ƙananan kurakurai cikin lambarka ta atomatik, suna juya mai kwatantawa, suna canza yanayin iyaka, sannan suna gudanar da saitin gwajinka a kan kowace sigar da aka canza. Saitin gwaji da "yake kashe" (yake faɗuwa a kan) yawancin mutants yana tabbatar da halin gaske; saitin gwaji da babban line coverage amma ƙaramin kashi na kashe mutants yana aiwatar da lamba ba tare
da duba ta da ma'ana ba. Wannan haɗin shi ne shingen kariya mafi tasiri guda a kan yaudarar maƙasudin coverage, kuma wannan littafi yana ba da shawarar sa a matsayin al'ada ta yau da kullum, ba dabarar zamani ko ta zaɓi ba.

### Fifita coverage da mutation testing a hanyoyi masu muhimmanci da farko

Ba duk lamba ba ce take ɗaukar haɗari iri ɗaya. Hanyar sarrafa biyan kuɗi, binciken tabbatar da shaida, ko rubutun ƙaura bayanai ta cancanci gwaji mai tsauri nesa fiye da rahoton gudanarwa da ba a yi amfani da shi da wuya. Maimakon bin coverage iri ɗaya a duk lamba, gano hanyoyin lambarka mafi haɗari, mafi muhimmanci sakamako ka tattara ƙoƙarin coverage da mutation testing
a can da farko, kana karɓar ƙaramin coverage a lambar da ke da ƙarancin haɗari gaske a matsayin musaya ta da gangan, mai sani maimakon rashin kulawa.

### Kalli takamaiman tsarin yaudarar coverage

Hanyoyin da suka fi yawa na yaudarar coverage, da zarar ya zama maƙasudi, sun haɗa da: gwaji da suke kiran aiki amma ba sa tabbatar da komai mai ma'ana game da sakamakonsa (yaudarar iyaka ta batu 1.2 da aka yi amfani da ita ga wannan ma'auni), kashe ko share gwaji da suke faɗuwa maimakon gyara ainihin matsalar, da cire lamba mai wuyar gwadawa daga ƙididdigar coverage gaba ɗaya maimakon magance
dalilin da yake sa ta zama mai wuyar gwadawa. Bincika samfurin gwaji kai tsaye lokaci-lokaci, ka karanta ainihin tabbatarwarsu, maimakon dogara da kashin coverage kaɗai.

### Kafa tushen coverage, ba rufin coverage ba, a bututun CI naka

Saita bututun build ɗinka ya gaza idan coverage ya faɗi ƙasa da tushe da aka amince da shi ga sabuwar lamba, yana hana koma baya, maimakon buƙatar kowane canji ya tura lambar gabaɗaya sama. Wannan bambanci yana da muhimmanci: tushe yana kare daga komawa baya ba tare da haifar da matsin lamba na hawa mara ƙarewa iri ɗaya da yake samar da gwaji marasa daraja da aka rubuta kawai don ƙara lambar kaɗan.

## Fa'idodi da Rashin Fa'idodi

| Hanya | Fa'idodi | Rashin fa'ida |
| --- | --- | --- |
| Kashin coverage kaɗai | Mai arha, mai sauƙi, kayan aiki da yawa suna tallafa masa | Ana yaudararsa cikin sauƙi; yana auna aiwatarwa, ba tabbatarwa ba |
| Coverage tare da mutation testing | Yana tabbatar da gwaji suna duba halin gaske, yana tsayayya wa yaudara | Mafi tsada a lissafi; yana buƙatar jarin kayan aiki |
| Maƙasudin coverage iri ɗaya a duk lamba | Mai sauƙin faɗi da tilastawa | Yana ɓata ƙoƙari a lamba mai ƙarancin haɗari; yana saka jari ƙasa da haɗari a wani wuri |
| Coverage bisa haɗari, hanyoyi masu muhimmanci da farko | Yana tattara ƙoƙari inda ya fi muhimmanci | Yana buƙatar hukunci don gano hanyoyi masu muhimmanci gaske daidai |

Babban saɓani shi ne **sauƙi da gaskiya**. Kashin coverage guda yana da sauƙin ba da rahoto da kafa shi a matsayin maƙasudi, amma wannan sauƙi daidai shi ne yake sa a yaudare shi cikin sauƙi da zarar ya zama lambar da aka ƙarfafa. Warware saɓanin ta karɓar ƙarin sarƙaƙiyar mutation testing da fifiko bisa haɗari a matsayin farashin siginar gaskiya, kuma ta sanar da tawagarka a fili dalilin da ƙaramin coverage
gabaɗaya, da aka tattara daidai a hanyoyi masu muhimmanci kuma aka goyi bayan babban kashi na kashe mutants, ya fi daraja fiye da mafi girma, mafi daidaitaccen rarraba amma ƙasa da tabbatarwa mai tasiri.

## Tambayoyin tattaunawa da tawagarka

1. **Menene kashin kashe mutants ɗinmu a hanyoyin lambarmu mafi haɗari, kuma yaya yake kwatantawa da kashin coverage a lamba ɗaya?** Babban gibi tsakanin babban lambar coverage da ƙaramin kashin kashe mutants shi ne mafi bayyanannen alama cewa coverage kaɗai ba ya gaya maka abin da kake tsammanin yana gaya maka.

2. **Mun taɓa rubuta gwaji musamman don ƙara lambar coverage, da ƙarancin tunani na gaske game da abin da ya kamata ya tabbatar?** Ku yi gaskiya a nan; wannan yana faruwa fiye da yadda tawagogi suke so su yarda, musamman a ƙarƙashin matsin wa'adi lokacin da ƙofar coverage take toshe haɗawa.

3. **Ƙoƙarin coverage ɗinmu an tattara shi a hanyoyin lambarmu mafi haɗari, ko an rarraba shi daidai ba tare da la'akari da sakamakon idan lambar ta gaza ba?** Taswira rarraba coverage ɗinku na yanzu a kan kimanta haɗari na gaskiya na lambarku ka nemi rashin daidaito.

4. **Mun taɓa kashe ko share gwajin da ya faɗi maimakon gyara ainihin matsalar da ya bayyana?** Wannan yana ɗaya daga cikin mafi lalata siffofin yaudarar coverage, domin yana cire kariya ta gaske yayin da lambar coverage da aka ba da rahoto na iya motsawa kaɗan kaɗai.

5. **Bututun CI ɗinmu yana tilasta tushen coverage ga sabuwar lamba, ko yana tura wa rufin da ke ƙara hawa ba tare da la'akari da raguwar riba ba?** Tattauna ko ƙirar ƙofar ku ta yanzu tana haifar da ƙarfafawar da ta dace, kariya daga koma baya, ko wadda ba ta dace ba, matsin hawa mara ƙarewa da yake ba da lada ga cika gwaji marasa daraja.

6. **Wace lamba a cikin lambarmu aka cire daga ƙididdigar coverage, kuma wannan cirewar ta dace ko tana ɓoye ainihin gibin gwaji?** Duba ainihin tsarin cire ku; na kowa ne wannan jeri ya girma a shiru tsawon lokaci ba tare da wani ya sake duba ko kowace cirewa har yanzu ta dace ba.

## Mahangar Ɓangarori

**Sabon kamfani.** Maƙasudan coverage na hukuma yawanci ba lallai ba ne a wannan farkon; mai da hankalin ƙoƙarin rubuta gwaji kai tsaye a hanyoyin lambarka mafi haɗari, mafi muhimmanci ga kasuwanci (yawanci biyan kuɗi ko dabarun aikin tushe) maimakon bin kashi gabaɗaya a lambar da har yanzu take canzawa da sauri kuma wataƙila za a sake rubuta ta mafi yawa nan ba da jimawa ba.

**Ƙaramar sana'a.** Yawancin dandalin CI suna ba da rahoton coverage ta atomatik da ƙaramin farashin saiti; yi amfani da shi musamman don gano lamba mai muhimmanci da ba a gwada ba kwata-kwata maimakon bin takamaiman kashi, ka yi la'akari da mutation testing kawai da zarar kana da ƙarfin injiniya don yin aiki a kan abin da ya bayyana.

**Babban kamfani.** Maƙasudan coverage gabaɗaya, na duk ƙungiya kuskure ne na kowa kuma mai sakamako a wannan sikelin, domin suna ƙarfafa daidai yaudarar da wannan batu ya bayyana a tawagogi da yawa a lokaci guda. Kafa tsammanin coverage bisa haɗari da ya bambanta bisa mahimmancin sabis, ka saka jari a kayayyakin mutation testing don tsarinku mafi haɗari musamman.

**Gwamnati.** Buƙatun coverage wani lokaci suna bayyana a takardun saye ko bin ƙa'ida a matsayin wakili maras laushi, mai sauƙin bayyanawa na tabbatar da inganci. Inda zai yiwu, haɗa kowane kashin coverage da kwangila ta buƙata da buƙatar mutation-testing ko tasiri bisa lahani, don ƙarfafawar kwangila kada ta ba da lada ba da gangan ba ga daidai cika gwaji marasa daraja da wannan batu yake gargaɗi a kai.

## Misalai

**Babban kamfani.** Shugabannin wani dandalin kasuwancin e-commerce sun kafa buƙatar coverage 95% a duk kamfani ga duk sabuwar lamba, da aka tilasta a matsayin ƙofar CI mai tauri. Bincike bayan shekaru biyu, da guguwar lahani a production a lambar da ake tsammanin an gwada ta da kyau ya jawo, ya gano kashin kashe mutants ƙasa da 40% a mafi yawan lambar: tawagogi sun kasance suna rubuta gwaji da suke aiwatar da hanyoyin lamba ba tare da
tabbatar da halinsu da ma'ana ba, kawai don gamsar da ƙofar ƙarƙashin matsin wa'adi. Kamfanin ya maye gurbin buƙatar coverage ta gabaɗaya da manufar mataki bisa haɗari: coverage mai tsauri tare da mutation testing na tilas sama da iyakar kashe mutants 80% ga lambar biyan kuɗi da tabbatar da shaida, da ƙaramin tushen coverage ga kayan aikin cikin gida masu ƙarancin haɗari, wanda ya rage ɓatar ƙoƙarin gwaji kuma ya inganta ƙimar lahani a bayyane a hanyoyi masu muhimmanci gaske.

**Gwamnati.** Tsarin cancantar fa'idodi na hukumar lafiyar jama'a an buƙace shi bisa kwangila ya kiyaye 90% test coverage ƙarƙashin yarjejeniyar mai kaya da ke haɓaka shi. Bitar bayan matsala, bayan wani babban lahani na lissafin cancanta ya isa production duk da cika buƙatar coverage, ta gano cewa aikin da ke da alhakin ya cim ma coverage ɗinsa gaba ɗaya ta gwaji da suka kira aikin da shigarwa masu inganci amma ba su taɓa gwada yanayin iyaka ko shigarwa mara inganci ba, daidai inda lahanin ya faru.
Kwangilar mai kaya da hukumar ta sake gyarawa yanzu tana buƙatar maki na mutation-testing da aka rubuta tare da coverage ga kowace lambar lissafin cancanta, tana rufe takamaiman gibin da ya bar gwaji masu bin ƙa'ida amma marasa tasiri su gamsar da kwangilar.

## Hujjar Kasuwanci: dalilai, ROI da TCO

Ribar haɗa coverage da mutation testing ita ce kama gibi tsakanin ingancin gwaji da ake gani da na gaske kafin ya kashe lahani a production. Misalin e-commerce na sama yana nuna tsarin a bayyane: buƙatar coverage kaɗai ta samar da ƙarya ta tsaro da guguwar lahani ta bayyana a ƙarshe a farashi mafi girma nesa fiye da jarin mutation-testing da zai kama gibin da wuri.

Cikakken farashin mallaka ya ƙunshi farashin lissafi na mutation testing, wanda ya fi tsada a gudanar fiye da na'urar coverage mai sauƙi kuma saboda haka yawanci ana keɓe shi ga lamba mai muhimmanci maimakon duk lambar, ƙari da lokacin injiniya don fassara sakamako da yin aiki a kai. Wannan farashi ya dace musamman ga lamba mafi haɗari, inda farashin gibi da ba a gano ba a ingancin gwaji ya fi girma.

## Mummunan Halaye da Tarkuna

- **Ɗaukar kashin coverage a matsayin hukuncin inganci kai tsaye:** yana auna aiwatarwa, ba tabbatarwa ba.
- **Rubuta gwaji musamman don gamsar da ƙofar coverage:** yana samar da daidai tsarin yaudarar iyaka, marar daraja da batu 1.2 yake gargaɗi a kai.
- **Kashe ko share gwaji da suke faɗuwa maimakon gyara ainihin matsalar:** yana cire kariya ta gaske yayin da da kyar yake shafar lambar da aka ba da rahoto.
- **Amfani da maƙasudin coverage iri ɗaya ba tare da la'akari da haɗarin lamba ba:** yana ɓata ƙoƙari a lamba mai ƙarancin haɗari kuma yana saka jari ƙasa a hanyoyi masu muhimmanci gaske.
- **Barin jerin cirewa ya girma a shiru tsawon lokaci:** yana ɓoye ainihin gibin gwaji a bayan adadin coverage mai daidai a fasaha amma mai ɓatarwa.
- **Bin rufin coverage maimakon tushen coverage:** yana haifar da matsin hawa mara ƙarewa da yake ba da lada ga cika gwaji fiye da tabbatarwa ta gaske.

## Matakan Balaga

- **Mataki na 1, Farawa:** Ba a auna coverage, ko ana auna shi ba daidai ba, ba tare da tushe, maƙasudi, ko duba tasiri ba.
- **Mataki na 2, Haɓakawa:** Ana da maƙasudin coverage kuma ana bin sa, amma babu mutation testing ko fifiko bisa haɗari da ke sanar da yadda ake rarraba ƙoƙari.
- **Mataki na 3, Daidaitawa:** Ana tilasta tushen coverage da daidaito a CI, da fifiko bisa haɗari da ke jagorantar inda ƙoƙarin coverage yake taruwa.
- **Mataki na 4, Gudanarwa:** Mutation testing yana gudana a lamba mai muhimmanci, da iyakar kashe mutants da ake bi da dole a cika tare da coverage, kuma ana duba jerin cirewa lokaci-lokaci.
- **Mataki na 5, Tsarawa:** Ƙungiyar za ta iya nuna takamaiman raguwar lahani da aka danganta ga fifikon da mutation testing ya sanar, kuma bayanan coverage da tasiri tare suna sanar da shawarwarin jarin gwaji kai tsaye.

## Ra'ayoyin tattaunawa

1. Menene kashin kashe mutants ɗinmu a hanyar lambarmu mafi muhimmanci guda, kuma mun ma san shi?
2. Mun taɓa rubuta gwaji mara daraja kawai don gamsar da ƙofar coverage?
3. Ƙoƙarin coverage ɗinmu a yanzu an tattara shi inda haɗari ya fi girma, ko an rarraba shi daidai?
4. Wace lamba ce aka cire daga ƙididdigar coverage a yanzu, kuma wannan cirewar har yanzu ta dace?
5. Jarin mutation-testing a tsarinmu mafi haɗari zai cancanci farashin lissafinsa?

## Muhimman Abubuwan Koyo

- Test coverage yana auna **aiwatarwa, ba tabbatarwa ba**; layin da aka rufe ba ya faɗin ko an duba shi da ma'ana.
- Haɗa coverage da **mutation testing** don tabbatar da gwaji suna kama kurakurai na gaske, ba kawai suna gudanar da lamba ba.
- Tattara ƙoƙarin gwaji a **hanyoyi masu muhimmanci, masu haɗari** maimakon bin coverage iri ɗaya a duk lamba.
- Yi amfani da coverage a matsayin **tushe don kare daga koma baya**, ba rufin da za a ƙara zuwa matsakaici ba.
- Kalli takamaiman tsarin yaudarar coverage: **gwaji marasa daraja, gwaji da aka kashe da suka faɗi, da jerin cirewa da suke girma a shiru**.

## Majiyoyi da Ƙarin Karatu

- *Working Effectively with Legacy Code*, na Michael Feathers (dabarar coverage ga lamba da ake da ita, mai wuyar gwadawa).
- Jia, Yue, da Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): cikakken bincike kan dabarun mutation testing da tasirinsu.
- *xUnit Test Patterns*, na Gerard Meszaros (tsarin ƙirar gwaji da ya dace da rubuta gwaji masu tasiri gaske, ba masu gamsar da coverage kawai ba).
- *Accelerate: The Science of Lean Software and DevOps*, na Nicole Forsgren, Jez Humble da Gene Kim (alaƙar ayyukan gwaji da aikin isarwa).
