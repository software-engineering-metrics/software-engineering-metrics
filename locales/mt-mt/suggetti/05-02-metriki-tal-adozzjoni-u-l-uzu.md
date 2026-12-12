# 5.2 Metriki tal-adozzjoni u l-użu tal-features

## Ħarsa ġenerali u motivazzjoni

**L-adozzjoni tal-features** tkejjel jekk in-nies li feature nbniet għalihom fil-fatt jużawhiex, b'liema rata, u jekk dak l-użu jippersistix maż-żmien. Hija, f'sens dirett ħafna, il-kontroll tar-realtà fuq kulma l-Partijiet 2 sa 4 ta' dan il-ktieb ikejlu: organizzazzjoni tista' tagħmel deployments ta' spiss, iżżomm esperjenza eċċellenti tal-iżviluppatur, u tikkonsenja kodiċi ttestjat b'mod impekkabbli, u xorta tibni affarijiet li ħadd ma jrid. Id-data tal-adozzjoni hija fejn organizzazzjoni tal-inġinerija ssir taf jekk l-output tagħha kkonnettjax ma' xi riżultat reali xejn, li hija eżattament id-distinzjoni input-output-riżultat li s-suġġett 1.3 introduċa applikata għall-aktar każ konkret f'dan il-ktieb: feature speċifika u kkonsenjata.

It-tħassib ċentrali ta' dan is-suġġett huwa li d-data tal-adozzjoni, aktar minn kważi kull familja oħra ta' metriki f'dan il-ktieb, hija faċli biex titkejjel b'mod li jipprella aktar milli jinforma. Feature tista' turi adozzjoni inizjali impressjonanti purament mill-kurżità jew espożizzjoni furzata (modal li jidher kemm utent iridu kif ukoll le) waqt li l-konsenja ġenwina u sostnuta ta' valur, imkejla billi n-nies jibqgħux jużawha ladarba n-novità tgħib, tgħid storja kompletament differenti. Li tiddistingwi adozzjoni ġenwina minn spike temporanja hija l-isfida teknika ewlenija ta' dan is-suġġett, u li tiżbalja fiha rutinarjament twassal lill-organizzazzjonijiet biex jiċċelebraw features li bil-kwiet ifallu u jabbandunaw oħrajn li kienu għadhom qed jibdew isibu l-udjenza tagħhom.

Għal timijiet kbar, id-data tal-adozzjoni tal-features hija dik li tagħmel il-prijoritizzazzjoni tal-pjan direzzjonali bbażata fuq l-evidenza aktar milli mmexxija minn min jappoġġja b'mod l-aktar persważiv ix-xogħol tat-tim tiegħu stess. L-organizzazzjonijiet tal-intrapriża li jimmaniġġjaw portafolli kbar ta' prodotti jeħtieġu data tal-adozzjoni biex jidentifikaw liema investimenti qed jiggwadanjaw postu; l-organizzazzjonijiet tal-gvern li jibnu servizzi diġitali li jħarsu lejn iċ-ċittadin jeħtiġuha biex juru li l-investiment pubbliku pproduċa servizzi li n-nies fil-fatt jużaw, mhux biss servizzi li teknikament jeżistu.

## Prinċipji ewlenin

- **L-adozzjoni inizjali u l-adozzjoni sostnuta huma sinjali differenti.** Spike mill-kurżità jew espożizzjoni furzata mhix l-istess bħal konsenja ta' valur ġenwin u dejjiemi.
- **L-adozzjoni għandha titkejjel kontra l-udjenza li nbniet għaliha**, mhux kontra l-bażi tal-utenti kollha tiegħek mingħajr distinzjoni.
- **Feature b'adozzjoni baxxa mhix awtomatikament falliment.** Tista' tkun skoperta ħażin, immirata ħażin, jew sempliċement ġdida; investiga qabel ma tikkonkludi.
- **Iż-żamma tal-użu timporta aktar minn stampa waħda tal-adozzjoni.** Segwi jekk in-nies li ppruvaw feature jibqgħux jerġgħu lura għaliha.
- **Id-data tal-adozzjoni hija esposta għall-manipulazzjoni permezz ta' espożizzjoni furzata jew dark patterns.** Numru nfiħ billi tagħmel feature diffiċli biex tiġi evitata mhux sinjal ġenwin.

