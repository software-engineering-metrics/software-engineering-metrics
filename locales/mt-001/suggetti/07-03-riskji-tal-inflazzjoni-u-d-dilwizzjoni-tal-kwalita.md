# 7.3 Riskji tal-inflazzjoni tal-metriki u d-dilwizzjoni tal-kwalità

## Ħarsa ġenerali u motivazzjoni

Dan is-suġġett isemmi, direttament u speċifikament, iż-żewġ modi ta' falliment li s-suġġett 7.1 wissa li l-qafas kollu ta' dan il-ktieb irid jipproteġi kontrihom hekk kif l-iżvilupp assistit mill-AI jsir prattika standard: **l-inflazzjoni tal-metriki**, numri li jitilgħu mingħajr valur reali korrispondenti, u **d-dilwizzjoni tal-kwalità**, erożjoni gradwali fil-kwalità tal-kodiċi li taqbeż il-kapaċità kurrenti tal-industrija li tinduna biha permezz tal-prattiki eżistenti tar-reviżjoni u l-ittestjar. Dawn mhumiex kategoriji ġodda ta' riskju li dan il-ktieb għadu ma semmiex, l-inflazzjoni tal-metriki hija l-liġi ta' Goodhart tas-suġġett 1.2 u l-manipulazzjoni ta' sostituzzjoni tas-suġġett 1.2 applikati fuq skala, u d-dilwizzjoni tal-kwalità hija l-lakuna bejn il-kopertura u l-effettività tas-suġġett 4.2 u t-tħassib dwar id-difetti li jaħarbu tas-suġġett 5.1, it-tnejn intensifikati. Dak li hu ġdid huwa l-veloċità u l-iskala li bihom l-AI ġenerattiva tista' tipproduċi ż-żewġ modi ta' falliment fl-istess ħin, aktar malajr milli l-garanziji eżistenti tal-biċċa l-kbira tal-organizzazzjonijiet ġew iddisinjati biex jaqbdu.

Il-mekkaniżmu speċifiku li dan is-suġġett huwa kkonċernat bih huwa sottili: il-kodiċi ġġenerat mill-AI ta' spiss ħafna jidher korrett. Isegwi idjomi familjari, juża ismijiet plawsibbli tal-varjabbli, u jgħaddi qari superfiċjali b'mod ferm aktar affidabbli milli tipikament jagħmel kodiċi ġenwinament traskurat miktub mill-bnedmin, preċiżament għax kien imħarreġ fuq corpus vast ta' kodiċi li kien jidher korrett. Dan jagħmel id-difetti ġġenerati mill-AI aktar diffiċli biex reviewer bniedem jaqbadhom permezz tat-tip ta' reviżjoni ta' tqabbil tal-mudelli, "dan jidher tajjeb," li taqbad ħafna bugs introdotti mill-bnedmin, għax il-verżjoni ġġenerata mill-AI hija speċifikament ottimizzata, f'sens statistiku, biex tidher tajba kemm jekk fil-fatt hija kif ukoll jekk le.

Għal timijiet kbar, ir-riskji ta' dan is-suġġett jiżdiedu mal-iskala b'mod li għandu jikkonċerna lill-organizzazzjonijiet tal-intrapriża u tal-gvern speċifikament: l-inflazzjoni tal-metriki fuq għexieren ta' timijiet fl-istess ħin tista' tipproduċi sinjal falz fl-organizzazzjoni kollha ta' produttività mtejba li jieħu ħin u analiżi sinifikanti biex jinħall, eżattament kif wera l-eżempju tat-teknoloġija finanzjarja tas-suġġett 7.1. Id-dilwizzjoni tal-kwalità li taqbeż il-kapaċità ta' detezzjoni hija saħansitra aktar serja f'kuntesti regolati, kritiċi għas-sigurtà, jew ta' fiduċja pubblika, fejn l-ispiża ta' difett mhux skopert li jilħaq il-produzzjoni jġorr konsegwenzi ferm lil hinn mit-tħassib immedjat tal-inġinerija.

## Prinċipji ewlenin

