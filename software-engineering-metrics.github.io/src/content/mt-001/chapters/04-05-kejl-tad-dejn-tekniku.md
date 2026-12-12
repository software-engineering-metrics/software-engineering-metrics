# 4.5 Kejl tad-dejn tekniku

## Ħarsa ġenerali u motivazzjoni

**[Dejn tekniku (technical debt)](https://en.wikipedia.org/wiki/Technical_debt)**, metafora maħluqa minn Ward Cunningham, tiddeskrivi l-ispiża akkumulata ta' shortcuts tal-passat, deċiżjonijiet konvenjenti li kkonsenjaw xi ħaġa aktar kmieni iżda ħallew il-bażi tal-kodiċi aktar diffiċli biex tinbidel wara, bl-istess mod li d-dejn finanzjarju jħallik tonfoq issa bi spiża ta' imgħax aktar tard. Kull bażi ta' kodiċi ġġorr xi dejn tekniku, u dak mhux awtomatikament falliment; il-valur reali tal-metafora huwa li tifforma d-dejn bħala kompromess li jista' jiġi mmaniġġjat aktar milli jew sigriet tal-mistħija jew piż inevitabbli u permanenti. Dan is-suġġett huwa dwar li tagħmel dak il-kompromess viżibbli u mmaniġġjabbli permezz tal-kejl, aktar milli tħallih bħala tħassib vag u perpetwament deprijoritizzat li kull inġinier iħoss iżda ħadd ma jista' jaġixxi fuqu bl-evidenza.

Is-suġġetti qabel dan, il-kumplessità (4.1), il-kopertura (4.2), il-churn u l-hotspots (4.3), u l-analiżi statika (4.4), kull wieħed iġib fil-wiċċ wiċċ wieħed tad-dejn tekniku. Ix-xogħol ta' dan is-suġġett huwa s-sinteżi: li jibdel dawk is-sinjali separati, flimkien ma' elementi li qatt ma jidhru f'xi skan awtomatizzat (shortcut arkitettoniku mhux dokumentat, migrazzjoni differita deliberatament), f'backlog wieħed, pprijoritizzat, u viżibbli li jikkompeti b'mod ġust għall-investiment kontra x-xogħol tal-features, aktar milli jitlef dik il-kompetizzjoni b'default sempliċement għax ma għandu l-ebda metrika marbuta miegħu u l-ebda avukat fil-laqgħat tal-ippjanar.

Għal timijiet kbar, id-dejn tekniku mhux immaniġġjat jiżdied b'mod li ġenwinament huwa perikoluż u faċli biex jiġi sottovalutat: kull shortcut ġdid jagħmel il-bidla li jmiss ftit aktar diffiċli, li toħloq pressjoni għal aktar shortcuts, li tkompli tiżdied. L-organizzazzjonijiet tal-intrapriża u tal-gvern li jżommu sistemi fuq ħafna snin huma speċjalment esposti għal dan l-effett kumulattiv, u r-rakkomandazzjoni ċentrali ta' dan is-suġġett, backlog tad-dejn viżibbli, ikkwantifikat, u pprijoritizzat, hija l-mekkaniżmu li jħalli organizzazzjoni fil-fatt timmaniġġja l-kompromess deliberatament aktar milli tiżżerżaq fi kriżi.

## Prinċipji ewlenin

- **Id-dejn tekniku huwa metafora deliberata għal kompromess li jista' jiġi mmaniġġjat, mhux sigriet tal-mistħija.** Xi dejn, meħud konxjament, huwa deċiżjoni raġonevoli tan-negozju.
- **Id-dejn mhux imkejjel jitlef il-kompetizzjoni ta' prijoritizzazzjoni kontra x-xogħol tal-features b'default,** mhux għax jimporta inqas, iżda għax ma għandu l-ebda avukat viżibbli.
- **Ikkwantifika d-dejn f'termini li d-deċiżuri jistgħu jiżnu: l-ispiża biex tirranġah kontra l-ispiża li ġġorru.** Pretensjoni vaga "il-kodiċi huwa mħawwad" rarament tikkompeti tajjeb kontra talba konkreta ta' feature.
- **Id-dejn jiżdied.** Kull shortcut ġdid jagħmel il-bidliet futuri marġinalment aktar diffiċli, u dak l-effett jaċċellera jekk jitħalla mhux immaniġġjat.
- **Mhux id-dejn kollu għandu jitħallas.** Xi wħud jixirqilhom li jinġarru b'mod indefinit jekk l-ispiża li tirranġahom taqbeż l-ispiża li tgħix magħhom.

## Rakkomandazzjonijiet

### Ibni backlog viżibbli u wieħed tad-dejn tekniku

Ikkonsolida s-sinjali mis-suġġetti preċedenti ta' din il-parti, il-valuri estremi tal-kumplessità, l-oqsma b'rata baxxa ta' qtil tal-mutanti, il-hotspots, is-sejbiet mhux solvuti tal-analiżi statika, flimkien ma' elementi ta' dejn li biss bniedem jista' jidentifika (shortcut arkitettoniku, aġġornament differit ta' dipendenza, workaround mhux dokumentat), f'backlog viżibbli wieħed, segwit bl-istess rigoru u viżibbiltà bħall-backlog tal-features tiegħek. Dejn li jgħix biss fil-memorja ta' inġiniera individwali jew f'kummenti mxerrdin tal-kodiċi effettivament ma jeżistix għall-finijiet ta' prijoritizzazzjoni.

### Ikkwantifika l-ispiża ta' kull element ta' dejn u l-ispiża ta' ġarr tiegħu

Għal kull element, stma żewġ figuri: l-ispiża biex tirranġah (ħin tal-inġinerija, riskju tat-tiswija nnifisha) u l-ispiża li ġġorru mhux irranġat (kemm aktar bil-mod jimxi x-xogħol relatat, kemm riskju addizzjonali ta' difetti jġorr, kemm jimblokka xogħol ieħor). Dan it-tfassil, misluf direttament mil-loġika stess tal-metafora tad-dejn finanzjarju, jagħti lid-deċiżuri bażi reali għat-tqabbil mal-ispiża u l-valur mistenni tax-xogħol tal-features, aktar milli lment astratt u mhux ikkwantifikat.

### Ipprijoritizza bl-użu tal-impatt, mhux l-età jew l-akbar avukat

Ikklassifika l-elementi ta' dejn skont il-kombinazzjoni tal-ispiża ta' ġarr u kemm ta' spiss jintmess il-kodiċi affettwat (id-data tal-churn tas-suġġett 4.3 hija utli direttament hawn): element f'rokna rarament modifikata tal-bażi tal-kodiċi, għalkemm mhux pjaċevoli, jimporta ferm inqas minn wieħed li jinsab direttament fil-mogħdija tal-iżvilupp tiegħek l-aktar attiv. Irreżisti li tipprijoritizza skont liema element ilu l-aktar fil-backlog jew liema inġinier jappoġġjah l-aktar b'mod persistenti, l-ebda wieħed minnhom ma jikkorrela b'mod affidabbli mal-impatt attwali tan-negozju.

### Alloka kapaċità ddedikata u protetta għar-rimedju tad-dejn

Backlog tad-dejn li jrid jikkompeti element b'element kontra kull talba ta' feature li tasal f'kull ċiklu ta' ppjanar għandu t-tendenza li jitlef b'mod konsistenti, għax ix-xogħol tal-features normalment għandu champion tan-negozju aktar ċar u aktar immedjat. Alloka persentaġġ protett ta' kapaċità tal-inġinerija, mudell komuni huwa x'imkien bejn 10% u 20%, speċifikament għar-rimedju tad-dejn, deċiż bil-quddiem aktar milli nnegozjat mill-ġdid kull sprint, sabiex il-ħlas tad-dejn iseħħ b'mod normali aktar milli biss wara kriżi.

### Aċċetta xi dejn bħala permanenti, u għidu b'mod espliċitu

Mhux kull element jappartjeni fi pjan attiv ta' rimedju. Fejn l-ispiża biex tirranġa ġenwinament taqbeż l-ispiża li ġġorr element b'mod indefinit, speċjalment għal kodiċi f'sistema stabbli, rarament mimsusa, u li dalwaqt tiġi rtirata, iddokumenta dik id-deċiżjoni b'mod espliċitu u ċċaqlaq l-element għal kategorija deliberatament deprijoritizzata aktar milli tħallih joqgħod b'mod indefinit fuq backlog attiv fejn il-preżenza kontinwa tiegħu bil-kwiet timplika xogħol li qatt mhux se jsir fil-fatt.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| L-ebda traċċar formali tad-dejn | L-ebda spiża | Id-dejn jitlef il-kompetizzjoni ta' prijoritizzazzjoni b'default; jiżdied b'mod inviżibbli |
| Għarfien informali u ad hoc tad-dejn | Spiża baxxa, xi viżibbiltà | Inkonsistenti; jiddependi mill-memorja u l-appoġġ individwali |
| Backlog formali u kkwantifikat tad-dejn | Jikkompeti b'mod ġust għall-investiment; jippermetti kompromessi infurmati | Jeħtieġ manutenzjoni kontinwa u dixxiplina ta' kwantifikazzjoni |
| Kapaċità protetta u ddedikata ta' rimedju | Tiżgura li l-ħlas iseħħ b'mod konsistenti, mhux biss b'reazzjoni | Tnaqqas il-kapaċità disponibbli għax-xogħol tal-features fit-terminu qasir |

It-tensjoni ċentrali hija **pressjoni immedjata ta' konsenja kontra manutenzjoni fit-tul**. Ix-xogħol tal-features kważi dejjem għandu champion tan-negozju aktar ċar u aktar immedjat mir-rimedju tad-dejn, li joħloq pressjoni strutturali biex id-dejn jitlef kull deċiżjoni individwali ta' prijoritizzazzjoni anke meta l-ispiża kumulattiva tiegħu hija għolja. Solvi t-tensjoni billi tneħħi r-rimedju tad-dejn mill-kompetizzjoni element b'element għal kollox permezz ta' kapaċità protetta u allokata minn qabel, sabiex il-kompromess jiġi deċiż deliberatament u bil-quddiem aktar milli jerġa' jiġi diskuss, u normalment mitluf, f'kull ċiklu wieħed ta' ppjanar.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Għandna backlog wieħed u viżibbli tad-dejn tekniku, jew l-għarfien tad-dejn jgħix l-aktar fl-irjus ta' inġiniera individwali?** Jekk it-tweġiba onesta hija t-tieni, dik hija l-akbar lakuna waħda li dan is-suġġett jirrakkomanda li tingħalaq l-ewwel.

2. **Għall-aqwa element ta' dejn tagħna, nistgħu niddikjaraw l-ispiża biex tirranġah u l-ispiża biex ġġorru f'termini speċifiċi biżżejjed biex titqabbel b'mod ġust ma' talba ta' feature?** Jekk le, ipprattikaw din il-kwantifikazzjoni flimkien bħala eżerċizzju ta' grupp bl-użu ta' element reali u kurrenti.

3. **Liema persentaġġ tal-kapaċità tal-inġinerija tagħna fil-fatt jmur lejn ir-rimedju tad-dejn, u dak il-persentaġġ ġie deċiż deliberatament jew sempliċement jiġri li huwa dak li jibqa' wara li x-xogħol tal-features jiġi allokat?** Ħares lejn l-isprints reċenti attwali tiegħek u kkalkula n-numru reali minflok ma tiddependi fuq l-impressjoni.

4. **Il-backlog tad-dejn tagħna huwa pprijoritizzat skont l-impatt ġenwin tan-negozju, jew skont liema element tqajjem l-aktar b'mod persistenti jew ilu hemm l-aktar fit-tul?** Qabbel il-prijoritizzazzjoni kurrenti tiegħek mad-data tal-churn (suġġett 4.3) u ara jekk it-tnejn jallinjawx.

5. **Liema elementi ta' dejn għandna b'mod espliċitu naċċettaw bħala permanenti, aktar milli nħalluhom joqogħdu b'mod indefinit fuq backlog attiv?** Identifika mill-inqas element reali wieħed fejn l-ispiża biex tirranġa ġenwinament taqbeż l-ispiża biex ġġorru, u iddiskuti li tmexxih għal stat b'mod espliċitu deprijoritizzat.

6. **Kif inbidel il-backlog tad-dejn tagħna fl-aħħar sena, jikber, jiċkien, jew jibqa' ċatt, u dik it-tendenza taqbel mal-intuwizzjoni tagħna?** Segwi dan maż-żmien aktar milli dejjem tħares biss lejn stampa waħda; it-tendenza ta' spiss hija aktar informattiva mid-daqs assolut f'xi mument partikolari.

## Perspettiva skont is-settur

**Startup.** Dejn deliberat u infurmat ta' spiss huwa strateġija raġonevoli f'dan l-istadju: li tikkonsenja malajr biex tivvalida ipoteżi, bi pjan ċar biex terġa' żżur shortcuts speċifiċi jekk il-prodott jipprova ruħu, huwa skambju leġittimu, mhux falliment. Ir-riskju huwa li titlef it-traċċa ta' liema shortcuts kienu deliberati u riversibbli kontra liema bil-kwiet saru responsabbiltajiet permanenti u mhux eżaminati hekk kif tikber il-bażi tal-kodiċi.

**Negozju żgħir.** Lista sempliċi u maqsuma, anke informali, li ssemmi x-shortcuts magħrufa tiegħek u l-ispiża approssimattiva tagħhom biex jiġu rranġati normalment hija biżżejjed f'din l-iskala. Id-dixxiplina ewlenija li jixraq li tiġi adottata hija li perjodikament terġa' żżur dik il-lista aktar milli tħalliha takkumula bil-kwiet u ssir inviżibbli permezz tal-familjarità.

**Intrapriża.** Il-kapaċità protetta u allokata minn qabel għar-rimedju tikkonta l-aktar hawn, peress li l-kompetizzjoni ta' prijoritizzazzjoni individwali bejn id-dejn u x-xogħol tal-features b'mod affidabbli tiffavorixxi l-features fuq għexieren ta' timijiet simultanjament mingħajr kontrapiż strutturali. Standardizza l-prattika ta' kwantifikazzjoni tad-dejn fl-organizzazzjoni kollha sabiex l-elementi ta' dejn ikunu jistgħu jitqabblu b'mod ġust fost it-timijiet għal deċiżjonijiet ta' investiment fil-livell tal-portafoll.

**Gvern.** Is-sistemi li jgħixu fit-tul jakkumulaw dejn fuq snin jew deċennji ta' bidliet inkrementali u individwalment raġonevoli fir-rekwiżiti, ta' spiss mingħajr ebda traċċar formali tad-dejn xejn sakemm kriżi ġġiegħel il-kwistjoni. Backlog tad-dejn viżibbli u kkwantifikat huwa għodda ġenwinament persważiva biex tiġġustifika baġit ta' modernizzazzjoni lill-korpi ta' sorveljanza, peress li jibdel pretensjoni vaga "is-sistema hija qadima" f'każ speċifiku u ffiżżat għall-investiment.

## Eżempji

**Intrapriża.** Il-pjattaforma tal-fatturazzjoni ta' kumpanija tat-telekomunikazzjoni kienet akkumulat aktar minn deċennju ta' dejn tekniku rikonoxxut b'mod informali iżda qatt segwit formalment, b'inġiniera li rutinarjament jiċċitaw "il-magna tal-fatturazzjoni hija mħawda" f'retrospettivi mingħajr segwitu. Direttur ġdid tal-inġinerija talab lil kull tim jibni backlog tad-dejn ikkwantifikat, billi stma l-ispiża tat-tiswija u l-ispiża tal-ġarr għal kull element, u alloka 15% fissa tal-kapaċità tal-inġinerija għar-rimedju tad-dejn minn hemm 'il quddiem. Fi żmien sena, l-aqwa ħames elementi bl-ogħla spiża tal-ġarr, li jirrappreżentaw frazzjoni żgħira tal-backlog totali skont l-għadd, kienu solvuti, u r-rata tal-falliment tal-bidliet (suġġett 2.10) għal deploys relatati mal-fatturazzjoni tjiebet b'mod li jitkejjel, li turi l-impatt sproporzjonat li timmira l-elementi bl-ogħla spiża tal-ġarr l-ewwel aktar milli taħdem minn ġol-backlog f'ordni arbitrarju.

**Gvern.** Is-sistema ewlenija tal-ipproċessar tad-data ta' aġenzija nazzjonali tal-istatistika, mibnija oriġinarjament aktar minn għoxrin sena qabel, qatt ma kellha evalwazzjoni formali tad-dejn minkejja rikonoxximent informali mifrux fost il-persunal li porzjonijiet sinifikanti kienu fraġli u mifhuma ħażin. Evalwazzjoni strutturata tad-dejn, li għaqqdet is-sejbiet tal-analiżi statika, id-data tal-hotspots, u intervisti mal-ftit inġiniera li fadal li kienu jifhmu l-eqdem komponenti, ipproduċiet backlog ikkwantifikat u pprijoritizzat li direttament appoġġa talba tal-baġit ta' modernizzazzjoni ta' diversi snin. Kritikament, l-evalwazzjoni wkoll identifikat b'mod espliċitu diversi komponenti legacy stabbli u rarament mimsusa bħala raġonevoli li jitħallew mhux mibdula, billi evitat riktiba mill-ġdid bla bżonn wiesgħa u għalja tas-sistema kollha favur investiment immirat fl-oqsma speċifiċi li d-data wriet li ġarrew l-ogħla spiża kontinwa.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-ġestjoni deliberata tad-dejn tekniku huwa spiża kumulattiva evitata: kull shortcut mhux indirizzat jagħmel il-bidliet futuri marġinalment aktar diffiċli, u dak l-effett jaċċellera mingħajr intervent, li eventwalment jipproduċi bażi ta' kodiċi daqshekk fraġli li anke bidliet sempliċi jsiru bil-mod u riskjużi. L-eżempju tat-telekomunikazzjoni hawn fuq juri r-redditu b'mod konkret: li timmira numru żgħir ta' elementi bl-ogħla spiża tal-ġarr ipproduċa titjib li jitkejjel fil-konsenja u fil-kwalità, sproporzjonat mal-frazzjoni modesta tal-backlog totali li dawk l-elementi rrappreżentaw.

L-ispiża totali tas-sjieda hija l-kapaċità protetta allokata għar-rimedju, tipikament 10% sa 20% tal-ħin tal-inġinerija, li hija spiża reali u viżibbli li tikkompeti mal-veloċità tal-features fit-terminu qasir. Dik l-ispiża tixraq li titħallas għax l-alternattiva, dejn mhux immaniġġjat u li jiżdied, eventwalment tiswa ferm aktar f'konsenja mnaqqsa u rati għoljin ta' difetti fuq il-bażi tal-kodiċi kollha, mhux biss l-elementi speċifiċi li tħallew mhux indirizzati.

## Anti-mudelli u nases

- **L-ebda backlog viżibbli u segwit tad-dejn:** id-dejn jitlef il-kompetizzjoni ta' prijoritizzazzjoni b'default u jiżdied b'mod inviżibbli.
- **Pretensjonijiet vagi u mhux ikkwantifikati tad-dejn:** rarament jikkompetu tajjeb kontra talbiet konkreti u kkwantifikati tal-features fl-ippjanar.
- **Tipprijoritizza d-dejn skont l-età jew il-volum tal-appoġġ aktar milli l-impatt:** tidderieġi ħażin il-kapaċità limitata ta' rimedju.
- **L-ebda kapaċità protetta għar-rimedju:** il-ħlas tad-dejn iseħħ biss b'reazzjoni, wara kriżi, aktar milli bħala prattika deliberata ta' rutina.
- **Tittratta d-dejn kollu bħala li jixraqlu daqstant li jiġi rranġat:** tonfoq sforz fuq elementi b'impatt baxx waqt li l-elementi bl-ogħla spiża tal-ġarr jibqgħu mhux indirizzati.
- **Tħalli d-dejn joqgħod b'mod indefinit fuq backlog attiv mingħajr ma qatt tiddeċiedi li huwa permanenti:** timplika xogħol futur li qatt mhux se jsir fil-fatt u tħawwad il-prijoritizzazzjoni ġenwina.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Id-dejn tekniku jiġi diskuss b'mod informali, bl-ebda backlog segwit u l-ebda kwantifikazzjoni; jitlef b'mod konsistenti kontra x-xogħol tal-features.
- **Livell 2, Żvilupp (Develop):** Xi timijiet isegwu d-dejn b'mod informali, iżda ma hemm l-ebda kwantifikazzjoni konsistenti, viżibbiltà bejn it-timijiet, jew kapaċità protetta ta' rimedju.
- **Livell 3, Standardizzazzjoni (Standardize):** Jeżisti backlog tad-dejn viżibbli u kkwantifikat fl-organizzazzjoni kollha, b'kapaċità protetta ta' rimedju allokata b'mod konsistenti.
- **Livell 4, Ġestjoni (Manage):** L-elementi tad-dejn jiġu pprijoritizzati skont l-impatt imkejjel (spiża tal-ġarr magħquda mal-churn), u d-dejn aċċettat b'mod permanenti huwa dokumentat b'mod espliċitu aktar milli mħolli ambigwu.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tista' tindika titjib speċifiku u li jitkejjel fil-konsenja jew fil-kwalità marbut ma' rimedju immirat tad-dejn, u l-ġestjoni tad-dejn hija input rutinarju u fdat għad-deċiżjonijiet ta' investiment fl-inġinerija maġenb ix-xogħol tal-features.

## Ideat għad-diskussjoni

1. X'inhu l-element ta' dejn tagħna bl-ogħla spiża tal-ġarr bħalissa, u nistgħu nikkwantifikawh?
2. Liema persentaġġ tal-kapaċità tagħna fil-fatt jmur għar-rimedju tad-dejn illum?
3. Liema element ta' dejn għandna b'mod espliċitu naċċettaw bħala permanenti aktar milli nħalluh b'mod ambigwu fuq il-backlog tagħna?
4. Il-backlog tad-dejn tagħna kiber, ċkien, jew baqa' ċatt matul l-aħħar sena?
5. Evalwazzjoni kkwantifikata tad-dejn x'kienet tiżvela li l-għarfien informali kurrenti tagħna qed jitlef?

## Punti ewlenin

- Id-dejn tekniku huwa **kompromess li jista' jiġi mmaniġġjat, mhux sigriet tal-mistħija**; ikkwantifikah aktar milli tħallih bħala tħassib vag u perpetwament deprijoritizzat.
- **Ikkwantifika l-ispiża biex tirranġa kontra l-ispiża biex ġġorr** għal kull element sabiex jikkompeti b'mod ġust kontra x-xogħol tal-features.
- **Ipprijoritizza skont l-impatt** (spiża tal-ġarr magħquda mal-churn), mhux skont l-età jew il-volum tal-appoġġ.
- Alloka **kapaċità protetta u ddedikata ta' rimedju**, deċiża bil-quddiem, peress li d-dejn b'mod affidabbli jitlef il-kompetizzjoni element b'element kontra x-xogħol tal-features inkella.
- **Aċċetta b'mod espliċitu xi dejn bħala permanenti** fejn l-ispiża biex tirranġa taqbeż l-ispiża biex ġġorr, aktar milli tħallih b'mod ambigwu fuq backlog attiv.

## Referenzi u qari addizzjonali

- Cunningham, Ward, "The WyCash Portfolio Management System" (rapport tal-esperjenza f'OOPSLA, 1992): l-oriġini tal-metafora tad-dejn tekniku.
- *Managing Technical Debt: Reducing Friction in Software Development*, minn Philippe Kruchten, Robert Nord, u Ipek Ozkaya (trattament komprensiv tal-kejl u l-ġestjoni tad-dejn tekniku).
- *Refactoring: Improving the Design of Existing Code*, minn Martin Fowler (it-tekniki ta' rimedju li backlog tad-dejn eventwalment jistrieħ fuqhom).
- *Your Code as a Crime Scene*, minn Adam Tornhill (l-analiżi tal-hotspots bħala input għall-prijoritizzazzjoni tad-dejn, suġġett 4.3).