## Rakkomandazzjonijiet

### Iddistingwi l-prova inizjali miż-żamma sostnuta

Segwi żewġ numri separati: il-persentaġġ tal-udjenza fil-mira tiegħek li jipprova feature mill-inqas darba (adozzjoni inizjali), u l-persentaġġ li għadhom jużawha wara perjodu sinifikanti, bħal erba' jew tmien ġimgħat (adozzjoni miżmuma). Feature bi prova inizjali għolja u żamma baxxa tissuġġerixxi li l-iskopribbiltà ħadmet iżda l-feature nnifisha ma tatx biżżejjed valur biex iżżomm lin-nies jiġu lura, dijanjożi differenti ħafna, u tiswija differenti ħafna, minn prova inizjali baxxa b'żamma għolja, li tissuġġerixxi feature ġenwinament siewja li mhux biżżejjed nies jafu dwarha.

### Iddefinixxi l-udjenza fil-mira b'mod preċiż qabel ma tkejjel l-adozzjoni

L-adozzjoni mkejla kontra l-bażi tal-utenti kollha tiegħek tista' tqarraq jekk feature kienet maħsuba biss għal segment speċifiku: feature għall-amministraturi tal-intrapriża mkejla kontra bażi ta' utenti l-aktar individwali dejjem se tidher li għandha adozzjoni terribbli, irrispettivament minn kemm fil-fatt taqdi tajjeb lin-nies li nbniet għalihom. Iddefinixxi l-udjenza intiża b'mod espliċitu qabel il-varar, u kejjel l-adozzjoni kontra dak id-denominatur speċifiku, mhux l-għadd totali tal-utenti tiegħek.

### Investiga l-adozzjoni baxxa qabel ma tikkonkludi li feature falliet

Numru baxx ta' adozzjoni għandu diversi kawżi possibbli li jitolbu risponsi differenti ħafna: il-feature ġenwinament mhix siewja, il-feature hija siewja iżda skoperta ħażin (l-utenti ma jafux li teżisti), il-feature hija siewja iżda spjegata ħażin (l-utenti jarawha iżda ma jifhmux l-iskop tagħha), jew it-tieqa tal-kejl hija sempliċement qasira wisq biex feature li tiġi adottata aktar bil-mod tkun sabet l-udjenza tagħha s'issa. Investiga liema minn dawn tapplika qabel ma tiddeċiedi li tinvesti aktar, tiddisinja mill-ġdid, jew tneħħiha mill-użu.

### Oqgħod attent għall-adozzjoni nfiħa permezz ta' espożizzjoni furzata jew [dark patterns](https://en.wikipedia.org/wiki/Dark_pattern)

Numru ta' adozzjoni mmexxi minn feature li hija diffiċli biex tiġi evitata, fluss ta' onboarding intrużiv, modal li utent irid ineħħi, default li huwa diffiċli biex jinbidel, mhux qed ikejjel il-konsenja ta' valur ġenwin, u li tiċċelebrah daqslikieku hekk kien jirrepeti l-mudell ta' manipulazzjoni ta' sostituzzjoni tas-suġġett 1.2 f'forma ta' prodott. Qabbel in-numri mhux ipproċessati ta' adozzjoni ma' sinjal ta' sodisfazzjon jew stil Net Promoter għall-feature speċifika fejn fattibbli, sabiex espożizzjoni furzata li ma tinbidilx f'sodisfazzjon ġenwin tinqabad aktar milli tiġi ċċelebrata.

### Ikkonnettja t-tendenzi tal-adozzjoni lura għal deċiżjonijiet speċifiċi tal-prodott u tal-inġinerija

