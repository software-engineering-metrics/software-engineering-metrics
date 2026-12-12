# 7.1 Il-bidla ta' paradigma tal-AI ġenerattiva

## Ħarsa ġenerali u motivazzjoni

Għall-biċċa l-kbira tal-istorja tal-inġinerija tas-softwer, il-kitba tal-kodiċi kienet bil-mod u teħtieġ sforz biżżejjed li l-volum mhux ipproċessat ta' output, linji miktuba, commits magħmula, features ikkonsenjati, ikkorrela mill-inqas b'mod laxk mal-isforz reali u, b'mod imperfett, mal-valur reali. Dik il-korrelazzjoni qatt ma kienet perfetta, is-suġġett 3.4 ddedika suġġett sħiħ għal għaliex il-metriki tal-attività jqarrqu anke f'dinja qabel l-AI, iżda kienet qawwija biżżejjed li ħafna organizzazzjonijiet bnew programmi ta' metriki fuq is-suppożizzjoni impliċita li aktar kodiċi prodott ġeneralment fisser aktar xogħol magħmul. L-assistenti tal-kodifikazzjoni bl-[AI ġenerattiva](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) kissru dik is-suppożizzjoni b'mod deċiżiv: għodda issa tista' tipproduċi volum kbir ta' kodiċi li jidher plawsibbli f'sekondi, bi frazzjoni tal-ispiża preċedenti, u dak il-volum waħdu ma jgħidlek kważi xejn dwar jekk il-kodiċi li jirriżulta jaħdimx, jistax jinżamm, jew jaqdix xi skop reali.

Il-pretensjoni ewlenija ta' dan is-suġġett hija li din hija bidla ta' paradigma, mhux bidla inkrementali fl-għodda. Bidla ta' paradigma tbiddel dak li l-istrumenti eżistenti tiegħek fil-fatt jkejlu, mhux biss liema valuri jirrapportaw. Speedometer xorta jkejjel il-veloċità wara li tbiddel magna ta' karozza; diversi metriki ta' dan il-ktieb ma jissopravivux din it-tranżizzjoni daqshekk nadif. Il-frekwenza tad-deployment (suġġett 2.10) tista' titla' għax l-AI aċċellerat xogħol ġenwinament siewi, jew għax l-AI għamlitha trivjalment faċli li tiġġenera ħafna bidliet żgħar u ta' valur baxx; in-numru waħdu ma jistax jiddistingwi t-tnejn aktar, b'mod li kien jista' fil-biċċa l-kbira, b'kawtela xierqa, qabel. L-istess loġika tapplika b'saħħa akbar għall-għadd mhux ipproċessat ta' commits, linji ta' kodiċi, u volum ta' pull requests, li s-suġġett 3.4 diġà wissa dwarhom kollha bħala metriki individwali, issa amplifikati f'riskju relevanti wkoll fil-livell tat-tim u tal-organizzazzjoni.

Għal timijiet kbar, din il-bidla waslet aktar malajr milli l-prattika ta' kejl tal-biċċa l-kbira tal-organizzazzjonijiet setgħet tadatta għaliha, u l-lakuna bejn il-veloċità tal-adozzjoni u l-adattament tal-kejl hija fejn jgħix ir-riskju reali f'din il-parti. L-organizzazzjonijiet tal-intrapriża li jkomplu jirrapportaw metriki tal-attività tal-era qabel l-AI mingħajr aġġustament jirriskjaw li jiċċelebraw metrika li bil-kwiet waqfet tikkorrela mal-valur; l-organizzazzjonijiet tal-gvern li jevalwaw investiment f'għodda tal-AI jeħtieġu fehma ċara ta' eżattament liema metriki għadhom affidabbli u liema le, qabel ma jimpenjaw ruħhom għal deċiżjonijiet ta' akkwist jew politika mibnija fuq suppożizzjonijiet tal-kejl skaduti.

## Prinċipji ewlenin