- **L-inflazzjoni tal-metriki u d-dilwizzjoni tal-kwalità huma verżjonijiet intensifikati ta' riskji li dan il-ktieb diġà semma**, mhux kategoriji kompletament ġodda; il-garanziji eżistenti għadhom japplikaw, iżda jeħtieġ jaħdmu aktar.
- **Il-kwalità "tidher korretta" tal-kodiċi ġġenerat mill-AI tagħmilha speċifikament aktar diffiċli għar-reviżjoni tal-bnedmin bbażata fuq tqabbil tal-mudelli biex taqbad difetti sottili.** Dan huwa riskju distint minn żball ordinarju tal-bniedem.
- **Il-veloċità ta' din il-bidla tista' taqbeż il-kapaċità ta' organizzazzjoni li tadatta l-garanziji tagħha**, li toħloq tieqa ġenwina u limitata fiż-żmien ta' espożizzjoni.
- **Il-metriki eżistenti tal-kwalità (Parti 4) jibqgħu siewja iżda jistgħu jeħtieġu kalibrazzjoni mill-ġdid**, mhux sostituzzjoni, fid-dawl ta' dan il-profil ta' riskju ġdid.
- **Il-kapaċità ta' detezzjoni nnifisha teħtieġ investiment deliberat**, peress li l-prattiki tar-reviżjoni u l-ittestjar li dan il-ktieb ikopri ġew iddisinjati qabel ma dan ir-riskju speċifiku jeżisti fuq din l-iskala.

## Rakkomandazzjonijiet

### Ikkalibra mill-ġdid il-limiti tar-rata tal-falliment tal-bidliet u tad-difetti li jaħarbu għax-xogħol b'ħafna AI

Fejn tim jew qasam tal-kodiċi adotta l-għajnuna tal-AI bil-qawwa, applika t-traċċar ippeżat skont is-severità tas-suġġett 2.10 u tas-suġġett 5.1 b'sensittività mtejba, mill-inqas sakemm l-organizzazzjoni tiegħek tkun bniet biżżejjed evidenza (suġġett 7.2) biex tkun taf jekk ir-relazzjoni storika bejn dawn il-metriki u r-riskju ġenwin għadhiex tgħodd mingħajr bidla għax-xogħol assistit mill-AI speċifikament. Ittratta din il-kalibrazzjoni mill-ġdid bħala qagħda temporanja ta' ġbir ta' evidenza, mhux suppożizzjoni permanenti u mhux eżaminata f'xi direzzjoni.

### Investi speċifikament f'kapaċità ta' detezzjoni li tirreżisti l-problema ta' "jidher korrett"

Ir-reviżjoni tradizzjonali tal-kodiċi, li tiddependi ħafna fuq ir-rikonoxximent tal-mudelli tar-reviewer għal dak li jidher tajjeb, hija speċifikament imdgħajfa kontra kodiċi ġġenerat mill-AI li jidher plawsibbli iżda huwa mhux korrett b'mod sottili. Investi korrispondentement aktar f'metodi ta' detezzjoni li ma jiddependux fuq tqabbil viżwali tal-mudelli: [mutation testing](https://en.wikipedia.org/wiki/Mutation_testing) (suġġett 4.2), li jittestja l-imġiba attwali aktar milli d-dehra, u l-ittestjar ibbażat fuq proprjetajiet jew fuq invarjanti, li jivverifika l-korrettezza loġika aktar milli l-plawsibbiltà tal-wiċċ, it-tnejn isiru b'mod sproporzjonat aktar siewja speċifikament minħabba din il-bidla.

### Oqgħod attent għall-inflazzjoni tal-metriki fuq il-pipeline kollu tal-konsenja, mhux biss fil-punt tal-ġenerazzjoni tal-kodiċi

L-inflazzjoni tal-metriki mill-iżvilupp assistit mill-AI mhix limitata għall-istadju tal-kodifikazzjoni; tista' tinfirex tul il-katina sħiħa tal-cycle time (suġġett 2.6): volum akbar ta' pull requests iġġenerati mill-AI jista' jonfoħ il-metriki tal-throughput tal-pull requests (suġġett 2.9) anke waqt li s-sinjal utli li dik il-metrika ġiet oriġinarjament iddisinjata biex taqbad, it-throughput ġenwin tat-tim, jibqa' ċatt jew saħansitra jonqos ladarba l-piż tar-reviżjoni u l-ispiża tal-korrezzjoni jiġu kkontabilizzati kif suppost. Awditja s-sett sħiħ tal-metriki tiegħek għal dan il-mudell ta' tifrix, mhux biss il-metriki l-aktar ovvji u diretti qrib l-AI.