Meta l-adozzjoni titla' jew tinżel b'mod mhux mistenni, segwi l-bidla lura għal deċiżjoni speċifika, bidla fl-interfaċċa, bidla fil-settings default, spinta ta' marketing, titjib jew rigressjoni fil-prestazzjoni, aktar milli tittratta l-moviment bħala misteru mhux spjegat. Dan jikkonnettja d-data tal-adozzjoni ma' tagħlim azzjonabbli tal-prodott u tal-inġinerija, billi jagħlaq iċ-ċirku bejn bidla speċifika u l-effett imkejjel tagħha fuq l-użu reali.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Kejl kontra l-bażi totali tal-utenti | Sempliċi, denominatur wieħed | Qarrieqi għal features immirati lejn segment speċifiku |
| Kejl kontra udjenza fil-mira definita | Rifless ġust u preċiż tal-ilħiq intiż | Jeħtieġ definizzjoni deliberata tal-udjenza qabel il-varar |
| Prova inizjali biss | Sinjal mgħaġġel, disponibbli malajr wara l-varar | Jaqbeż jekk il-feature tagħtix valur dejjiemi |
| Prova inizjali flimkien maż-żamma | Jiddistingwi l-kurżità mill-valur ġenwin | Jeħtieġ li tistenna aktar fit-tul (ġimgħat) qabel ma toħroġ stampa sħiħa |

It-tensjoni ċentrali hija **veloċità kontra onestà**. Id-data tal-prova inizjali hija disponibbli kważi immedjatament wara l-varar u tissodisfa l-pressjoni organizzattiva biex tirrapporta riżultati kmieni, iżda ma tistax tiddistingwi l-kurżità jew l-espożizzjoni furzata minn valur ġenwin u dejjiemi waħedha. Solvi t-tensjoni billi tirrapporta d-data tal-prova inizjali kmieni u ttikkettata b'mod ċar bħala preliminari, waqt li timpenja ruħek pubblikament għal qari taż-żamma ta' segwitu f'intervall fiss u ddeterminat minn qabel, sabiex l-entużjażmu bikri ma jiibsx fi storja ta' suċċess mhux eżaminata qabel ma s-sinjal reali kellu ċans joħroġ.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Għall-aktar feature tagħna kkonsenjata reċentement, nafu l-prova inizjali u l-użu miżmum separatament, jew biss numru magħqud wieħed?** Jekk jeżisti biss numru magħqud, dik il-lakuna taħbi eżattament id-distinzjoni kurżità-kontra-valur li dan is-suġġett jittratta bħala ċentrali.

2. **L-udjenza fil-mira tagħna għal din il-feature ġiet definita b'mod espliċitu qabel il-varar, u qed inkejlu l-adozzjoni kontra dak il-grupp speċifiku?** Iċċekkja jekk id-denominatur kurrenti tal-adozzjoni tiegħek jaqbilx ma' min il-feature fil-fatt inbniet għalih, jew jekk huwiex dilwit billi jitkejjel kontra popolazzjoni usa' irrelevanti.

3. **Għal feature b'adozzjoni baxxa, investigajna liema mid-diversi kawżi possibbli, valur baxx, skopribbiltà fqira, spjegazzjoni fqira, żmien insuffiċjenti, fil-fatt tapplika?** Għaddi minn din il-lista dijanjostika speċifika għal feature reali u kurrenti b'adozzjoni baxxa aktar milli tmur b'default lejn "għandha ma tkunx siewja."

4. **Xi parti min-numru tagħna rrappurtat tal-adozzjoni hija nfiħa permezz ta' espożizzjoni furzata, default intrużiv, jew modal li jeħtieġ jiġi mwarrab, aktar milli użu ġenwin u volontarju?** Kun onest hawn; dan huwa mudell komuni u faċli biex taqa' fih, speċjalment taħt pressjoni biex turi riżultati pożittivi bikrin.