- **Din hija bidla ta' paradigma f'dak li l-metriki jkejlu, mhux bidla inkrementali.** Xi metriki eżistenti bil-kwiet waqfu jfissru dak li kienu jfissru.
- **Il-volum ta' output qatt ma kien proxy affidabbli għall-valur, u issa sar attivament mhux affidabbli.** It-twissija tas-suġġett 3.4 dejjem kienet korretta; din il-bidla tagħmel li tinjoraha ferm aktar għalja.
- **Il-lakuna bejn il-veloċità tal-adozzjoni tal-AI u l-veloċità tal-adattament tal-kejl hija r-riskju reali.** L-organizzazzjonijiet jadottaw l-għodda aktar malajr milli jerġgħu jikkunsidraw il-metriki tagħhom.
- **Mhux kull metrika f'dan il-ktieb hija affettwata bl-istess mod.** Il-metriki tar-riżultati (Parti 5) huma ferm aktar reżiljenti għal din il-bidla mill-metriki tal-attività u l-output mhux ipproċessat.
- **Din il-bidla hija fl-industrija kollha u għadha għaddejja, mhux aġġustament ta' darba.** Stenna bidla kontinwa hekk kif l-għodda u l-mudelli tal-adozzjoni tagħha jkomplu jevolvu.

## Rakkomandazzjonijiet

### Awditja s-sett eżistenti tiegħek ta' metriki b'mod espliċitu għall-validità fl-era tal-AI