### Ibni pjan espliċitu u limitat fiż-żmien ta' kalibrazzjoni mill-ġdid aktar milli qagħda permanenti ta' suspett

L-iskrutinju mtejjeb li dan is-suġġett jirrakkomanda huwa xieraq matul perjodu attiv ta' adozzjoni u inċertezza, iżda m'għandux isir taxxa permanenti u mhux eżaminata fuq ix-xogħol assistit mill-AI b'mod indefinit. Hekk kif l-organizzazzjoni tiegħek tibni evidenza reali permezz tad-dixxiplina tal-kejl tas-suġġett 7.2, irrevedi l-limiti u l-garanziji abbażi ta' dak li dik l-evidenza fil-fatt turi, billi ssikka aktar fejn ir-riskju jiġi kkonfermat, u tirrilassa fejn le, aktar milli jew tinjora r-riskju għal kollox jew tittratta kull biċċa kodiċi assistita mill-AI b'suspett permanenti u mhux differenzjat irrispettivament mill-evidenza li takkumula.

### Ikkomunika dan ir-riskju b'mod trasparenti aktar milli tittrattah bħala raġuni biex tirreżisti l-adozzjoni tal-AI

Ifforma l-gwida ta' dan is-suġġett bħala ġestjoni tar-riskju għal kapaċità ġdida ġenwinament siewja, mhux bħala argument kontra l-iżvilupp assistit mill-AI b'mod ġenerali. Organizzazzjoni li tikkomunika dawn ir-riskji speċifiċi u msemmija b'mod ċar u tibni garanziji proporzjonati kontrihom, eżattament kif dan il-ktieb jirrakkomanda għal kull metrika u teknika oħra li jkopri, tadotta l-għajnuna tal-AI b'mod aktar sigur u aktar sostenibbli minn waħda li jew tinjora r-riskju jew tittrattah bħala raġuni għal reżistenza wiesgħa għal sett ta' għodda ġenwinament utli.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| L-ebda kalibrazzjoni mill-ġdid, tittratta x-xogħol assistit mill-AI bl-istess mod bħall-kodiċi miktub mill-bnedmin | Sempliċi, l-ebda bidla fil-proċess | Titlef profil speċifiku ta' riskju elevat issuġġerit mill-evidenza |
| Skrutinju wiesa', permanenti, u mtejjeb tal-kodiċi kollu assistit mill-AI | Timmassimizza t-tnaqqis tar-riskju fit-terminu qasir | Taxxa mhux sostenibbli fuq kapaċità ġenwinament siewja; tinjora l-evidenza li takkumula |
| Kalibrazzjoni mill-ġdid limitata fiż-żmien u mmexxija mill-evidenza | Tibbilanċja l-ġestjoni tar-riskju ma' adozzjoni sostenibbli | Teħtieġ dixxiplina kontinwa ta' kejl (suġġett 7.2) biex tkun taf meta tirrilassa l-iskrutinju |
| Investiment f'metodi ta' detezzjoni li jirreżistu d-difetti li "jidhru korretti" | Jindirizza r-riskju ġdid speċifiku direttament u b'mod dejjiemi | Jeħtieġ investiment bil-quddiem f'infrastruttura ta' mutation u property-based testing |