5. **Meta l-adozzjoni ta' feature ċċaqalqet b'mod sinifikanti, stajna nsegwu dak il-moviment lura għal bidla speċifika li għamilna?** Jekk it-tweġiba normalment hija "m'aħniex ċerti," dik il-lakuna tillimita kemm l-organizzazzjoni tiegħek tista' fil-fatt titgħallem mid-data tal-adozzjoni tagħha stess maż-żmien.

6. **Nqabblu n-numri tal-adozzjoni ma' xi sinjal ta' sodisfazzjon għall-istess feature, jew nsegwu biss l-użu mhux ipproċessat?** Numru għoli ta' adozzjoni mqabbel ma' sodisfazzjon baxx huwa sinjal ta' twissija li l-użu mhux ipproċessat waħdu kien jitlef għal kollox.

## Perspettiva skont is-settur

**Startup.** L-adozzjoni tal-features ta' spiss hija l-aktar sinjal importanti waħdani li kumpanija żagħżugħa għandha, marbut mill-qrib mal-adattament tal-prodott għas-suq innifsu. Segwi ż-żamma speċifikament, mhux biss il-prova inizjali, mill-ewwel varar ta' feature nnifsu, peress li li tiddistingwi l-valur ġenwin mill-kurżità bikrija hija kritika meta s-sopravivenza tal-kumpanija tista' tiddependi fuq li tikseb din id-dijanjożi tajba.

**Negozju żgħir.** Il-biċċa l-kbira tal-pjattaformi tal-analitika jirrapportaw data bażika tal-użu b'setup minimu; id-dixxiplina ewlenija hija li tiddefinixxi b'mod ċar l-udjenza fil-mira tiegħek qabel ma tkejjel, aktar milli tirrapporta l-adozzjoni kontra l-bażi tal-klijenti kollha tiegħek irrispettivament minn min feature speċifika fil-fatt inbniet għalih.

**Intrapriża.** Id-data tal-adozzjoni f'din l-iskala hija essenzjali għal prijoritizzazzjoni ġusta u bbażata fuq l-evidenza tal-pjan direzzjonali fuq portafoll kbir ta' prodotti, u d-dixxiplina li tiddistingwi l-prova inizjali miż-żamma sostnuta timporta aktar hawn, peress li bażi ta' utenti kbira biżżejjed tista' tipproduċi spike inizjali li tidher impressjonanti għal kważi kull varar irrispettivament mill-valur reali.

**Gvern.** L-adozzjoni ta' servizz diġitali li jħares lejn iċ-ċittadin hija miżura diretta u konkreta ta' jekk l-investiment pubbliku nbidilx f'benefiċċju pubbliku reali, u ta' spiss hija metrika ferm aktar persważiva għal korp ta' sorveljanza minn għadd ta' konsenja jew attività. Ikkejjel l-adozzjoni kontra l-popolazzjoni li s-servizz fil-fatt inbena biex jaqdi, u kun onest dwar l-ostakli (litteriżmu diġitali, aċċess, għarfien) li jistgħu jispjegaw adozzjoni baxxa lil hinn mid-disinn tas-servizz innifsu.

## Eżempji

**Intrapriża.** Kumpanija ta' softwer għall-ġestjoni tal-proġetti nediet feature ġdida ta' editjar kollaborattiv u ċċelebrat rata impressjonanti ta' prova inizjali ta' 60% fl-ewwel ġimagħtejn. Qari ta' segwitu taż-żamma fi tmien ġimgħat wera li biss 8% ta' dawk li ppruvaw inizjalment kienu għadhom jużaw il-feature regolarment, li żvela li r-rata għolja ta' prova kienet immexxija kważi għal kollox minn tooltip ta' onboarding prominenti u diffiċli biex jitneħħa aktar milli interess ġenwin u sostnut. Investigazzjoni tal-feedback kwalitattiv minn dawk li ppruvaw kmieni u waqfu jużaw il-feature żvelat problema speċifika u li tista' tiġi rranġata ta' użabbiltà, mudell ta' interazzjoni mhux intuwittiv, li disinn mill-ġdid immirat indirizza, u l-użu miżmum kważi ttripplika wara t-tiswija, għalkemm qatt ma avviċina n-numru qarrieqi u għoli tal-prova inizjali.

