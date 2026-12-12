# Introduzzjoni

Dan il-ktieb huwa gwida ta' ħidma għall-kejl sew tal-[inġinerija tas-softwer](https://en.wikipedia.org/wiki/Software_engineering), għal timijiet minn startup ta' ħames persuni sa intrapriża b'eluf ta' inġiniera jew aġenzija tal-gvern li tirrapporta kontra qafas statutorju tal-prestazzjoni. Jeżisti għax il-biċċa l-kbira tal-pariri dwar il-metriki huma jew sommarju ta' qafas bl-ebda dettall operattiv, jew il-lista tal-features ta' fornitur ta' għodda. Dan il-ktieb jipprova ma jkun la wieħed u lanqas l-ieħor: għandu opinjoni dwar x'għandek tkejjel, huwa espliċitu dwar kif kull metrika tiġi mmanipulata, u huwa prattiku dwar kif tmexxi programm tal-metriki li tim jafdah aktar milli jibża' minnu.

## Għal min huwa

L-udjenza primarja huma n-nies li jagħżlu x'organizzazzjoni tkejjel: il-mexxejja tal-inġinerija, l-inġiniera staff u prinċipali, it-timijiet tal-pjattaforma u DevOps, u l-maniġers tal-programm u tal-prodott. L-udjenza sekondarja hija kwalunkwe inġinier li jrid jifhem ir-raġunament wara dashboard li jintalab iċaqlaq, u kif jikkontesta metrika li waqfet taqdi l-iskop tagħha. M'għandekx bżonn taqrah minn qoxra sa qoxra. Kull suġġett joqgħod waħdu, jiddikjara l-prinċipji tiegħu l-ewwel, u jispiċċa b'punti prattiċi, mudell ta' maturità, u referenzi.

## Kif inhu organizzat il-ktieb

Il-ktieb huwa maqsum f'**partijiet** (numri sħaħ) u **suġġetti** (deċimali). Is-suġġett **N.0** jintroduċi kull parti u jispjega kif is-suġġetti tagħha jirrelataw ma' xulxin; is-suġġetti **N.1, N.2, …** jkopru s-suġġetti fil-fond.

- **Parti 1, Il-Fundamenti tal-Kejl:** għaliex tkejjel xejn, il-liġi ta' Goodhart u l-psikoloġija tal-manipulazzjoni, l-għażla tar-riżultati fuq l-output, il-governanza u s-sjieda, is-sorsi tad-data, u l-litteriżmu statistiku li kull programm tal-metriki jeħtieġ.
- **Parti 2, Metriki tal-Fluss:** il-Flow Framework, l-oġġetti tal-fluss tiegħu u l-ħames metriki tal-fluss, il-cycle time, it-teorija tal-kjuwijiet, il-metriki klassiċi tal-value stream Lean, il-metriki tal-pull request u r-reviżjoni tal-kodiċi, u l-qafas DORA bħala suġġett ta' referenza.
- **Parti 3, Esperjenza tal-Iżviluppatur u l-Qafas SPACE:** il-qafas SPACE u l-ħames dimensjonijiet tiegħu, u kif tmexxi stħarriġ tal-esperjenza tal-iżviluppatur mingħajr ma jsir konkors tal-popolarità.
- **Parti 4, Metriki tal-Kodiċi u tal-Kwalità:** il-kumplessità, il-kopertura u l-effettività tat-testijiet, il-churn u l-hotspots, l-analiżi statika, id-dejn tekniku, u d-dokumentazzjoni.
- **Parti 5, Metriki tal-Prodott u tan-Negozju:** id-difetti maħruba, l-adozzjoni tal-features, ir-riżultati tal-klijent u tan-negozju, l-ekonomija tal-unità, u r-redditu fuq l-investiment.
- **Parti 6, Metriki tal-Affidabbiltà, l-Operazzjonijiet, u s-Sigurtà:** SLIs, SLOs, u baġits tal-iżbalji, metriki tal-inċidenti, on-call u kapaċità, u metriki tas-sigurtà u l-vulnerabbiltà.
- **Parti 7, Metriki fl-Era tal-AI:** il-bidla ta' paradigma tal-AI ġenerattiva, kif tkejjel l-iżvilupp assistit mill-AI, ir-riskju tal-inflazzjoni tal-metriki, u għaliex it-telemetrija tar-riżultati ssir in-north star hekk kif l-output jirħas.
- **Parti 8, Il-Bini ta' Programm tal-Metriki:** id-disinn ta' dashboard, li tibni kontra li tixtri, il-varar tal-metriki mingħajr ma tqajjem il-biża', mudell ta' maturità, u pjan direzzjonali inkrementali tal-adozzjoni.
- **Parti 9, Appendiċi:** glossarju, referenza tad-definizzjonijiet u l-formuli tal-metriki, listi ta' kontroll, mudelli, awtoevalwazzjoni tal-maturità, referenzi, u indiċi.