Għaddi mid-dashboard kurrenti tiegħek u, għal kull metrika, staqsi direttament: tim li juża l-għajnuna tal-AI bil-qawwa iżda ma jipproduċi l-ebda valur reali aktar minn qabel kien juri qari mtejjeb fuq din il-metrika. L-għadd tal-attività, il-frekwenza tal-commits, u l-frekwenza mhux ipproċessata tad-deployment (mingħajr garanzija ta' stabbiltà mqabbla, suġġett 2.10) huma l-aktar esposti. Il-metriki tar-riżultati mill-Parti 5, ir-rata tal-ħarba tad-difetti, l-adozzjoni tal-features, ir-riżultati tan-negozju, huma relattivament reżiljenti, peress li jkejlu r-riżultat attwali aktar milli l-volum ta' attività li pproduċieh.

### Erġa' eżamina speċifikament il-frekwenza tad-deployment u l-lead time, b'attenzjoni mtejba għall-garanziji

Is-suġġett 2.10 diġà wissa dwar il-manipulazzjoni ta' sostituzzjoni, li taqsam xogħol sinifikanti f'deployments trivjali biex tonfoħ l-għadd. L-AI ġenerattiva tagħmel dan il-mudell speċifiku ta' manipulazzjoni drammatikament orħos u aktar faċli biex jiġi prodott, anke mhux intenzjonalment, peress li bidliet trivjali assistiti mill-AI issa huma kważi b'xejn biex jiġu ġġenerati. Issikka l-garanzija tiegħek tar-rata tal-falliment tal-bidliet (suġġett 2.10) speċifikament fi proporzjon ma' kemm tim adotta bil-qawwa l-iżvilupp assistit mill-AI, u oqgħod attent għat-tendenzi tad-daqs tad-deployment aktar mill-qrib minn qabel.

### Ittratta l-kapaċità tar-reviżjoni tal-kodiċi bħala bottleneck ġdid u kritiku

Jekk l-għajnuna tal-AI żżid drammatikament il-volum ta' kodiċi propost għar-reviżjoni, l-istadju tar-reviżjoni (suġġett 2.9), diġà ta' spiss l-akbar kontributur għall-ħin ta' stennija fil-pipeline tal-konsenja, isir restrizzjoni saħansitra aktar qawwija. Reviewer mitlub jevalwa volum ferm ogħla ta' kodiċi ġġenerat mill-AI bl-istess ritmu bħal qabel inevitabbilment jew se jnaqqas il-veloċità tal-pipeline jew inaqqas il-fond tar-reviżjoni, eżattament ir-riskju tat-timbru awtomatiku li s-suġġett 2.9 diġà wissa dwaru, issa taħt pressjoni sinifikament akbar. Immonitorja l-fond tar-reviżjoni u l-garanziji tal-kwalità b'attenzjoni mtejba hekk kif il-volum tal-kodiċi ġġenerat mill-AI jitla'.

### Tassumix li l-kodiċi ġġenerat mill-AI jġorr l-istess profil ta' difetti bħall-kodiċi miktub mill-bnedmin

Evidenza bikrija u esperjenza tal-prattikanti jissuġġerixxu li l-kodiċi ġġenerat mill-AI jista' jkollu profil ta' difetti differenti mill-kodiċi miktub mill-bnedmin: loġika li tidher plawsibbli iżda hija ħażina b'mod sottili, trattament iġġenerat b'fiduċja iżda mhux korrett tal-każijiet tat-tarf, jew kodiċi li jgħaddi minn reviżjoni superfiċjali għax jidher idjomatiku u raġonevoli, iżda fil-fatt ma ġiex raġunat b'mod ġenwin bi fehim tal-kuntest speċifiku tas-sistema. Ittratta dan bħala ipoteżi li tixraq li tiġi ttestjata b'mod attiv kontra d-data tiegħek stess tad-difetti li jaħarbu (suġġett 5.1), billi timmarka d-difetti skont jekk il-kodiċi li oriġina minnu kienx sostanzjalment iġġenerat mill-AI, aktar milli tassumi li r-relazzjonijiet storiċi tar-rata tad-difetti li l-organizzazzjoni tiegħek bniet il-prattiki tagħha tal-kwalità madwarhom għadhom jgħoddu mingħajr bidla.

### Aġġorna l-karta tal-metriki u l-proċess ta' governanza tiegħek b'mod espliċitu għal din il-bidla

Skont id-dixxiplina ta' governanza tas-suġġett 1.4, tħallix din il-bidla sseħħ lill-programm tal-metriki tiegħek b'mod passiv. Erġa' żur b'mod espliċitu l-karta tal-metriki tiegħek, billi ssemmi liema metriki jeħtieġu garanziji ġodda, liema jeħtieġu rtirar, u liema għadhom affidabbli, bħala deċiżjoni deliberata ta' governanza aktar milli tiżżerżiq mhux eżaminat. Iddokumenta r-raġunament, peress li dan huwa eżattament it-tip ta' bidla definizzjonali u kuntestwali li s-suġġett 1.4 iwissi li inkella tista' sseħħ bil-kwiet u tiġi skoperta biss ferm aktar tard.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Tkompli tirrapporta metriki qabel l-AI mingħajr bidla | L-ebda tfixkil, rappurtar familjari | Tirriskja li tiċċelebra metriki li bil-kwiet waqfu jikkorrelaw mal-valur |
| Awditjar sħiħ tas-sett tal-metriki u reviżjoni deliberata | Tirrestawra kejl affidabbli | Teħtieġ sforz analitiku reali u ġestjoni tal-bidla organizzattiva |
| Tabbanduna l-metriki tal-attività u l-output għal kollox | Tneħħi direttament l-aktar riskju espost | Titlef xi sinjal kuntestwali leġittimament utli (il-kawtela tas-suġġett 3.4) |
| Issikka l-garanziji mingħajr awditu sħiħ | Aktar mgħaġġel biex jiġi implimentat | Tista' titlef metriki li l-espożizzjoni tagħhom hija inqas ovvja mill-każijiet l-aktar ċari |

It-tensjoni ċentrali hija **kontinwità tal-kejl kontra validità tal-kejl**. L-organizzazzjonijiet b'mod li jinftiehem jippreferu jkomplu jirrapportaw metriki familjari b'modi familjari, peress li li tbiddel programm tal-metriki għandu spiża organizzattiva u tfixkil reali. Iżda li tkompli tirrapporta metrika li bil-kwiet waqfet tkejjel dak li kienet tkejjel huwa agħar minn tfixkil, huwa direzzjoni ħażina attiva. Solvi t-tensjoni billi tittratta dan bħala eżattament it-tip ta' bidla deliberata u dokumentata ta' governanza li s-suġġett 1.4 jiddeskrivi, li tfixkel fit-terminu qasir iżda meħtieġa biex iżżomm il-metriki tal-organizzazzjoni onesti.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Għal kull metrika fuq id-dashboard tagħna, tim li juża l-għajnuna tal-AI bil-qawwa iżda ma jipproduċi l-ebda valur reali aktar kien juri qari mtejjeb?** Għaddi mill-metriki tiegħek b'mod espliċitu b'dan it-test; dawk li jfalluh huma l-kandidati tal-ogħla prijorità tiegħek għal garanziji riveduti jew irtirar.

2. **Il-frekwenza tad-deployment jew il-volum tal-commits tagħna telgħu minn meta adottajna l-għajnuna tal-kodifikazzjoni bl-AI, u ċċekkjajna jekk ir-rata tal-falliment tal-bidliet jew ir-rata tad-difetti ċċaqalqux b'mod korrispondenti?** Iġbed id-data mqabbla attwali aktar milli tassumi riżultat pożittiv jew negattiv.

3. **Il-kapaċità tagħna tar-reviżjoni tal-kodiċi qed iżżomm il-pass ma' kwalunkwe żieda fil-volum tal-kodiċi assistit mill-AI, jew il-fond tar-reviżjoni bil-kwiet qed jittiekel taħt pressjoni miżjuda?** Iċċekkja l-metriki tal-istadju tar-reviżjoni (suġġett 2.9) speċifikament għal sinjali li r-riskju tat-timbru awtomatiku qed jintensifika.

4. **Nimmarkaw id-difetti skont jekk il-kodiċi li oriġina minnu kienx sostanzjalment iġġenerat mill-AI, u jekk iva, x'turi dik id-data s'issa?** Jekk bħalissa ma timmarkax dan, iddiskuti x'kien jeħtieġ biex tibda, peress li din id-data hija direttament relevanti għal jekk is-suppożizzjonijiet storiċi tiegħek tal-kwalità għadhomx jgħoddu.

5. **Ergajna żorna deliberatament il-karta tal-metriki tagħna (suġġett 1.4) fid-dawl ta' din il-bidla, jew il-prattika tagħna tal-kejl sempliċement baqgħet għaddejja mingħajr bidla?** Jekk it-tweġiba onesta hija t-tieni, dik il-lakuna hija eżattament dik li dan is-suġġett jirrakkomanda li tingħalaq l-ewwel.

6. **Kif kienet tidher li l-organizzazzjoni tagħna tinqabad mhux ippreparata minn din il-bidla, waqt li tiċċelebra metrika li kienet diġà waqfet tfisser dak li ħsibna li kienet tfisser?** Dan l-esperiment tal-ħsieb konkret u xi ftit skomdu jgħin jimmotiva l-awditu li dan is-suġġett jirrakkomanda qabel, aktar milli wara, li dak ix-xenarju fil-fatt iseħħ.

## Perspettiva skont is-settur

**Startup.** L-adozzjoni mgħaġġla ta' għodda tal-AI hija komuni u ta' spiss vantaġġ kompetittiv ġenwin, iżda l-istess veloċità li tagħmel l-adozzjoni attraenti tagħmel it-tiżżerżiq mhux eżaminat tal-metriki aktar probabbli. Ibni d-drawwa li tiċċekkja l-metriki tar-riżultati (Parti 5) flimkien ma' xi qligħ ta' effiċjenza li tirrapporta mill-adozzjoni tal-AI, aktar milli tirrapporta titjib fil-veloċità waħdu.

**Negozju żgħir.** L-għajnuna tal-kodifikazzjoni bl-AI tista' testendi b'mod sinifikanti l-kapaċità ta' tim żgħir, iżda irreżisti t-tentazzjoni li tirrapporta żidiet fl-output mhux ipproċessat bħala suċċess mingħajr ambigwità mingħajr ma tiċċekkja l-garanziji tal-kwalità; tim żgħir għandu inqas kapaċità li jassorbi problema tal-kwalità mhux skoperta minn organizzazzjoni akbar b'aktar ridondanza.

**Intrapriża.** L-iskala ta' dan ir-riskju tiżdied b'mod sinifikanti hawn, peress li l-adozzjoni tal-AI fuq għexieren jew mijiet ta' timijiet fl-istess ħin tista' ċċaqlaq il-validità tal-metriki fl-organizzazzjoni kollha qabel ma xi tim wieħed jinnota l-mudell lokalment. Wettaq l-awditu tas-sett tal-metriki li dan is-suġġett jirrakkomanda fil-livell organizzattiv, mhux biss tim wara tim, u aġġorna l-governanza (suġġett 1.4) b'mod ċentrali u espliċitu.

**Gvern.** L-organizzazzjonijiet tas-settur pubbliku ta' spiss jadottaw teknoloġija ġdida b'aktar kawtela, iżda l-metriki u l-benchmarks użati biex jevalwaw programmi tat-teknoloġija tal-gvern ta' spiss jittieħdu minn jew jitqabblu ma' data tal-industrija tas-settur privat li hija nnifisha qed tiċċaqlaq taħt din l-istess pressjoni. Ifhem b'mod espliċitu liema benchmarks tal-industrija li tqabbel kontrihom ġew affettwati minn din il-bidla qabel ma tużahom biex tistabbilixxi aspettattivi jew tevalwa l-prestazzjoni.

## Eżempji

**Intrapriża.** Il-mexxejja tal-inġinerija ta' kumpanija tat-teknoloġija finanzjarja nnutaw li l-frekwenza tad-deployment kienet telgħet kważi 40% fiż-żewġ kwarti wara l-adozzjoni wiesgħa ta' assistent tal-kodifikazzjoni bl-AI, u inizjalment irrappurtaw dan bħala rebħa ċara ta' produttività fi preżentazzjoni lill-bord. Analiżi ta' segwitu aktar bir-reqqa, imqanqla mill-mistoqsija ta' membru xettiku tal-bord dwar jekk il-kwalità kinitx ġiet iċċekkjata, sabet li r-rata tal-falliment tal-bidliet kienet telgħet kważi flimkien mal-frekwenza tad-deployment, billi ġġibet għal kollox lura l-qligħ apparenti ladarba l-metrika tal-istabbiltà mqabbla ġiet eżaminata fil-fatt. Ir-rappurtar rivedut tal-kumpanija issa jippreżenta l-frekwenza tad-deployment u r-rata tal-falliment tal-bidliet flimkien b'mod espliċitu kull meta jsiru pretensjonijiet ta' produttività assistiti mill-AI, billi jevita l-pretensjoni preċedenti, kważi pubblika, u qarrieqa.

**Gvern.** Dipartiment tal-IT ta' gvern ta' stat li kien qed jippilota l-għajnuna tal-kodifikazzjoni bl-AI għal subsett tat-timijiet tal-inġinerija tiegħu sab li l-output mhux ipproċessat tal-kodiċi għal kull inġinier kien żdied b'mod sostanzjali, figura inizjalment iċċitata b'mod favorevoli f'reviżjoni interna tal-pilota. Analiżi aktar mill-qrib, imqanqla mill-inkorporazzjoni tal-gwida ta' dan il-ktieb fil-qafas tal-evalwazzjoni tad-dipartiment, eżaminat ir-rata tal-ħarba tad-difetti għal xogħol assistit mill-AI kontra mhux assistit mill-AI speċifikament u sabet rata ta' difetti modestament ogħla fil-kohorta assistita mill-AI, ikkonċentrata fit-trattament tal-każijiet tat-tarf għal ċirkostanzi taċ-ċittadini mhux tas-soltu li l-għodda tal-AI ma kinitx ġiet esposta għalihom matul it-taħriġ. Din is-sejba ma waqqfitx il-pilota iżda wasslet għal żieda speċifika u mmirata fir-rigoru tar-reviżjoni għal bidliet assistiti mill-AI li jmissu l-loġika tal-każijiet tat-tarf tal-eliġibbiltà, billi tindirizza r-riskju attwali li l-metrika tal-output mhux ipproċessat waħedha qatt ma kienet tiżvela.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq it-twettiq ta' dan l-awditu b'mod proattiv huwa li tevita imbarazzament pubbliku jew fil-livell tal-bord minn li tirrapporta metrika li tirriżulta, taħt skrutinju, li ma kejlet xejn reali, eżattament ix-xenarju li l-eżempju tat-teknoloġija finanzjarja hawn fuq kważi pproduċa. Organizzazzjoni li tmur quddiem din il-bidla żżomm il-kredibbiltà mal-partijiet interessati tagħha; waħda li tinqabad tirrapporta metrika vojta tħallas spiża reputazzjonali reali, u fil-biċċa l-kbira li setgħet tiġi evitata.

L-ispiża totali tas-sjieda hija l-isforz analitiku biex tawditja s-sett eżistenti tal-metriki, issikka l-garanziji, u taġġorna d-dokumentazzjoni tal-governanza, investiment ta' darba u moderat relattivament għar-riskju kontinwu li tkompli tirrapporta metriki li bil-kwiet waqfu jkejlu dak li jippretendu li jkejlu. Din l-ispiża wkoll terġa' sseħħ f'livell aktar baxx, peress li din il-bidla għadha għaddejja, mhux avveniment ta' darba, u awditu perjodiku hekk kif l-għodda u l-mudelli tal-adozzjoni jkomplu jevolvu huwa żieda raġonevoli u permanenti għal kadenza tal-governanza tal-metriki.

## Anti-mudelli u nases

- **Tkompli tirrapporta metriki tal-attività tal-era qabel l-AI mingħajr bidla u mingħajr kritika:** tirriskja li tiċċelebra metrika li bil-kwiet waqfet tikkorrela mal-valur reali.
- **Tirrapporta żidiet fil-frekwenza tad-deployment jew fil-volum tal-output mingħajr il-garanzija tal-istabbiltà mqabbla:** tirrepeti t-twissija tas-suġġett 2.10 b'riskji sinifikament ogħla taħt l-iżvilupp assistit mill-AI.
- **Tassumi li l-kodiċi ġġenerat mill-AI jġorr l-istess profil ta' difetti bħall-kodiċi miktub mill-bnedmin mingħajr ma tiċċekkja:** suppożizzjoni mhux ittestjata li tista' tkun attivament żbaljata.
- **Tħalli l-fond tar-reviżjoni jittiekel bil-kwiet taħt volum miżjud ta' kodiċi ġġenerat mill-AI:** ir-riskju tat-timbru awtomatiku mis-suġġett 2.9, intensifikat.
- **Tittratta din il-bidla bħala aġġustament ta' darba aktar milli tħassib kontinwu:** l-għodda u l-mudelli tal-adozzjoni tagħha jkomplu jevolvu, u l-prattika tal-kejl teħtieġ iżżomm il-pass.
- **Tqabbel kontra benchmarks tal-industrija mingħajr ma tifhem jekk dawk il-benchmarks ċċaqalqux huma stess taħt l-istess pressjoni:** tirriskja sens falz ta' prestazzjoni relattiva.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki tal-era qabel l-AI jiġu rrappurtati mingħajr bidla, bl-ebda għarfien li l-adozzjoni tal-AI setgħet affettwat il-validità tagħhom.
- **Livell 2, Żvilupp (Develop):** Jeżisti xi għarfien tal-bidla, iżda ma sar l-ebda awditu sistematiku tas-sett eżistenti tal-metriki.
- **Livell 3, Standardizzazzjoni (Standardize):** Sar awditu sħiħ tas-sett tal-metriki, b'garanziji ssikkati u metriki dokumentati bħala affettwati jew reżiljenti, fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** Id-difetti u r-riżultati tal-kwalità jiġu mmarkati u segwiti b'mod attiv skont il-livell ta' għajnuna tal-AI biex jiġu ttestjati, mhux assunti, li r-relazzjonijiet storiċi tal-kwalità tal-organizzazzjoni għadhom jgħoddu.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni għandha prattika matura u kontinwa li terġa' teżamina l-metriki tagħha hekk kif l-għodda tal-AI u l-mudelli tal-adozzjoni jkomplu jevolvu, u tista' tindika deċiżjonijiet speċifiċi ta' governanza meħuda b'mod proattiv b'rispons għal din il-bidla aktar milli b'reazzjoni wara li toħroġ problema.

## Ideat għad-diskussjoni

1. Liema mill-metriki kurrenti tagħna l-aktar kienet tipprella tim li juża l-għajnuna tal-AI bil-qawwa iżda ma jipproduċi l-ebda valur reali aktar?
2. Il-frekwenza tad-deployment tagħna telgħet minn meta adottajna l-AI, u r-rata tal-falliment tal-bidliet ċċaqalqet magħha?
3. Nimmarkaw ir-riżultati tal-kwalità skont il-livell ta' għajnuna tal-AI, u x'kienet turi dik id-data?
4. Il-kapaċità tagħna tar-reviżjoni qed iżżomm il-pass ma' kwalunkwe żieda fil-volum tal-kodiċi ġġenerat mill-AI?
5. Kontra liema benchmark tal-industrija nqabblu lilna nfusna bħalissa, u ċċaqlaqx huwa stess taħt din il-pressjoni?

## Punti ewlenin

- L-AI ġenerattiva hija **bidla ta' paradigma f'dak li diversi metriki eżistenti jkejlu**, mhux bidla inkrementali fl-għodda; xi metriki bil-kwiet waqfu jfissru dak li kienu jfissru.
- **Il-metriki tal-attività u l-output mhux ipproċessat huma l-aktar esposti**; il-metriki tar-riżultati (Parti 5) huma relattivament reżiljenti.
- **Issikka l-garanziji, speċjalment ir-rata tal-falliment tal-bidliet**, fi proporzjon mal-adozzjoni tal-iżvilupp assistit mill-AI.
- **Ittestja, tassumix, jekk il-kodiċi ġġenerat mill-AI jġorrx profil ta' difetti differenti** mill-kodiċi miktub mill-bnedmin, bl-użu ta' data mmarkata tad-difetti li jaħarbu.
- Ittratta dan bħala **tħassib kontinwu, mhux ta' darba, tal-governanza** (suġġett 1.4), peress li l-għodda u l-mudelli tal-adozzjoni tagħha jkomplu jevolvu.

## Referenzi u qari addizzjonali

- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (il-pedament tal-kejl ibbażat fuq ir-riżultati li dan is-suġġett jargumenta li jsir aktar, mhux inqas, importanti taħt din il-bidla).
- Ir-riċerka ta' GitHub dwar il-programmazzjoni bil-par bl-AI u l-produttività tal-iżviluppatur (riċerka tal-industrija dwar l-effetti li jistgħu jitkejlu tal-iżvilupp assistit mill-AI).
- Il-programm DevOps Research and Assessment ta' Google Cloud, [dora.dev](https://dora.dev/) (riċerka kontinwa State of DevOps li tinkorpora s-sejbiet dwar l-adozzjoni tal-AI fis-snin reċenti).
- *The Tyranny of Metrics*, minn Jerry Z. Muller (il-każ ġenerali għall-iskettiċiżmu lejn il-metriki bbażati fuq il-volum, direttament relevanti hekk kif il-volum tal-output isir irħis).