**Gvern.** Servizz nazzjonali tal-impjiegi nieda għodda ġdida online ta' tqabbil tax-xogħol, inizjalment irrappurtat l-adozzjoni kontra l-bażi kollha tal-utenti rreġistrati tal-aġenzija, billi pproduċa persentaġġ baxx u skoraġġanti li hedded il-finanzjament kontinwu tal-programm. Analiżi riveduta, li kejlet l-adozzjoni speċifikament kontra s-subsett ta' utenti rreġistrati li attivament kienu qed ifittxu xogħol fl-industriji fil-mira tal-għodda, l-udjenza intiża attwali, wriet rata ta' adozzjoni ferm ogħla u aktar preċiża. Magħquda ma' kampanja mmirata ta' komunikazzjoni speċifikament lejn dik l-udjenza definita, u qari sussegwenti taż-żamma li wera użu sostnut b'saħħtu fost dawk li adottawha, il-programm żgura finanzjament kontinwu abbażi tal-metrika kkoreġuta u mmirata onestament aktar milli l-figura oriġinali dilwita b'mod qarrieqi.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-kejl rigoruż tal-adozzjoni tal-features huwa investiment tal-pjan direzzjonali bbażat fuq l-evidenza: organizzazzjoni li tista' tiddistingwi valur ġenwin u miżmum minn prova inizjali mmexxija mill-kurżità tista' b'fiduċja tinvesti aktar f'features li verament jaħdmu u tidderieġi mill-ġdid l-isforz 'il bogħod minn dawk li le, aktar milli tiġri wara spike inizjali qarrieqi jew tabbanduna qabel iż-żmien feature ġenwinament siewja iżda li tiġi skoperta bil-mod.

L-ispiża totali tas-sjieda hija l-aktar strumentazzjoni tal-analitika, normalment diġà disponibbli fil-biċċa l-kbira tal-pjattaformi moderni ta' analitika tal-prodott, flimkien mad-dixxiplina li tiddefinixxi b'mod espliċitu l-udjenzi fil-mira u timpenja ruħha għal qari ta' segwitu taż-żamma aktar milli tieqaf f'sinjal bikri u mhux komplut. Dik id-dixxiplina tiswa ftit u tipprevjeni l-iżball ferm aktar għali li taqra ħażin jew suċċess falz jew falliment falz.

## Anti-mudelli u nases

