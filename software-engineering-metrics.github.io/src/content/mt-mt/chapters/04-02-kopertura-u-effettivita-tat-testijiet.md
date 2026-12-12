# 4.2 Kopertura tat-testijiet u effettività tat-testijiet

## Ħarsa ġenerali u motivazzjoni

**[Kopertura tat-testijiet (test coverage)](https://en.wikipedia.org/wiki/Code_coverage)** tkejjel il-persentaġġ ta' kodiċi eżegwit minn suite ta' testijiet: kopertura tal-linji, kopertura tal-friegħi, jew il-kopertura aktar stretta tal-mogħdijiet. Hija waħda mill-metriki l-aktar segwiti b'mod wiesa' f'dan il-ktieb kollu, rħisa biex tiġi kkalkulata, faċli biex tiġi viżwalizzata bħala persentaġġ wieħed, u b'konsegwenza waħda mill-aktar manipulati ta' spiss, eżattament bil-mod li s-suġġett 1.2 ibassar għal kwalunkwe metrika li ssir mira. Suite ta' testijiet tista' tikseb kopertura għolja waqt li ma tivverifika kważi xejn sinifikanti, għax il-kopertura tkejjel jekk il-kodiċi ġiex eżegwit matul tħaddim ta' test, mhux jekk it-test fil-fatt iċċekkjax li l-kodiċi ġab ruħu b'mod korrett.

Din il-lakuna bejn il-kopertura u l-effettività ġenwina tat-test mhijiex nota minuri ta' qiegħ il-paġna; hija t-tħassib ċentrali ta' dan is-suġġett. Test li jsejjaħ funzjoni u ma jasserixxi xejn dwar ir-riżultat tagħha jżid il-kopertura b'mod identiku għal test li jivverifika bir-reqqa l-imġiba tal-funzjoni fuq każijiet tat-tarf. Is-soluzzjoni li dan is-suġġett jirrakkomanda, **it-testing tal-mutazzjoni (mutation testing)**, li jintroduċi deliberatament difetti żgħar u artifiċjali fil-kodiċi u jiċċekkja jekk is-suite ta' testijiet fil-fatt taqbadhomx, hija t-tweġiba diretta għal din il-lakuna, u dan is-suġġett jittrattaha bħala l-kumpliment meħtieġ tal-kopertura, mhux żieda fakultattiva.

Għal timijiet kbar, il-miri tal-kopertura ta' spiss jiġu adottati fl-organizzazzjoni kollha bħala bieb tal-kwalità, preċiżament it-tip ta' metrika b'inċentiv u ta' viżibbiltà għolja li s-suġġett 1.2 iwissi li hija l-aktar esposta għall-manipulazzjoni. L-organizzazzjonijiet tal-intrapriża u tal-gvern li jistabbilixxu rekwiżit ġenerali ta' persentaġġ ta' kopertura mingħajr kontroll tal-effettività mqabbel qed, fil-fatt, jinċentivaw eżattament il-mudell ta' manipulazzjoni tal-limitu li dan il-ktieb jiddeskrivi: testijiet trivjali miktuba purament biex jilħqu numru, bl-ebda titjib korrispondenti fil-prevenzjoni attwali tad-difetti.

## Prinċipji ewlenin

- **Il-kopertura tkejjel l-eżekuzzjoni, mhux il-verifika.** Linja li titħaddem minn test ma tgħid xejn dwar jekk it-test iċċekkjax xi ħaġa sinifikanti dwarha.
- **Mira ta' kopertura mingħajr kontroll tal-effettività hija setup klassiku tal-liġi ta' Goodhart** (suġġett 1.2): in-numru jitjieb waqt li l-kwalità ġenwina le.
- **It-testing tal-mutazzjoni huwa l-kumpliment meħtieġ tal-kopertura,** mhux sostitut; uża t-tnejn flimkien.
- **Il-kopertura hija aktar utli bħala art milli bħala mira li timmassimizza.** Numru baxx jiżvela kodiċi ġenwinament mhux ittestjat; li tiġri wara 100% ta' spiss tipproduċi redditu li jiċkien jew negattiv.
- **Il-kopertura tal-mogħdijiet kritiċi hija aktar importanti minn kopertura uniformi u ġenerali.** Mhux il-kodiċi kollu jġorr riskju ugwali jekk ifalli.

## Rakkomandazzjonijiet

### Uża l-kopertura biex issib kodiċi mhux ittestjat, mhux bħala mira li timmassimizza

Ittratta rapport tal-kopertura primarjament bħala mappa ta' dak li m'għandu l-ebda test xejn, li hija informazzjoni ġenwinament utli, aktar milli bħala punteġġ li timbotta lejn 100%. Kodiċi b'żero kopertura huwa lakuna reali li tixraq li tingħalaq; il-valur marġinali li timbotta l-kopertura minn 85% għal 95% normalment huwa ferm aktar baxx u ta' spiss ma jixraqx l-isforz li jeħtieġ, speċjalment jekk dak l-isforz jipproduċi testijiet ta' valur baxx biss biex jilħaq in-numru ogħla.

### Qabbel kull mira ta' kopertura ma' testing tal-mutazzjoni

L-għodod ta' **testing tal-mutazzjoni** jintroduċu awtomatikament difetti żgħar fil-kodiċi tiegħek, billi jaqilbu operatur ta' tqabbil, ibiddlu kundizzjoni ta' konfini, u mbagħad iħaddmu s-suite ta' testijiet tiegħek kontra kull verżjoni mmutata. Suite ta' testijiet li "toqtol" (tfalli kontra) il-biċċa l-kbira tal-mutanti ġenwinament qed tivverifika l-imġiba; suite ta' testijiet b'kopertura għolja tal-linji iżda rata baxxa ta' qtil tal-mutanti qed teżegwixxi kodiċi mingħajr ma tiċċekkjah b'mod sinifikanti. Dan it-tqabbil huwa l-aktar garanzija effettiva waħdanija kontra l-manipulazzjoni tal-mira tal-kopertura, u dan il-ktieb jirrakkomandah bħala prattika standard, mhux teknika avvanzata jew fakultattiva.

### Ipprijoritizza l-kopertura u t-testing tal-mutazzjoni fuq il-mogħdijiet kritiċi l-ewwel

Mhux il-kodiċi kollu jġorr riskju ugwali. Mogħdija ta' pproċessar ta' pagamenti, kontroll ta' awtentikazzjoni, jew script ta' migrazzjoni tad-data jixirqilhom ittestjar ferm aktar rigoruż minn rapport amministrattiv użat rarament. Minflok ma ssegwi kopertura uniformi fuq il-bażi tal-kodiċi kollha, identifika l-mogħdijiet tal-kodiċi tiegħek bl-ogħla riskju u bl-ogħla konsegwenza u ikkonċentra kemm l-isforz tal-kopertura kif ukoll tat-testing tal-mutazzjoni hemm l-ewwel, billi taċċetta kopertura aktar baxxa fuq kodiċi ġenwinament ta' riskju baxx bħala kompromess deliberat u infurmat aktar milli żvista.

### Oqgħod attent għall-mudelli speċifiċi ta' manipulazzjoni tal-kopertura

L-aktar modi komuni li l-kopertura tiġi manipulata, ladarba ssir mira, jinkludu: testijiet li jsejħu funzjoni iżda ma jasserixxu xejn sinifikanti dwar ir-riżultat (il-manipulazzjoni tal-limitu tas-suġġett 1.2 applikata għal din il-metrika), li tiddiżattiva jew tħassar testijiet li jfallu minflok ma tirranġa l-problema sottostanti, u li teskludi kodiċi diffiċli biex jiġi ttestjat mill-kalkolu tal-kopertura għal kollox minflok ma tindirizza għaliex huwa diffiċli biex jiġi ttestjat. Perjodikament awditja kampjun ta' testijiet direttament, billi taqra l-asserzjonijiet attwali tagħhom, aktar milli tafda l-persentaġġ tal-kopertura waħdu.

### Issettja art tal-kopertura, mhux saqaf tal-kopertura, fil-pipeline CI tiegħek

Ikkonfigura l-pipeline tal-build tiegħek biex tfalli jekk il-kopertura tinżel taħt art miftiehma għal kodiċi ġdid, billi tipprevjeni rigressjoni, aktar milli titlob li kull bidla timbotta n-numru ġenerali ogħla. Din id-distinzjoni hija importanti: art tipproteġi kontra r-reġressjoni mingħajr ma toħloq l-istess pressjoni kontinwa 'l fuq li tipproduċi testijiet ta' valur baxx miktuba purament biex iressqu n-numru ftit aktar 'il fuq.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Persentaġġ tal-kopertura waħdu | Rħis, sempliċi, appoġġat b'mod wiesa' mill-għodod | Faċilment immanipulat; ikejjel l-eżekuzzjoni, mhux il-verifika |
| Kopertura flimkien mat-testing tal-mutazzjoni | Jivverifika li t-testijiet fil-fatt jiċċekkjaw l-imġiba, jirreżisti l-manipulazzjoni | Aktar għaljin komputazzjonalment; jeħtieġ investiment fl-għodda |
| Mira uniformi ta' kopertura fuq il-bażi tal-kodiċi | Sempliċi biex tiġi ddikjarata u infurzata | Tonfoq sforz fuq kodiċi ta' riskju baxx; tinvesti inqas milli meħtieġ relattivament għar-riskju x'imkien ieħor |
| Kopertura bbażata fuq ir-riskju, mogħdijiet kritiċi l-ewwel | Tikkonċentra l-isforz fejn jimporta l-aktar | Teħtieġ ġudizzju biex tidentifika b'mod korrett il-mogħdijiet ġenwinament kritiċi |

It-tensjoni ċentrali hija **sempliċità kontra onestà**. Persentaġġ wieħed tal-kopertura huwa faċli biex jiġi rrappurtat u faċli biex jiġi stabbilit bħala mira, iżda dik is-sempliċità hija eżattament dak li jagħmilha daqshekk faċli biex tiġi manipulata ladarba ssir numru b'inċentiv. Solvi t-tensjoni billi taċċetta l-kumplessità miżjuda tat-testing tal-mutazzjoni u l-prijoritizzazzjoni bbażata fuq ir-riskju bħala l-ispiża ta' sinjal onest, u billi tikkomunika b'mod espliċitu lit-tim tiegħek għaliex numru ġenerali aktar baxx tal-kopertura, ikkonċentrat b'mod korrett fuq il-mogħdijiet kritiċi u msaħħaħ b'rata qawwija ta' qtil tal-mutanti, huwa aktar siewi minn wieħed ogħla u mqassam aktar uniformement iżda vverifikat b'mod inqas effettiv.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **X'inhi r-rata tagħna ta' qtil tal-mutanti fuq il-mogħdijiet tal-kodiċi tagħna bl-ogħla riskju, u kif titqabbel mal-persentaġġ tal-kopertura tagħna fuq l-istess kodiċi?** Lakuna kbira bejn numru għoli tal-kopertura u rata baxxa ta' qtil tal-mutanti hija l-aktar sinjal ċar possibbli li l-kopertura waħedha mhix tgħidlek dak li taħseb li qed tgħidlek.

2. **Qatt ktibna test primarjament biex iżżid numru tal-kopertura, bi ftit ħsieb reali dwar x'għandu jivverifika?** Kun onest hawn; dan jiġri aktar spiss milli t-timijiet jixtiequ jammettu, speċjalment taħt pressjoni ta' skadenza meta bieb tal-kopertura qed jimblokka merge.

3. **L-isforz tal-kopertura tagħna huwa kkonċentrat fuq il-mogħdijiet tal-kodiċi bl-ogħla riskju, jew imxerred b'mod uniformi irrispettivament mill-konsegwenza jekk dak il-kodiċi jfalli?** Immappja d-distribuzzjoni kurrenti tal-kopertura tiegħek kontra evalwazzjoni onesta tar-riskju tal-bażi tal-kodiċi tiegħek u fittex id-diżaqbil.

4. **Qatt iddiżattivajna jew ħassarna test li qed ifalli minflok ma rranġajna l-problema sottostanti li żvela?** Dan huwa wieħed mill-aktar forom dannużi ta' manipulazzjoni tal-kopertura, għax jneħħi protezzjoni reali b'mod attiv waqt li n-numru tal-kopertura rrappurtat jista' bilkemm jiċċaqlaq.

5. **Il-pipeline CI tagħna jinforza art tal-kopertura għal kodiċi ġdid, jew jimbotta għal saqaf dejjem ogħla irrispettivament mir-redditu li jiċkien?** Iddiskuti jekk id-disinn kurrenti tal-bieb tiegħek joħloqx l-inċentiv it-tajjeb, li jipproteġi kontra r-reġressjoni, jew dak żbaljat, pressjoni kontinwa 'l fuq li tippremja mili ta' testijiet ta' valur baxx.

6. **Liema kodiċi fil-bażi tal-kodiċi tagħna huwa eskluż mill-kalkolu tal-kopertura, u dik l-esklużjoni hija ġġustifikata jew qed taħbi lakuna reali fl-ittestjar?** Irrevedi l-konfigurazzjoni attwali tal-esklużjonijiet tiegħek; huwa komuni li din il-lista tikber bil-kwiet maż-żmien mingħajr ma ħadd jerġa' jżur jekk kull esklużjoni għadhiex iġġustifikata.

## Perspettiva skont is-settur

**Startup.** Il-miri formali tal-kopertura ta' spiss mhux meħtieġa daqshekk kmieni; iffoka l-isforz tal-kitba tat-testijiet direttament fuq il-mogħdijiet tal-kodiċi tiegħek l-aktar riskjużi u kritiċi għan-negozju (normalment il-loġika tal-pagamenti jew tal-workflow ewlieni) aktar milli ssegwi persentaġġ ġenerali fuq bażi ta' kodiċi li għadha tinbidel malajr u tista' tinkiteb mill-ġdid b'mod sostanzjali fil-qrib xorta waħda.

**Negozju żgħir.** Il-biċċa l-kbira tal-pjattaformi CI jirrapportaw il-kopertura awtomatikament bi spiża minima ta' setup; użaha primarjament biex tinduna b'kodiċi kritiku kompletament mhux ittestjat aktar milli tiġri wara persentaġġ ta' mira speċifiku, u kkunsidra t-testing tal-mutazzjoni biss ladarba jkollok il-kapaċità tal-inġinerija biex taġixxi fuq dak li jiżvela.

**Intrapriża.** Il-miri ġenerali tal-kopertura fuq l-organizzazzjoni kollha huma żball komuni u ta' konsegwenza f'din l-iskala, peress li jinċentivaw eżattament il-manipulazzjoni li dan is-suġġett jiddeskrivi fuq għexieren ta' timijiet simultanjament. Stabbilixxi aspettattivi ta' kopertura bbażati fuq ir-riskju li jvarjaw skont il-kritiċità tas-servizz, u investi f'infrastruttura tat-testing tal-mutazzjoni għas-sistemi tiegħek bl-ogħla riskju speċifikament.

**Gvern.** Ir-rekwiżiti tal-kopertura xi drabi jidhru fid-dokumentazzjoni tal-akkwist jew tal-konformità bħala proxy goff u faċilment speċifikat għall-assigurazzjoni tal-kwalità. Fejn possibbli, qabbel kwalunkwe persentaġġ ta' kopertura meħtieġ kuntrattwalment ma' rekwiżit ta' effettività bbażat fuq it-testing tal-mutazzjoni jew id-difetti, sabiex l-inċentiv kuntrattwali ma jippremjax bla ma jrid eżattament il-mili ta' testijiet ta' valur baxx li dan is-suġġett iwissi dwaru.

## Eżempji

**Intrapriża.** Il-mexxejja ta' pjattaforma tal-kummerċ elettroniku kienu stabbilixxew rekwiżit ta' kopertura ta' 95% fil-kumpanija kollha għal kodiċi ġdid, infurzat bħala bieb CI iebes. Awditu sentejn aktar tard, imqanqal minn mewġa ta' difetti fil-produzzjoni f'kodiċi suppost ittestjat tajjeb, sab rata ta' qtil tal-mutanti taħt 40% fuq ħafna mill-bażi tal-kodiċi: it-timijiet kienu ilhom jiktbu testijiet li jeżegwixxu mogħdijiet tal-kodiċi mingħajr ma jasserixxu b'mod sinifikanti dwar l-imġiba tagħhom, purament biex jissodisfaw il-bieb taħt pressjoni ta' skadenza. Il-kumpanija ssostitwiet ir-rekwiżit ġenerali tal-kopertura b'politika stratifikata skont ir-riskju: kopertura stretta flimkien ma' testing tal-mutazzjoni obbligatorju 'l fuq minn limitu ta' rata ta' qtil ta' 80% għall-kodiċi tal-pagamenti u l-awtentikazzjoni, u art ta' kopertura ferm aktar ħafifa għal għodda interna ta' riskju baxx, li kemm naqqset l-isforz moħli tat-testjar u tejbet b'mod li jitkejjel ir-rati tad-difetti fil-mogħdijiet ġenwinament kritiċi.

**Gvern.** Is-sistema tal-eliġibbiltà għall-benefiċċji ta' aġenzija tas-saħħa pubblika kienet meħtieġa kuntrattwalment iżżomm 90% ta' kopertura tat-testijiet taħt il-ftehim mal-bejjiegħ tal-iżvilupp tagħha. Reviżjoni wara inċident, wara difett sinifikanti fil-kalkolu tal-eliġibbiltà li kien ġie kkonsenjat minkejja li r-rekwiżit tal-kopertura kien issodisfat, sabet li l-funzjoni speċifika responsabbli kienet kisbet il-kopertura tagħha għal kollox permezz ta' testijiet li sejħu l-funzjoni b'inputs validi iżda qatt ma ttestjaw kundizzjonijiet ta' konfini jew inputs invalidi, preċiżament fejn seħħ id-difett. Il-kuntratt rivedut tal-bejjiegħ tal-aġenzija issa jeħtieġ punteġġ dokumentat ta' testing tal-mutazzjoni flimkien mal-kopertura għal kwalunkwe kodiċi ta' kalkolu tal-eliġibbiltà, billi jagħlaq il-lakuna speċifika li kienet ħalliet ittestjar konformi iżda ineffettiv jissodisfa l-kuntratt.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq it-tqabbil tal-kopertura mat-testing tal-mutazzjoni huwa li taqbad il-lakuna bejn il-kwalità apparenti u attwali tat-test qabel ma tiswa difett fil-produzzjoni. L-eżempju tal-kummerċ elettroniku hawn fuq juri l-mudell b'mod ċar: rekwiżit ta' kopertura waħdu kien ipproduċa sens falz ta' sigurtà li mewġa ta' difetti eventwalment kixfet bi spiża ferm akbar mill-investiment fit-testing tal-mutazzjoni li kien jaqbad il-lakuna aktar kmieni.

L-ispiża totali tas-sjieda tinkludi l-ispiża komputazzjonali tat-testing tal-mutazzjoni, li huwa aktar għali biex jitħaddem minn strumentazzjoni sempliċi tal-kopertura u għalhekk normalment huwa riżervat għal kodiċi ta' mogħdija kritika aktar milli bażi ta' kodiċi sħiħa, flimkien mal-ħin tal-inġinerija biex jiġu interpretati u aġiti r-riżultati. Dik l-ispiża hija ġġustifikata speċifikament għall-kodiċi bl-ogħla riskju, fejn l-ispiża ta' lakuna mhux skoperta fl-effettività tat-test hija l-ogħla.

## Anti-mudelli u nases

- **Tittratta l-persentaġġ tal-kopertura bħala verdett dirett tal-kwalità:** ikejjel l-eżekuzzjoni, mhux il-verifika.
- **Tikteb testijiet primarjament biex tissodisfa bieb tal-kopertura:** tipproduċi eżattament il-mudell ta' manipulazzjoni tal-limitu u ta' valur baxx li s-suġġett 1.2 iwissi kontrih.
- **Tiddiżattiva jew tħassar testijiet li qed ifallu minflok ma tirranġa l-problema sottostanti:** tneħħi protezzjoni reali waqt li bilkemm taffettwa n-numru rrappurtat.
- **Tapplika mira uniformi ta' kopertura irrispettivament mir-riskju tal-kodiċi:** tonfoq sforz fuq kodiċi ta' riskju baxx u tinvesti inqas milli meħtieġ fil-mogħdijiet ġenwinament kritiċi.
- **Lista ta' esklużjonijiet li tikber bil-kwiet maż-żmien:** taħbi lakuni reali fl-ittestjar wara figura ta' kopertura teknikament eżatta iżda qarrieqa.
- **Issegwi saqaf tal-kopertura minflok art tal-kopertura:** toħloq pressjoni kontinwa 'l fuq li tippremja mili ta' testijiet fuq verifika ġenwina.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-kopertura ma titkejjelx, jew titkejjel b'mod inkonsistenti mingħajr art, mira, jew kontroll tal-effettività.
- **Livell 2, Żvilupp (Develop):** Teżisti mira tal-kopertura u tiġi segwita, iżda l-ebda testing tal-mutazzjoni jew prijoritizzazzjoni bbażata fuq ir-riskju ma tinforma kif jiġi allokat l-isforz.
- **Livell 3, Standardizzazzjoni (Standardize):** L-artijiet tal-kopertura jiġu infurzati b'mod konsistenti fis-CI, bi prijoritizzazzjoni bbażata fuq ir-riskju li tidderieġi fejn jikkonċentra l-isforz tal-kopertura.
- **Livell 4, Ġestjoni (Manage):** It-testing tal-mutazzjoni jaħdem fuq kodiċi ta' mogħdija kritika, b'limitu segwit ta' rata ta' qtil li jrid jiġi ssodisfat maġenb il-kopertura, u l-listi ta' esklużjoni jiġu awditjati perjodikament.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tista' tindika tnaqqis speċifiku tad-difetti marbut ma' prijoritizzazzjoni infurmata mit-testing tal-mutazzjoni, u d-data tal-kopertura u l-effettività flimkien jinformaw direttament id-deċiżjonijiet ta' investiment fl-ittestjar.

## Ideat għad-diskussjoni

1. X'inhi r-rata tagħna ta' qtil tal-mutanti fuq l-aktar mogħdija kritika waħdanija tal-kodiċi tagħna, u anke nafuha?
2. Qatt ktibna test ta' valur baxx purament biex nissodisfaw bieb tal-kopertura?
3. L-isforz kurrenti tal-kopertura tagħna huwa kkonċentrat fejn ir-riskju huwa l-ogħla, jew imxerred b'mod uniformi?
4. Liema kodiċi bħalissa huwa eskluż mill-kalkolu tal-kopertura, u dik l-esklużjoni għadha ġġustifikata?
5. Investiment fit-testing tal-mutazzjoni fuq is-sistema tagħna bl-ogħla riskju kien ikun ta' min iħallas l-ispiża komputazzjonali tiegħu?

## Punti ewlenin

- Il-kopertura tat-testijiet tkejjel **l-eżekuzzjoni, mhux il-verifika**; linja koperta ma tgħid xejn dwar jekk ġietx iċċekkjata b'mod sinifikanti.
- Qabbel il-kopertura ma' **testing tal-mutazzjoni** biex tivverifika li t-testijiet fil-fatt jaqbdu difetti reali, mhux biss li jħaddmu l-kodiċi.
- Ikkonċentra l-isforz tat-testjar fuq **mogħdijiet kritiċi u ta' riskju għoli** aktar milli ssegwi kopertura uniformi fuq il-bażi tal-kodiċi kollha.
- Uża l-kopertura bħala **art biex tipproteġi kontra r-reġressjoni**, mhux saqaf li timmassimizza bla waqfien.
- Oqgħod attent għall-mudelli speċifiċi ta' manipulazzjoni tal-kopertura: **testijiet ta' valur baxx, testijiet li jfallu diżattivati, u listi ta' esklużjoni li jikbru bil-kwiet**.

## Referenzi u qari addizzjonali

- *Working Effectively with Legacy Code*, minn Michael Feathers (strateġija ta' kopertura tat-testijiet għal bażijiet ta' kodiċi eżistenti u diffiċli biex jiġu ttestjati).
- Jia, Yue, u Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): stħarriġ komprensiv tat-tekniki tat-testing tal-mutazzjoni u l-effettività tagħhom.
- *xUnit Test Patterns*, minn Gerard Meszaros (mudelli tad-disinn tat-testijiet relevanti għall-kitba ta' testijiet ġenwinament effettivi, mhux biss li jissodisfaw il-kopertura).
- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (ir-relazzjoni bejn il-prattiki tat-testjar u l-prestazzjoni tal-konsenja).