It-tensjoni ċentrali hija **kawtela kontra l-veloċità tal-adozzjoni**. Kawtela eċċessiva u permanenti taħli ħafna mill-valur ġenwin tal-iżvilupp assistit mill-AI; kawtela insuffiċjenti tirriskja l-inflazzjoni tal-metriki u d-dilwizzjoni tal-kwalità li dan is-suġġett isemmi, potenzjalment fuq skala sinifikanti qabel id-detezzjoni. Solvi t-tensjoni permezz tal-approċċ limitat fiż-żmien u mmexxi mill-evidenza li dan is-suġġett jirrakkomanda: skrutinju mtejjeb issa, ikkalibrat 'l isfel jew 'il fuq hekk kif takkumula evidenza reali mid-dixxiplina tal-kejl tas-suġġett 7.2, aktar milli jew politika permanenti u wiesgħa jew suppożizzjoni mhux eżaminata li xejn ma nbidel.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Ikkalibrajna mill-ġdid il-limiti tagħna tar-rata tal-falliment tal-bidliet jew tad-difetti li jaħarbu għal xogħol b'ħafna AI, jew qed napplikaw il-limiti tal-era qabel l-AI mingħajr bidla?** Jekk mingħajr bidla, iddiskuti jekk dan jirriflettix deċiżjoni deliberata u bbażata fuq l-evidenza jew sempliċement assenza ta' attenzjoni għall-mistoqsija.

2. **Għandna metodi ta' detezzjoni, bħal mutation testing, li ma jiddependux fuq it-tqabbil viżwali tal-mudelli tar-reviewer, jew il-proċess tagħna tar-reviżjoni jiddependi għal kollox fuq għajnejn umani li jevalwaw jekk il-kodiċi "jidhirx tajjeb"?** Din hija l-vulnerabbiltà speċifika li dan is-suġġett jidentifika; evalwa onestament il-kapaċità kurrenti tiegħek ta' detezzjoni kontriha.

3. **L-inflazzjoni tal-metriki nfirxet lil hinn mill-istadju tal-kodifikazzjoni għall-metriki tagħna tal-pull requests jew tad-deployment, u bħalissa kien jirnexxilna ninnutawha li kieku seħħet?** Għaddi mill-katina sħiħa tal-cycle time tiegħek billi tfittex dan il-mudell ta' tifrix, mhux biss il-punt tal-oriġini l-aktar ovvju.

4. **L-iskrutinju mtejjeb kurrenti tagħna tal-kodiċi assistit mill-AI, jekk hemm xi wieħed, huwa bbażat fuq evidenza akkumulata, jew huwa default mhux eżaminat u indefinit li qatt ma ġie kkunsidrat mill-ġdid?** Iddiskuti liema evidenza jkollha bżonn takkumula qabel ma tikkunsidra li tirrilassa jew issikka aktar il-garanziji kurrenti.

5. **Kif nikkomunikaw ir-riskji ta' dan is-suġġett internament: bħala raġuni għal kawtela u garanziji proporzjonati, jew bħala argument impliċitu kontra l-adozzjoni tal-AI b'mod ġenerali?** Kun onest dwar kif din il-konversazzjoni fil-fatt qed tasal mat-tim tiegħek, peress li messaġġ milqugħ bħala reżistenza wiesgħa rarament jipproduċi r-rispons proporzjonat u bbażat fuq l-evidenza li dan is-suġġett jirrakkomanda.

6. **Kif kienet tidher li l-organizzazzjoni tagħna tiskopri, biss wara skala sinifikanti, li kemm l-inflazzjoni tal-metriki kif ukoll id-dilwizzjoni tal-kwalità kienu qed jiġru fl-istess ħin u mingħajr ma ġew skoperti?** Dan ix-xenarju konkret u xi ftit skomdu jixraq li jissemma b'mod espliċitu bħala l-falliment speċifiku li l-garanziji ta' dan is-suġġett huma mibnija biex jipprevjenu.

## Perspettiva skont is-settur

**Startup.** L-adozzjoni mgħaġġla b'kapaċità limitata ta' reviżjoni tagħmel ir-riskji ta' dan is-suġġett partikolarment akuti għal tim żgħir; il-problema ta' detezzjoni ta' "jidher korrett" hija aktar diffiċli biex tinqabad b'inqas reviewers u inqas speċjalizzati. Investi kmieni mill-inqas f'mutation testing ħafif fuq il-mogħdijiet tal-kodiċi l-aktar kritiċi tiegħek, anke jekk kopertura komprensiva għadha mhix fattibbli.