- **Tirrapporta biss il-prova inizjali, qatt iż-żamma:** ma tistax tiddistingwi l-kurżità jew l-espożizzjoni furzata minn valur ġenwin u dejjiemi.
- **Tkejjel l-adozzjoni kontra d-denominatur żbaljat:** tiddilwi jew tonfoħ is-sinjal għal features immirati lejn segment speċifiku tal-udjenza.
- **Tikkonkludi li feature falliet mingħajr ma tinvestiga l-kawża speċifika** tal-adozzjoni baxxa: tirriskja li tabbanduna feature ġenwinament siewja iżda skoperta ħażin jew imwaqqta ħażin.
- **Tiċċelebra adozzjoni nfiħa permezz ta' espożizzjoni furzata jew dark patterns:** eżempju min-naħa tal-prodott tal-manipulazzjoni ta' sostituzzjoni tas-suġġett 1.2.
- **Qatt ma ssegwi l-moviment tal-adozzjoni lura għal deċiżjonijiet speċifiċi:** tillimita t-tagħlim organizzattiv mid-data tal-organizzazzjoni stess.
- **Issegwi l-użu mingħajr ebda sinjal imqabbel ta' sodisfazzjon:** titlef il-każ fejn użu għoli jeżisti flimkien ma' valur jew sodisfazzjon ġenwin baxx.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** L-adozzjoni ma titkejjelx, jew jiġi rrappurtat biss numru wieħed bikri u mhux miżmum ta' prova.
- **Livell 2, Żvilupp (Develop):** Jeżisti xi traċċar tal-adozzjoni, iżda l-udjenzi fil-mira mhumiex definiti b'mod preċiż u ż-żamma titkejjel b'mod inkonsistenti.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-prova inizjali u l-adozzjoni miżmuma t-tnejn jiġu segwiti b'mod konsistenti kontra udjenza fil-mira definita b'mod preċiż għal kull feature kbira.
- **Livell 4, Ġestjoni (Manage):** Il-features b'adozzjoni baxxa jiġu investigati b'mod sistematiku għal kawża għerq speċifika qabel deċiżjoni biex jiġu ddisinjati mill-ġdid jew imneħħija; l-adozzjoni hija mqabbla mad-data tas-sodisfazzjon.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Id-data tal-adozzjoni direttament u rutinarjament tinforma l-prijoritizzazzjoni tal-pjan direzzjonali u d-deċiżjonijiet ta' investiment, u l-organizzazzjoni tista' ssegwi movimenti speċifiċi tal-adozzjoni lura għal deċiżjonijiet speċifiċi tal-prodott u tal-inġinerija b'fiduċja.

## Ideat għad-diskussjoni

1. X'inhi feature reċenti fejn il-prova inizjali u l-adozzjoni miżmuma tagħna qalu stejjer differenti ħafna?
2. L-udjenza fil-mira tal-aħħar feature tagħna ġiet definita b'mod preċiż qabel il-varar, jew biss wara?
3. Liema feature b'adozzjoni baxxa jixirqilha investigazzjoni onesta tal-kawża għerq qabel ma niddeċiedu l-fata tagħha?
4. Xi parti mir-rappurtar kurrenti tagħna tal-adozzjoni hija nfiħa permezz ta' espożizzjoni furzata?
5. It-tqabbil tad-data tal-adozzjoni mad-data tas-sodisfazzjon x'kien jiżvela dwar il-feature tagħna l-aktar użata?

## Punti ewlenin

- Iddistingwi **l-prova inizjali miż-żamma sostnuta**; spike mill-kurżità jew espożizzjoni furzata mhix valur ġenwin u dejjiemi.
- Ikkejjel l-adozzjoni kontra **udjenza fil-mira definita b'mod preċiż**, mhux bażi ta' utenti usa' irrelevanti.
- **Investiga l-kawża speċifika** ta' adozzjoni baxxa qabel ma tikkonkludi li feature falliet; diversi kawżi differenti ħafna jitolbu risponsi differenti ħafna.
- Oqgħod attent għall-adozzjoni **nfiħa permezz ta' espożizzjoni furzata jew dark patterns**, u qabbel l-adozzjoni ma' **sinjal ta' sodisfazzjon** biex taqbad dan.
- **Segwi l-moviment tal-adozzjoni lura għal deċiżjonijiet speċifiċi** biex tibdel id-data f'tagħlim organizzattiv ġenwin.

## Referenzi u qari addizzjonali

- *Lean Analytics*, minn Alistair Croll u Benjamin Yoskovitz (metriki azzjonabbli kontra metriki tal-vanità applikati għad-data tal-użu tal-prodott).
- *Continuous Discovery Habits*, minn Teresa Torres (il-konnessjoni tad-deċiżjonijiet tal-prodott mal-evidenza tar-riżultati tal-klijenti, inkluża data tal-adozzjoni).
- *Hooked: How to Build Habit-Forming Products*, minn Nir Eyal (żamma u formazzjoni ta' drawwiet, u l-linja etika bejn valur ġenwin u dark patterns).
- *Measure What Matters*, minn John Doerr (stabbiliment ta' miri orjentati lejn ir-riżultati applikabbli għall-miri tal-adozzjoni).
