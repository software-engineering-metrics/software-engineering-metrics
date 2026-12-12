# 6.2 Metriki tal-inċidenti: detezzjoni, rispons, u rkupru

## Ħarsa ġenerali u motivazzjoni

Dan is-suġġett ikejjel x'jiġri meta l-baġit tal-iżbalji mis-suġġett 6.1 jintefaq permezz ta' falliment attwali: **inċident**, avveniment mhux ippjanat li jiddegrada jew jinterrompi servizz. Erba' metriki jiffurmaw il-vokabularju standard għall-kejl ta' kemm organizzazzjoni tittratta dan tajjeb: **ħin medju għad-detezzjoni (MTTD)**, kemm qabel ma l-organizzazzjoni tinnota li xi ħaġa marret ħażin; **ħin medju għar-rikonoxximent (MTTA)**, kemm qabel ma xi ħadd jieħu s-sjieda tar-rispons; **ħin medju biex tiġi solvuta** jew **għall-irkupru (MTTR)**, kemm sakemm is-servizz jiġi restawrat, l-istess kunċett li s-suġġett 2.10 kopra speċifikament għal fallimenti kkawżati mid-deployment, issa ġġeneralizzat għal kwalunkwe inċident irrispettivament mill-kawża; u **frekwenza tal-inċidenti**, sempliċement kemm-il darba jiġru l-inċidenti xejn.