**Negozju żgħir.** Proċessi formali ta' kalibrazzjoni mill-ġdid x'aktarx mhumiex meħtieġa f'din l-iskala, iżda għarfien sempliċi u espliċitu li l-kodiċi ġġenerat mill-AI jixraqlu qari xi ftit aktar xettiku mis-soltu, speċifikament għax għandu t-tendenza li jidher korrett b'aktar fiduċja milli fil-fatt jista' jkun, ma jiswa xejn u jindirizza direttament it-tħassib ewlieni ta' dan is-suġġett.

**Intrapriża.** L-inflazzjoni tal-metriki u d-dilwizzjoni tal-kwalità t-tnejn jiżdiedu b'mod sinifikanti fuq skala, peress li sinjal falz jew problema tal-kwalità mhux skoperta fuq għexieren ta' timijiet fl-istess ħin hija ferm aktar konsegwenzjali u ferm aktar diffiċli biex tinħall mill-istess kwistjoni fuq tim wieħed. Investi deliberatament f'aġġornamenti tal-kapaċità ta' detezzjoni fl-organizzazzjoni kollha (infrastruttura ta' mutation testing, adozzjoni ta' property-based testing) u fid-dixxiplina ta' kalibrazzjoni mill-ġdid limitata fiż-żmien li dan is-suġġett jirrakkomanda, segwita b'mod ċentrali.

**Gvern.** Il-konsegwenzi ta' dilwizzjoni tal-kwalità mhux skoperta huma partikolarment serji f'kuntesti regolati, kritiċi għas-sigurtà, jew ta' fiduċja pubblika komuni fis-sistemi tal-gvern. Applika skrutinju mtejjeb u mmexxi mill-evidenza speċifikament għal bidliet assistiti mill-AI f'mogħdijiet tal-kodiċi b'konsegwenzi kbar (il-loġika tal-ippeżar tal-espożizzjoni u l-isfruttabbiltà tas-suġġett 6.4 tapplika bl-istess mod hawn), u kun lest li turi, lil awditur jew korp ta' sorveljanza, eżattament liema kapaċità ta' detezzjoni teżisti kontra dan ir-riskju speċifiku.

## Eżempji

**Intrapriża.** It-tim tal-inġinerija tal-ipproċessar tal-pretensjonijiet ta' kumpanija tal-assigurazzjoni adotta l-għajnuna tal-kodifikazzjoni bl-AI b'mod wiesa' u, sitt xhur aktar tard, innota żieda gradwali iżda li tista' titkejjel fid-difetti li jaħarbu speċifikament f'loġika kondizzjonali kumplessa, it-tip ta' kodiċi fejn trattament ħażin b'mod sottili tal-każijiet tat-tarf huwa kemm l-aktar faċli għall-għodda tal-AI biex jiġġeneraw b'mod plawsibbli kif ukoll l-aktar diffiċli għal reviewer biex jaqbdu b'ispezzjoni biss. Investigazzjoni kkonfermat il-mudell ta' "jidher korrett" li dan is-suġġett jiddeskrivi: il-kodiċi difettuż kien b'mod konsistenti uża mudelli idjomatiċi u li jidhru familjari li għaddew mir-reviżjoni mingħajr ma qanqlu t-tip ta' skrutinju li biċċa kodiċi ovvjament mhux tas-soltu jew skomda miktuba mill-bnedmin setgħet tirċievi. Ir-rispons tat-tim immira l-mutation testing speċifikament lejn loġika kondizzjonali kumplessa fil-kumpanija kollha, metodu ta' detezzjoni li jirreżisti l-problema tal-plawsibbiltà tal-wiċċ, u kejjel tnaqqis sinifikanti f'din il-kategorija speċifika ta' difetti fi żmien żewġ kwarti.