## Prinċipji ta' gwida

Tmien prinċipji jiffurmaw is-sinsla tal-ktieb:

1. **Kejl li jsir mira ma jibqax kejl tajjeb.** Iddisinja kontra l-liġi ta' Goodhart mill-bidu, mhux wara li tidher id-distorsjoni.
2. **Ir-riżultati fuq l-output fuq l-attività.** Agħti piż f'kull sett ta' metriki lil dak li nbidel għall-klijent jew għan-negozju, mhux lil dak li t-tim ipproduċa jew kemm kien okkupat.
3. **Kull metrika b'inċentiv teħtieġ garanzija.** Qabbel il-veloċità mal-kwalità, il-fluss ta' produzzjoni mal-istabbiltà, u qatt tiġri wara numru wieħed waħdu.
4. **Kejjel is-sistemi, mhux in-nies.** Metrika li tindividwalizza t-tort tkisser il-fiduċja u tistieden il-manipulazzjoni; metrika li tiżvela restrizzjoni tas-sistema tistieden it-titjib.
5. **Ippreferi l-istrumentazzjoni fuq l-awto-rapport fejn tista' tiksibha, u l-awto-rapport fejn ma tistax.** L-għadd tad-deployments jiġi mill-pipeline; is-sodisfazzjon jiġi milli tistaqsi.
6. **Metrika tiggwadanja postha jew tiġi rtirata.** Kull tile fuq dashboard tiswa attenzjoni. Aqta' deliberatament.
7. **Id-definizzjonijiet jimportaw aktar mid-dashboards.** Żewġ timijiet li jikkalkulaw "lead time" b'mod differenti se jqattgħu aktar ħin jargumentaw dwar in-numru milli jaġixxu fuqu.
8. **L-AI ġenerattiva hija raġuni biex terġa' teżamina, mhux biss biex terġa' tistabbilixxi linja bażi.** Meta l-output jirħas, il-metriki mibnija madwar il-volum tal-output jeħtieġu garanziji ġodda, mhux biss miri ġodda.

## Temi trasversali

Il-[liġi ta' Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law) hija t-tema waħda li tgħaddi minn kull parti ta' dan il-ktieb, mhux biss is-suġġett 1.2. Kull suġġett ta' familja ta' metriki jiddikjara kif il-metrika li jkopri tiġi mmanipulata u liema garanzija taqbad dan. L-obbligi ta' rappurtar tal-gvern u tal-intrapriża, fejn metrika tista' ġġorr piż statutorju jew kuntrattwali, jiġu ttrattati bħala inputs tad-disinn mill-bidu sat-tmiem, mhux bħala ħsieb tard limitat għal suġġett wieħed.

## Kif tużah

Adotta b'mod inkrementali; tagħmilx big-bang ta' dashboard fuq tim li qatt ma kellu wieħed. Ibda fejn l-uġigħ huwa l-akbar, uża l-mudell ta' maturità ta' kull suġġett biex issib lilek innifsek onestament, u ħalli l-pjan direzzjonali tal-adozzjoni (suġġett 8.5) jissekwenzja x-xogħol. L-għan mhux ħajt ta' ċarts. Huwa organizzazzjoni li tista' tgħid, bl-evidenza, jekk dak li qed tagħmel jaħdimx, u li tafda n-numri tagħha biżżejjed biex taġixxi fuqhom.