It-tħassib ċentrali ta' dan is-suġġett, li jirrifletti t-trattament tas-suġġett 2.10 tar-rata tal-falliment tal-bidliet, huwa li dawn in-numri huma affidabbli biss daqs il-kultura organizzattiva dwar ir-rappurtar u l-klassifikazzjoni tal-inċidenti onestament. Tim li jibża' mit-tort għal inċident għandu kull inċentiv li jirrapporta inqas, idewwem ir-rikonoxximent biex jevita li jkun "fuq l-arloġġ," jew jikklassifika avveniment serju bħala minuri biex iħares il-metriki tiegħu stess. Il-prattika tal-**postmortem [mingħajr tort](https://en.wikipedia.org/wiki/Just_culture)**, li nbdiet f'organizzazzjonijiet bħal Etsy u ġiet formalizzata fil-letteratura SRE ta' Google, teżisti speċifikament biex tneħħi dak l-inċentiv, u dan is-suġġett jittrattaha bħala prerekwiżit għal data affidabbli tal-inċidenti, mhux gosta kulturali fakultattiva mqiegħda fuq il-metriki.

Għal timijiet kbar, il-metriki tal-inċidenti jiżvelaw jekk il-kapaċità ta' detezzjoni u rispons ta' organizzazzjoni, l-għodda tar-rollback tas-suġġett 2.10 fost investimenti oħra, fil-fatt taħdimx taħt kundizzjonijiet reali u varji, mhux biss ix-xenarju speċifiku ta' falliment ikkawżat mid-deployment li dak is-suġġett kopra. L-organizzazzjonijiet tal-intrapriża u tal-gvern li jħaddmu infrastruttura kritika jiddependu fuq dawn il-metriki kemm internament, biex imexxu titjib operattiv ġenwin, kif ukoll esternament, biex juru lill-klijenti, lir-regolaturi, jew lill-pubbliku li l-inċidenti jiġu ttrattati b'kompetenza u li qed jitjiebu maż-żmien.

## Prinċipji ewlenin

- **Il-kultura mingħajr tort hija prerekwiżit għal data affidabbli tal-inċidenti**, mhux żieda fakultattiva; il-biża' tat-tort tikkorrompi r-rappurtar, il-veloċità tar-rikonoxximent, u l-klassifikazzjoni tas-severità bl-istess mod.
- **Id-detezzjoni, ir-rikonoxximent, u s-soluzzjoni huma fażijiet distinti bi tiswijiet distinti.** Ħin ġenerali bil-mod tal-irkupru jista' jaħbi problemi sottostanti differenti ħafna skont liema fażi hija fil-fatt bil-mod.
- **Il-frekwenza tal-inċidenti u l-MTTR huma sinjal imqabbel**, simili għar-rata tal-falliment tal-bidliet u l-ħin tal-irkupru ta' DORA (suġġett 2.10): l-ebda wieħed waħdu ma jgħid l-istorja sħiħa.
- **Il-klassifikazzjoni tas-severità teħtieġ l-istess rigoru bħall-klassifikazzjoni tad-difetti li jaħarbu** (suġġett 5.1): kriterji konsistenti u dokumentati, mhux ġudizzju ad hoc.
- **Il-valur ta' postmortem huwa fit-tagħlim sistemiku, mhux fil-produzzjoni ta' numru.** Il-metrika hija prodott sekondarju ta' prattika tajba, mhux l-għan tagħha.

## Rakkomandazzjonijiet

### Iddekomponi l-ħin tar-rispons għall-inċident fil-fażijiet distinti tiegħu

Ikkejjel u rrapporta l-ħin tad-detezzjoni (mill-bidu attwali tal-falliment sakemm xi ħadd jinnota), il-ħin tar-rikonoxximent (min-notifika sakemm xi ħadd jieħu s-sjieda), u l-ħin tas-soluzzjoni (mis-sjieda sa rkupru ġenwin) separatament, aktar milli biss total imħallat wieħed. Kull fażi tindika tiswija differenti: detezzjoni bil-mod tindika lakuna fil-monitoraġġ u l-allert, rikonoxximent bil-mod jindika problema tal-proċess on-call jew tal-eskalazzjoni, u soluzzjoni bil-mod tindika lakuna fl-għodda, fir-runbook, jew fil-kapaċità dijanjostika (is-suġġett 2.10 jkopri dan speċifikament għal fallimenti kkawżati mid-deployment).

### Ibni u pproteġi proċess ġenwinament mingħajr tort tal-postmortem

**Postmortem mingħajr tort** jinvestiga x'ġara u għaliex is-sistema ppermettiet li jiġri, b'mod espliċitu jevita li jattribwixxi ħtija lil individwu għal żball li kwalunkwe persuna raġonevoli fl-istess ċirkostanzi, bl-istess informazzjoni, setgħet plawsibbilment għamlet. Ipproteġi din id-dixxiplina b'mod attiv: il-mexxejja li jimmudellaw risponsi mhux punittivi għall-inċidenti, politika bil-miktub espliċita, u drawwa li tistaqsi "x'fis-sistema tagħna ppermetta dan" aktar milli "min għamel dan" huma kollha investimenti meħtieġa u kontinwi, mhux dikjarazzjoni ta' politika ta' darba.

### Ikklassifika s-severità bi kriterji konsistenti, dokumentati, u awditjati

Applika l-istess dixxiplina li s-suġġett 5.1 jirrakkomanda għad-difetti li jaħarbu għall-klassifikazzjoni tas-severità tal-inċidenti: skala fissa u dokumentata bbażata fuq l-impatt attwali fuq il-klijent jew in-negozju, applikata b'mod konsistenti fost it-timijiet, awditjata perjodikament għal tiżżerżiq. Klassifikazzjoni inkonsistenti, xi timijiet ġenerużi, xi wħud stretti, tagħmel id-data tal-inċidenti fl-organizzazzjoni kollha daqshekk mhux affidabbli għat-tqabbil daqs kemm kienet tkun data tad-difetti kklassifikata b'mod inkonsistenti.

### Segwi l-frekwenza tal-inċidenti u l-MTTR flimkien, qatt f'iżolament

MTTR li jitjieb flimkien ma' frekwenza tal-inċidenti li titla' jista' jindika tim li qed isir aħjar fit-tifi tan-nar waqt li l-affidabbiltà sottostanti tas-sistema fil-fatt tiddegrada; frekwenza tal-inċidenti li tinżel flimkien ma' MTTR li jmur għall-agħar jista' jindika fallimenti aktar rari iżda aktar severi, aktar diffiċli biex jiġu dijanjostikati, li jissostitwixxu dawk minuri frekwenti. Irrevedi t-tnejn flimkien, billi tirrifletti eżattament id-dixxiplina tat-tqabbil tal-veloċità u l-istabbiltà mill-metriki DORA tal-Parti 2, biex tikseb stampa magħquda onesta.

### Iġbed u segwi elementi ta' azzjoni sistemiċi mill-postmortems, mhux biss metriki

Il-valur reali tal-proċess tal-postmortem huwa l-elementi ta' azzjoni speċifiċi u sistemiċi li jipproduċi: allert nieqes miżjud, runbook imtejjeb, punt uniku ta' falliment imneħħi. Segwi dawn l-elementi ta' azzjoni sal-tlestija bl-istess dixxiplina bħall-backlog tad-dejn tekniku mis-suġġett 4.5, peress li postmortem li jipproduċi għarfien iżda l-ebda segwitu jaħli t-tagħlim organizzattiv li l-proċess huwa maħsub biex jaqbad.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Metrika waħda u mħallta tal-ħin tar-rispons għall-inċident | Sempliċi biex tiġi rrappurtata | Taħbi liema fażi speċifika, detezzjoni, rikonoxximent, soluzzjoni, hija l-problema attwali |
| Metriki tal-inċidenti dekomposti skont il-fażi | Dijanjostiċi, jindikaw direttament it-tiswija t-tajba | Jeħtieġu strumentazzjoni aktar bir-reqqa ta' kull tranżizzjoni tal-fażi |
| Reviżjoni tal-inċident orjentata lejn it-tort | Tħossha responsabbli, tissodisfa xewqa li tassenja responsabbiltà | Tikkorrompi l-onestà tar-rappurtar futur u rarament tirranġa l-kawża sistemika attwali |
| Prattika tal-postmortem mingħajr tort | Tipproduċi data onesta u tiswijiet sistemiċi ġenwini | Teħtieġ investiment kulturali sostnut u dixxiplina ta' tmexxija biex tinżamm |

It-tensjoni ċentrali hija **l-attrazzjoni tar-responsabbiltà individwali kontra l-ħtieġa prattika għal rappurtar onest**. Li twaħħal lil individwu wara inċident jista' jħossu sodisfaċenti u jista' jidher bħal tmexxija deċiżiva, iżda b'mod affidabbli jikkorrompi d-data ta' kull inċident futur, għax in-nies jirrapportaw inqas, idewmu r-rikonoxximent, jew jikklassifikaw ħażin is-severità ladarba jibżgħu minn konsegwenza personali. Solvi t-tensjoni favur il-prattika mingħajr tort deliberatament u b'mod konsistenti, billi tifhem li r-responsabbiltà ġenwina tiġi minn li tirranġa s-sistema li ppermettiet falliment, mhux minn li tikkastiga l-individwu li ġara li kien preżenti meta seħħ.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Niddekomponu l-ħin tar-rispons għall-inċident f'fażijiet ta' detezzjoni, rikonoxximent, u soluzzjoni, jew insegwu biss numru wieħed imħallat?** Jekk jeżisti biss numru mħallat, agħżel inċident sinifikanti reċenti u pprova rrikostrwixxi t-tqassim tal-fażijiet retroattivament biex tara x'kien jiżvela.

2. **It-tim tagħna kien ġenwinament jemmen li l-proċess tal-postmortem tagħna huwa mingħajr tort, jew il-biża' tal-konsegwenza xorta tifforma kif l-inċidenti jiġu rrappurtati u diskussi?** Staqsi dan direttament u onestament; politika mingħajr tort iddikjarata li ma tkunx fil-fatt mgħixa ma tipproduċix data affidabbli.

3. **Żewġ timijiet differenti kienu jikklassifikaw is-severità tal-istess inċident bl-istess mod?** Agħżel inċident reali u ambigwu tal-passat u itlob lil rappreżentanti minn timijiet differenti jikklassifikawh b'mod indipendenti, imbagħad qabbel ir-riżultati.

4. **Nirrivedu l-frekwenza tal-inċidenti u l-MTTR flimkien, jew waħda tirċievi aktar attenzjoni mill-oħra?** Iċċekkja l-prattika attwali tiegħek tar-rappurtar u r-reviżjonijiet għal dan it-tqabbil, billi tirrifletti l-istess dixxiplina li s-suġġett 2.10 jirrakkomanda għall-metriki tal-istabbiltà DORA.

5. **Liema persentaġġ tal-elementi ta' azzjoni tal-postmortem tagħna mill-aħħar sitt xhur fil-fatt tlestew?** Jekk bħalissa ma ssegwix dan, dik il-lakuna tixraq li tissemma; proċess ta' postmortem b'rata baxxa ta' tlestija tal-elementi ta' azzjoni qed jipproduċi għarfien mingħajr segwitu.

6. **Il-biża' tat-tort qatt ġiegħlet lil xi ħadd idewwem ir-rappurtar jew ir-rikonoxximent ta' inċident?** Din hija mistoqsija skomda iżda importanti; tweġiba onesta "iva, u hawn x'ġara" hija ferm aktar siewja għas-saħħa tal-proċess tiegħek tal-inċidenti minn "le" rifless.

## Perspettiva skont is-settur

**Startup.** Ir-rispons għall-inċidenti ta' spiss huwa informali bi ħtieġa b'tim żgħir, u d-dekompożizzjoni formali tal-fażijiet tista' ma tkunx meħtieġa għall-ewwel. Id-drawwa li tixraq li tiġi adottata kmieni hija n-normi ta' diskussjoni mingħajr tort mill-ewwel inċident nnifsu, peress li d-drawwiet kulturali stabbiliti kmieni huma ferm aktar faċli biex jinżammu milli biex jiġu installati wara ladarba jkun ħa għeruq mudell imħajjar lejn it-tort.

**Negozju żgħir.** Reġistru sempliċi u maqsum tal-inċidenti, anke informali, bi klassifikazzjoni bażika tas-severità u retrospettiva qasira u mingħajr tort għal kwalunkwe ħaġa sinifikanti, taqbad il-biċċa l-kbira tal-valur ta' dan is-suġġett mingħajr bżonn ta' għodda sofistikata jew pjattaforma ddedikata għall-ġestjoni tal-inċidenti.

**Intrapriża.** Il-klassifikazzjoni konsistenti tas-severità u kultura ġenwina u sostnuta mingħajr tort it-tnejn huma aktar diffiċli biex jinżammu fi skala, u t-tnejn huma essenzjali għal data tal-inċidenti affidabbli u komparabbli fost għexieren ta' timijiet. Investi fi kriterji ta' klassifikazzjoni dokumentati, awditjar perjodiku, u l-mudellar attiv mill-mexxejja ta' rispons mingħajr tort, peress li t-tiżżerżiq kulturali lejn it-tort għandu t-tendenza li jitħallat gradwalment mingħajr kontro-pressjoni deliberata u kontinwa.

**Gvern.** L-inċidenti li jaffettwaw servizzi pubbliċi jew infrastruttura kritika ta' spiss jiffaċċjaw skrutinju estern, attenzjoni tal-midja, jew inkjesta formali, li joħloq pressjoni qawwija lejn it-tiftix ta' tort li jista' direttament idgħajjef il-prattika interna mingħajr tort jekk mhux immaniġġjata b'mod attiv. Żomm dixxiplina interna ċara mingħajr tort għal tagħlim sistemiku ġenwin, separata minn kwalunkwe proċess estern ta' responsabbiltà li jista' jsegwi inċident serju, u kkomunika dik id-distinzjoni b'mod ċar lill-persunal.

## Eżempji

**Intrapriża.** Il-kultura tal-inġinerija ta' kumpanija tal-pagamenti kienet għal snin, b'mod informali, tittratta l-inċidenti bħala xi ħaġa li l-għarfien tagħhom għandu jiġi mminimizzat malajr biex tevita li tidher responsabbli, li wassal għal ħinijiet ta' detezzjoni u rikonoxximent fqar b'mod konsistenti li l-mexxejja inizjalment attribwew għal għodda ta' monitoraġġ inadegwata. Bidla kulturali lejn postmortems ġenwinament mingħajr tort, inklużi mexxejja li pubblikament u speċifikament faħħru r-rikonoxximent mgħaġġel u onest tal-inċidenti aktar milli jfaħħru biss soluzzjoni mgħaġġla, ipproduċiet titjib li jitkejjel kemm fil-ħin tad-detezzjoni kif ukoll fil-ħin tar-rikonoxximent fi żmien żewġ kwarti, li żvela li l-ostaklu oriġinali kien kulturali, il-biża' tat-tort, aktar milli tekniku, għodda inadegwata, kif kien inizjalment assunt.

**Gvern.** Iċ-ċentru tal-operazzjonijiet ta' aġenzija tat-trasport pubbliku kien storikament ikklassifika kważi kull interruzzjoni tas-servizz bħala "minuri" fir-reġistru intern tal-inċidenti tiegħu, mudell li direttur ġdid tas-sigurtà sab suspettuż minħabba lmenti persistenti u informali mill-persunal fuq il-post dwar problemi serji rikorrenti. Investigazzjoni żvelat li l-klassifikazzjoni "minuri" evitat proċess formali ta' rappurtar tqil meħtieġ għal severitajiet ogħla, billi ħolqot inċentiv mhux intenzjonat biex tiġi sottoklassifikata. L-aġenzija ssimplifikat ir-rekwiżiti formali tagħha ta' rappurtar għas-severitajiet kollha u b'mod espliċitu pproteġiet lill-persunal mit-tort għal rappurtar onest tas-severità, u d-data sussegwenti tal-inċidenti wriet rata aktar preċiża, u sostanzjalment ogħla, ta' interruzzjonijiet ġenwinament sinifikanti, li finalment tat lill-mexxejja stampa onesta li kontriha jipprijoritizzaw l-investiment fl-infrastruttura.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq metriki tal-inċidenti ġenwinament mingħajr tort, ikklassifikati tajjeb, u dekomposti skont il-fażi huwa data onesta li fil-fatt tmexxi titjib sistemiku, aktar milli stampa rassiguranti iżda falza prodotta minn sottorappurtar jew klassifikazzjoni ħażina mmexxija mill-biża'. L-eżempju tal-kumpanija tal-pagamenti hawn fuq juri dan b'mod konkret: tiswija kulturali, mhux investiment fl-għodda, solviet dak li l-mexxejja kienu ddijanjostikaw ħażin bħala problema teknika tad-detezzjoni.

L-ispiża totali tas-sjieda hija l-aktar investiment kulturali u fil-proċess: impenn sostnut tal-mexxejja għall-prattika mingħajr tort, kriterji ta' klassifikazzjoni tas-severità dokumentati u awditjati, u d-dixxiplina li ssegwi l-elementi ta' azzjoni tal-postmortem sal-tlestija. Dak l-investiment jiswa inqas mill-alternattiva, programm tal-metriki tal-inċidenti li jipproduċi data żbaljata b'fiduċja għax il-biża' kkorrompiet kull input fih.

## Anti-mudelli u nases

- **Reviżjoni tal-inċidenti orjentata lejn it-tort:** tikkorrompi l-onestà tar-rappurtar, il-veloċità tar-rikonoxximent, u l-klassifikazzjoni tas-severità għal kull inċident futur.
- **Issegwi biss numru mħallat tal-ħin tar-rispons:** jaħbi liema fażi speċifika, detezzjoni, rikonoxximent, soluzzjoni, hija fil-fatt il-problema.
- **Klassifikazzjoni inkonsistenti tas-severità fost it-timijiet:** tagħmel id-data tal-inċidenti fl-organizzazzjoni kollha mhux affidabbli għat-tqabbil.
- **Tirrevedi l-frekwenza tal-inċidenti u l-MTTR f'iżolament:** titlef l-istampa magħquda u onesta li s-sinjal imqabbel jipprovdi.
- **Proċess ta' postmortem li jipproduċi għarfien iżda l-ebda element ta' azzjoni komplut:** jaħli t-tagħlim organizzattiv li l-proċess huwa maħsub biex jaqbad.
- **Politika mingħajr tort iddikjarata li fil-fatt mhix mgħixa mill-mexxejja:** tipproduċi l-istess korruzzjoni tad-data mmexxija mill-biża' bħal kultura orjentata b'mod miftuħ lejn it-tort.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Ir-rispons għall-inċidenti huwa informali, ir-rappurtar huwa inkonsistenti, u kultura mħajra lejn it-tort attivament tiskoraġġixxi rappurtar onest.
- **Livell 2, Żvilupp (Develop):** Jeżisti xi traċċar tal-inċidenti, iżda l-klassifikazzjoni tas-severità hija inkonsistenti u l-prattika mingħajr tort hija ddikjarata iżda mhux mgħixa b'mod konsistenti.
- **Livell 3, Standardizzazzjoni (Standardize):** Metriki tal-inċidenti dekomposti skont il-fażi b'klassifikazzjoni tas-severità konsistenti u dokumentata jiġu segwiti fl-organizzazzjoni kollha, bi prattika ġenwinament mingħajr tort tal-postmortem.
- **Livell 4, Ġestjoni (Manage):** Il-frekwenza tal-inċidenti u l-MTTR jiġu rreveduti flimkien, l-elementi ta' azzjoni tal-postmortem jiġu segwiti sal-tlestija, u l-klassifikazzjoni tiġi awditjata perjodikament għall-konsistenza.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni għandha storja murija u sostnuta ta' prattika mingħajr tort li tipproduċi data onesta u tiswijiet sistemiċi ġenwini, u l-metriki tal-inċidenti direttament u b'mod affidabbli jinformaw id-deċiżjonijiet ta' investiment fl-affidabbiltà.

## Ideat għad-diskussjoni

1. Il-proċess tal-postmortem tagħna kien jissopravivi test onest ta' jekk huwiex ġenwinament mingħajr tort?
2. X'inhu t-tqassim tal-fażijiet, detezzjoni, rikonoxximent, soluzzjoni, tal-aktar inċident reċenti bil-mod tagħna?
3. Żewġ timijiet kienu jikklassifikaw is-severità tal-aħħar inċident sinifikanti tagħna bl-istess mod?
4. Liema persentaġġ tal-elementi ta' azzjoni reċenti tal-postmortem tagħna fil-fatt tlestew?
5. Il-biża' tat-tort qatt iffurmat kif inċident ġie rrappurtat jew diskuss fit-tim tagħna?

## Punti ewlenin

- **Il-kultura tal-postmortem mingħajr tort hija prerekwiżit** għal data affidabbli tal-inċidenti; il-biża' tat-tort tikkorrompi r-rappurtar, il-veloċità tar-rikonoxximent, u l-klassifikazzjoni bl-istess mod.
- Iddekomponi l-ħin tar-rispons f'fażijiet ta' **detezzjoni, rikonoxximent, u soluzzjoni**, li kull waħda tindika tiswija differenti.
- Ikklassifika s-severità bi **kriterji konsistenti, dokumentati, u awditjati**, li jirriflettu d-dixxiplina tad-difetti li jaħarbu tas-suġġett 5.1.
- Irrevedi **l-frekwenza tal-inċidenti u l-MTTR flimkien**, qatt f'iżolament, l-istess dixxiplina tat-tqabbil bħall-metriki tal-istabbiltà DORA.
- Segwi **l-elementi ta' azzjoni tal-postmortem sal-tlestija**; il-metrika hija prodott sekondarju ta' prattika tajba, mhux l-għan tagħha.

## Referenzi u qari addizzjonali

- *Site Reliability Engineering: How Google Runs Production Systems*, minn Betsy Beyer, Chris Jones, Jennifer Petoff, u Niall Richard Murphy, edituri (prattika tal-postmortem mingħajr tort u metriki tal-inċidenti).
- *The Site Reliability Workbook*, minn Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, u Stephen Thorne, edituri (gwida prattika dwar ir-rispons għall-inċidenti u l-postmortem).
- *The Field Guide to Understanding Human Error*, minn Sidney Dekker (il-każ fundamentali għall-investigazzjoni sistemika u mingħajr tort tal-fallimenti).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): artikolazzjoni bikrija u influwenti tal-prattika mingħajr tort fl-operazzjonijiet tas-softwer.