**Gvern.** Awtorità tat-taxxa li kienet qed tippilota żvilupp assistit mill-AI għal subsett tax-xogħol ta' manutenzjoni tal-magna tal-kalkolu tagħha bniet fiha d-dixxiplina ta' kalibrazzjoni mill-ġdid limitata fiż-żmien li dan is-suġġett jirrakkomanda mill-bidu, billi stabbilixxiet perjodu espliċitu ta' sitt xhur ta' ġbir ta' evidenza b'rekwiżiti mtejba ta' reviżjoni għal bidliet assistiti mill-AI fil-loġika tal-kalkolu speċifikament. L-evidenza miġbura ma wriet l-ebda differenza statistikament sinifikanti fir-rata tad-difetti għal bidliet dojoq u definiti tajjeb, iżda kkonfermat riskju elevat għal bidliet assistiti mill-AI aktar wiesgħa u arkitettonikament sinifikanti. Il-politika li rriżultat tal-aġenzija rrilassat l-iskrutinju mtejjeb għall-kategorija tal-bidliet dojoq waqt li żammet u saħansitra saħħitu għal bidliet arkitettonikament sinifikanti, eżitu proporzjonat u bbażat fuq l-evidenza li la l-estrem ta' "l-ebda kalibrazzjoni mill-ġdid" u lanqas dak ta' "skrutinju wiesa' permanenti" ma kienu jipproduċu.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-protezzjoni deliberata kontra l-inflazzjoni tal-metriki u d-dilwizzjoni tal-kwalità huwa li tevita eżattament ix-xenarju li l-eżempju tal-kumpanija tal-assigurazzjoni hawn fuq juri: problema tal-kwalità mhux skoperta u li tiżdied gradwalment li tiswa ferm aktar biex tiġi skoperta u rimedjata wara l-fatt milli l-investiment fid-detezzjoni, infrastruttura ta' mutation testing immirata speċifikament lejn il-kodiċi tal-ogħla riskju, kien jiswa b'mod proattiv.

L-ispiża totali tas-sjieda tinkludi l-investiment fil-kapaċità ta' detezzjoni li dan is-suġġett jirrakkomanda u d-dixxiplina kontinwa ta' kalibrazzjoni mill-ġdid ibbażata fuq l-evidenza aktar milli xi estrem, suspett permanenti jew nuqqas permanenti ta' attenzjoni. Dik l-ispiża hija modesta u limitata fiż-żmien relattivament għar-riskju li problema sinifikanti tal-kwalità fuq skala tibqa' mhux skoperta speċifikament għax kienet maħduma, min-natura ta' kif dawn l-għodda jiġġeneraw kodiċi, biex tidher korretta għall-proċessi tar-reviżjoni li organizzazzjoni diġà kellha fis-seħħ.

## Anti-mudelli u nases

- **Tapplika limiti u metodi ta' detezzjoni tal-era qabel l-AI mingħajr bidla:** titlef profil speċifiku ta' riskju elevat issuġġerit mill-evidenza.
- **Tiddependi għal kollox fuq reviżjoni tal-bnedmin ta' tqabbil tal-mudelli għall-kodiċi ġġenerat mill-AI:** speċifikament vulnerabbli għall-problema ta' "jidher korrett" li dan is-suġġett jidentifika.
- **Titlef it-tifrix tal-inflazzjoni tal-metriki lil hinn mill-punt tal-ġenerazzjoni tal-kodiċi:** sinjal falz jista' jinfirex tul il-pipeline kollu tal-konsenja mingħajr ma jiġi skopert.
- **Skrutinju wiesa' permanenti u mhux eżaminat bl-ebda kalibrazzjoni mill-ġdid ibbażata fuq l-evidenza:** taħli ħafna mill-valur ġenwin tal-iżvilupp assistit mill-AI b'mod mhux sostenibbli.
- **Tikkomunika r-riskji ta' dan is-suġġett bħala reżistenza wiesgħa għall-adozzjoni tal-AI aktar milli ġestjoni proporzjonata tar-riskju:** tgħaffeġ kemm is-sigurtà kif ukoll l-adozzjoni.
- **L-ebda investiment fil-kapaċità ta' detezzjoni mmirat speċifikament lejn dan il-profil ta' riskju ġdid:** tħalli l-organizzazzjoni tiddependi fuq metodi ta' reviżjoni li dan is-suġġett wera li huma speċifikament imdgħajfa kontrih.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** L-ebda għarfien tar-riskju ta' inflazzjoni tal-metriki jew dilwizzjoni tal-kwalità speċifiku għall-iżvilupp assistit mill-AI; il-garanziji u l-metodi ta' detezzjoni eżistenti jiġu applikati mingħajr bidla.
- **Livell 2, Żvilupp (Develop):** Jeżisti xi għarfien, iżda l-kalibrazzjoni mill-ġdid hija ad hoc u ma sarx investiment fil-kapaċità ta' detezzjoni speċifiku għal dan ir-riskju.
- **Livell 3, Standardizzazzjoni (Standardize):** Limiti kkalibrati mill-ġdid u metodi ta' detezzjoni li jirreżistu l-problema ta' "jidher korrett" (mutation u property-based testing) jiġu applikati b'mod konsistenti għax-xogħol assistit mill-AI.
- **Livell 4, Ġestjoni (Manage):** Dixxiplina ta' kalibrazzjoni mill-ġdid limitata fiż-żmien u mmexxija mill-evidenza taġġusta b'mod attiv l-iskrutinju abbażi ta' data akkumulata, u t-tifrix tal-inflazzjoni tal-metriki jiġi mmonitorjat b'mod attiv fuq il-pipeline sħiħ.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni għandha qagħda matura, proporzjonata, u li tevolvi b'mod kontinwu ta' ġestjoni tar-riskju lejn l-iżvilupp assistit mill-AI, ikkomunikata b'mod trasparenti, li la taħli l-valur tiegħu b'kawtela eċċessiva u lanqas tesponi l-organizzazzjoni għal dilwizzjoni tal-kwalità mhux skoperta.

## Ideat għad-diskussjoni

1. Rajna xi evidenza bikrija tal-mudell ta' difetti li "jidhru korretti" fil-kodiċi tagħna stess assistit mill-AI?
2. Liema metodu ta' detezzjoni kien jindirizza l-aktar direttament ir-riskju speċifiku ta' dan is-suġġett għalina?
3. L-inflazzjoni tal-metriki mill-għajnuna tal-AI nfirxet għal xi waħda mill-metriki tagħna downstream tal-pipeline?
4. L-iskrutinju kurrenti tagħna tal-kodiċi assistit mill-AI huwa bbażat fuq l-evidenza jew huwa default mhux eżaminat?
5. Kif fil-fatt qed tiġi milqugħa l-gwida ta' dan is-suġġett mit-tim tagħna: bħala ġestjoni tar-riskju jew bħala reżistenza għall-adozzjoni tal-AI?

## Punti ewlenin

- L-inflazzjoni tal-metriki u d-dilwizzjoni tal-kwalità huma **verżjonijiet intensifikati ta' riskji li dan il-ktieb diġà jsemmi**, li jeħtieġu li l-garanziji eżistenti jaħdmu aktar, mhux oqfsa kompletament ġodda.
- It-tendenza tal-kodiċi ġġenerat mill-AI li **"jidher korrett"** speċifikament iddgħajjef ir-reviżjoni tradizzjonali tal-kodiċi mill-bnedmin bbażata fuq tqabbil tal-mudelli.
- Investi f'**metodi ta' detezzjoni li jirreżistu l-plawsibbiltà tal-wiċċ**, partikolarment mutation u property-based testing.
- Applika qagħda ta' **kalibrazzjoni mill-ġdid limitata fiż-żmien u mmexxija mill-evidenza**, mhux suspett wiesa' permanenti jew fiduċja permanenti u mhux eżaminata.
- **Ikkomunika dan ir-riskju bħala ġestjoni proporzjonata tar-riskju**, mhux bħala argument kontra l-adozzjoni tal-AI, biex tappoġġja kemm is-sigurtà kif ukoll l-użu sostenibbli.

## Referenzi u qari addizzjonali

- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (id-dixxiplina tat-tqabbil tal-veloċità u l-istabbiltà li dan is-suġġett japplika għal kategorija ġdida ta' riskju).
- Jia, Yue, u Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): il-metodu ta' detezzjoni li dan is-suġġett jargumenta li jsir b'mod sproporzjonat siewi.
- Ir-riċerka ta' GitHub dwar il-programmazzjoni bil-par bl-AI u l-produttività tal-iżviluppatur (data tal-industrija dwar ir-riżultati u r-riskju tal-iżvilupp assistit mill-AI).
- *The Tyranny of Metrics*, minn Jerry Z. Muller (il-fissazzjoni fuq il-metriki u r-riskju tal-manipulazzjoni, direttament relevanti għat-tħassib tal-inflazzjoni tal-metriki li dan is-suġġett isemmi).
