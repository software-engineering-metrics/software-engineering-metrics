# 7.4 It-telemetrija tar-riżultati bħala l-kewkba polari l-ġdida

## Ħarsa ġenerali u motivazzjoni

Dan is-suġġett jagħlaq il-Parti 7, u f'sens reali jagħlaq l-argument li dan il-ktieb kollu ilu jibni mis-suġġett 1.3, bi pretensjoni waħda u diretta: hekk kif l-AI ġenerattiva tagħmel l-output mhux ipproċessat irħis, **it-[telemetrija](https://en.wikipedia.org/wiki/Telemetry) tar-riżultati**, il-kejl kontinwu u strumentat ta' riżultati reali aktar milli attività jew output, tieqaf tkun prattika tajba waħda fost diversi u ssir il-prinċipju organizzattiv li programm tal-metriki jrid jinbena madwaru. Din mhix idea ġdida introdotta għall-ewwel darba hawn. Hija l-idea li s-suġġett 1.3 introduċa fil-parti tal-ftuħ ta' dan il-ktieb, issa ppreżentata bħala r-rispons meħtieġ, aktar milli sempliċement preferibbli, għal bidla teknoloġika li għamlet kull alternattiva aktar perikoluża milli kienet.

Il-loġika hija diretta. Qabel l-AI ġenerattiva, il-volum ta' output kien proxy imperfetta iżda mhux bla valur għall-isforz u, b'mod laxk, għall-valur; tim li kkonsenja aktar features, bħala minimu, kien għamel aktar xogħol, anke jekk dak ix-xogħol mhux dejjem kien ix-xogħol it-tajjeb. L-AI ġenerattiva tqatta' anke dik il-konnessjoni laxka: il-volum ta' output ma baqax jindika b'mod affidabbli l-isforz, peress li għodda tista' tiġġenerah f'sekondi, u ċertament ma jindikax il-valur, peress li s-suġġett 7.3 wera li output minfuħ jista' jeżisti flimkien ma' kwalità li tiddegrada. Il-metriki li jissopravivu din il-bidla intatti huma preċiżament dawk li dan il-ktieb enfasizza li nibnu lejhom mis-suġġetti tal-ftuħ tiegħu: ir-rata tal-ħarba tad-difetti (suġġett 5.1), l-adozzjoni tal-features (suġġett 5.2), ir-riżultati tal-klijenti u tan-negozju (suġġett 5.3), l-affidabbiltà (Parti 6), u l-benessri tal-iżviluppatur (Parti 3). L-ebda wieħed minn dawn ma jiddependi fuq kif il-kodiċi sottostanti ġie prodott; kollha jkejlu dak li fil-fatt ġara bħala riżultat.

Għal timijiet kbar, l-argument ta' dan is-suġġett għandu konsegwenzi diretti u prattiċi għal kif programm tal-metriki għandu jinbena u jerġa' jinbena 'l quddiem. L-organizzazzjonijiet tal-intrapriża li qed jiddisinjaw mill-ġdid id-dashboards tal-inġinerija tagħhom fid-dawl tal-adozzjoni tal-AI għandhom jipweġġaw l-investiment speċifikament lejn l-infrastruttura tat-telemetrija tar-riżultati li dan is-suġġett jiddeskrivi; l-organizzazzjonijiet tal-gvern, li qed jevalwaw kemm l-għodda tal-AI kif ukoll il-programmi usa' tat-teknoloġija li hija inkorporata fihom, għandhom iżommu t-tnejn mal-istess standard tat-telemetrija tar-riżultati li dan is-suġġett jirrakkomanda bħala l-linja bażi għal kwalunkwe evalwazzjoni kredibbli u li tiflaħ għall-futur.

## Prinċipji ewlenin

- **It-telemetrija tar-riżultati ssir meħtieġa, mhux sempliċement preferibbli, ladarba l-output ikun irħis.** Dan huwa l-prinċipju fundatur tas-suġġett 1.3, issa urġenti aktar milli aspirazzjonali.
- **Il-metriki li jissopravivu din il-bidla huma dawk li dan il-ktieb bena lejhom mill-bidu sat-tmiem**: id-difetti li jaħarbu, l-adozzjoni, ir-riżultati tan-negozju, l-affidabbiltà, u l-benessri.
- **Programm tal-metriki mibni primarjament madwar metriki tal-output issa huwa responsabbiltà, mhux biss għażla subottimali.** Il-metriki tal-output jistgħu jintefħu bi spiża baxxa u malajr fuq skala.
- **It-telemetrija tar-riżultati teħtieġ investiment reali**, strumentazzjoni, paċenzja għal sinjal aktar bil-mod, u dixxiplina organizzattiva biex tirreżisti l-ġibda lejn metriki tal-output aktar mgħaġġla u orħos, iżda issa mhux affidabbli.
- **Dan il-prinċipju jtul aktar minn kwalunkwe għodda jew fornitur speċifiku tal-AI.** Huwa rispons dejjiemi għal bidla dejjiema f'dak li l-output ifisser, mhux aġġustament temporanju għal tendenza li tgħaddi.

## Rakkomandazzjonijiet

### Awditja l-proporzjon tal-investiment tiegħek fil-metriki: telemetrija tar-riżultati kontra traċċar tal-output

Ikkalkula b'mod approssimattiv liema sehem mill-infrastruttura kurrenti tiegħek tal-metriki, sforz ta' strumentazzjoni, spazju fuq id-dashboard, ħin tal-laqgħat tar-reviżjoni, imur lejn metriki tar-riżultati (Parti 5, Parti 6, il-benessri tal-iżviluppatur mill-Parti 3) kontra metriki tal-output u tal-attività (għadd ta' deployments, volum ta' commits, throughput tal-pull requests). Jekk it-traċċar tal-output jiddomina, dak il-proporzjon innifsu issa huwa responsabbiltà minħabba l-argument ta' dan is-suġġett, u li tibbilanċjah mill-ġdid huwa l-bidla waħdanija tal-ogħla influwenza li dan is-suġġett jirrakkomanda.

### Investi deliberatament fl-infrastruttura tat-telemetrija tar-riżultati, bħala investiment tal-inġinerija ta' prima klassi

Il-kejl tar-riżultati, it-traċċar tal-adozzjoni tal-features, il-korrelazzjoni tar-riżultati tan-negozju (suġġett 5.3), l-istrumentazzjoni tal-affidabbiltà (Parti 6), jeħtieġ investiment reali u kontinwu tal-inġinerija li ħafna organizzazzjonijiet storikament ipprovdew b'riżorsi insuffiċjenti relattivament għall-metriki tal-output komparattivament irħas u faċli li jiddominaw ħafna dashboards illum. Ittratta dan l-investiment fl-infrastruttura bl-istess serjetà li dan il-ktieb japplika għal kwalunkwe kapaċità sinifikanti oħra tal-inġinerija, mhux bħala tħassib sekondarju wara l-investiment fl-għodda tal-AI nnifsu.

### Aċċetta u kkomunika li t-telemetrija tar-riżultati hija aktar bil-mod, u ibni paċenzja għal dan fl-aspettattivi tal-organizzazzjoni tiegħek

Il-metriki tar-riżultati huma, kważi min-natura tagħhom, aktar lagging u aktar storbjużi mill-metriki tal-output (id-distinzjoni bejn leading u lagging tas-suġġett 1.3, il-kawtela statistika tas-suġġett 1.6). Organizzazzjoni mdorrija għall-feedback mgħaġġel u sodisfaċenti li tara numru tal-output jitla' jeħtieġ tibni paċenzja ġenwina għas-sinjal aktar bil-mod u aktar onest li t-telemetrija tar-riżultati tipprovdi, u l-mexxejja jeħtieġ attivament jikkomunikaw u jimmudellaw dik il-paċenzja aktar milli b'mod rifless jilħqu għall-alternattiva aktar mgħaġġla, issa mhux affidabbli, taħt pressjoni biex juru riżultati ta' malajr.

### Uża din il-bidla bħala l-okkażjoni biex tirtira metriki tal-output ġenwinament skaduti, mhux biss biex iżżid metriki tar-riżultati ħdejhom

Skont id-dixxiplina tas-suġġett 1.1 li tirtira metriki li ma baqgħux jiggwadanjaw postu, uża dan il-mument bħala okkażjoni deliberata biex tneħħi metriki tal-output u tal-attività li din il-bidla speċifikament naqqsitilhom il-valur, aktar milli sempliċement iżżid metriki tar-riżultati fuq dashboard eżistenti mhux mibdul. Dashboard li jżomm kull metrika qadima tal-output waqt li jwaħħal oħrajn ġodda tar-riżultati jikber minfuħ aktar milli jitjieb b'mod ġenwin.

### Ittratta l-investiment fit-telemetrija tar-riżultati bħala dejjiemi, indipendenti minn kwalunkwe relazzjoni speċifika ma' għodda jew fornitur tal-AI

Ibni l-infrastruttura tat-telemetrija tar-riżultati bħala kapaċità organizzattiva permanenti, mhux bħala reazzjoni speċifika għal liema għodda tal-AI l-organizzazzjoni tiegħek tiġri li tuża din is-sena. Dan il-prinċipju, u l-infrastruttura li jitlob, se jtulu aktar minn kwalunkwe relazzjoni speċifika ma' fornitur jew ġenerazzjoni ta' għodda, u li tibnih bħala kapaċità dejjiema jipproteġi l-programm tal-metriki tiegħek kontra l-bidla teknoloġika li jmiss daqs kemm dik kurrenti.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Dashboard iddominat mill-metriki tal-output | Feedback mgħaġġel u rħis; familjari għall-biċċa l-kbira tal-organizzazzjonijiet | Issa attivament mhux affidabbli minħabba l-effett tal-AI ġenerattiva fuq l-ispiża tal-output |
| Dashboard iddominat mit-telemetrija tar-riżultati | Reżiljenti għal din il-bidla; jkejjel dak li fil-fatt jimporta | Sinjal aktar bil-mod u aktar storbjuż; jeħtieġ investiment reali fl-istrumentazzjoni |
| Żieda ta' metriki tar-riżultati flimkien ma' metriki tal-output mhux mibdula | Inkrementali, inqas tfixkil | Tipproduċi nefħa tad-dashboard aktar milli titjib ġenwin |
| Ibbilanċjar mill-ġdid sħiħ u deliberat lejn it-telemetrija tar-riżultati | Jindirizza l-bidla direttament u kompletament | Jeħtieġ l-aktar bidla organizzattiva u ta' investiment sinifikanti |

It-tensjoni ċentrali, f'sens reali, hija l-istess waħda li dan il-ktieb fetaħ biha fis-suġġett 1.3, issa msawra għall-aktar forma urġenti tagħha: **feedback mgħaġġel u familjari kontra sinjal aktar bil-mod u onest**. Il-metriki tal-output dejjem kienu aktar faċli u aktar mgħaġġla biex jiġu prodotti; l-argument ta' dan is-suġġett huwa li l-AI ġenerattiva ċaqilqet dak il-kompromess minn sempliċement subottimali għal attivament perikoluż. Solvi t-tensjoni bil-mod li dan il-ktieb irrakkomanda mis-suġġett tal-ftuħ tiegħu: ipweġġa b'mod deċiżiv lejn ir-riżultati, aċċetta l-feedback aktar bil-mod li jiġi ma' kejl ġenwin tal-valur, u ittratta d-diskumdità ta' dak il-feedback aktar bil-mod bħala l-ispiża onesta li tkejjel xi ħaġa reali aktar milli xi ħaġa sempliċement konvenjenti.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Liema sehem mill-infrastruttura kurrenti tagħna tal-metriki u mill-attenzjoni tad-dashboard imur lejn metriki tar-riżultati kontra metriki tal-output u tal-attività?** Ikkalkula dan il-proporzjon onestament; il-biċċa l-kbira tal-organizzazzjonijiet, evalwati għall-ewwel darba, isibuh aktar ippeżat lejn l-output milli kienu jaħsbu.

2. **Liema investiment speċifiku fl-infrastruttura tat-telemetrija tar-riżultati ilna nipposponu favur traċċar tal-output aktar mgħaġġel u orħos?** Semmi eżempju konkret, strumentazzjoni tal-adozzjoni tal-features, għodda tal-korrelazzjoni tar-riżultati tan-negozju, u iddiskuti x'kien jeħtieġ biex fil-fatt tinbena.

3. **L-organizzazzjoni tagħna bniet paċenzja ġenwina għall-feedback aktar bil-mod tat-telemetrija tar-riżultati, jew il-pressjoni għal riżultati ta' malajr tibqa' tiġbidna lura lejn metriki tal-output aktar mgħaġġla iżda issa mhux affidabbli?** Kun onest dwar dan il-mudell fir-rappurtar u fil-laqgħat ta' reviżjoni reċenti tiegħek stess.

4. **Liema metrika tal-output jew tal-attività fuq id-dashboard kurrenti tagħna hija kandidata ġenwina għall-irtirar, issa li l-argument ta' dan is-suġġett japplika għaliha speċifikament?** Identifika mill-inqas waħda, u iddiskuti x'ikollu bżonn jissostitwiha aktar milli sempliċement tħalli lakuna.

5. **Jekk il-fornitur tagħna tal-għodda tal-AI jew il-ġenerazzjoni kurrenti ta' assistenti tal-kodifikazzjoni bl-AI nbidlu b'mod drammatiku s-sena d-dieħla, il-programm tal-metriki tagħna xorta kien iżomm?** Dan jittestja jekk l-investiment tiegħek fit-telemetrija tar-riżultati huwiex ġenwinament dejjiemi, mibni bħala kapaċità permanenti, jew sempliċement reazzjoni speċifika għas-sitwazzjoni kurrenti tiegħek tal-għodda.

6. **Kif kienet tidher li l-organizzazzjoni tagħna timpenja ruħha għal kollox għall-argument ta' dan is-suġġett, billi tibbilanċja mill-ġdid l-investiment tagħna fil-metriki b'mod deċiżiv lejn ir-riżultati aktar milli b'mod inkrementali?** Ħażżeż dan b'mod konkret aktar milli tħallih astratt; il-lakuna bejn l-istat kurrenti u din il-viżjoni hija l-pjan direzzjonali attwali tal-organizzazzjoni tiegħek biex tirrispondi għal din il-bidla.

## Perspettiva skont is-settur

**Startup.** Li tibni t-telemetrija tar-riżultati kmieni, qabel ma l-metriki tal-output kellhom ċans isiru drawwa organizzattiva mdaħħla fil-fond, huwa ġenwinament aktar faċli milli tinstallaha aktar tard. Kumpanija żagħżugħa li tadotta l-għajnuna tal-kodifikazzjoni bl-AI mill-bidu għandha opportunità reali li tibni l-programm tal-metriki tagħha bir-riżultati l-ewwel aktar milli jkollha bżonn tħoll kultura eżistenti ddominata mill-metriki tal-output.

**Negozju żgħir.** Iffoka l-investiment fit-telemetrija tar-riżultati fuq il-metrika waħdanija tar-riżultat li l-aktar direttament tirrifletti s-sopravivenza u t-tkabbir (suġġett 5.3), aktar milli tipprova strumentazzjoni komprensiva fuq kull kategorija ta' riżultat li dan il-ktieb ikopri. Investiment modest u ffokat fit-telemetrija tar-riżultati jegħleb dashboard komprensiv ta' metriki tal-output li l-argument ta' dan is-suġġett issa speċifikament naqqaslu l-valur.

**Intrapriża.** L-ibbilanċjar mill-ġdid li dan is-suġġett jirrakkomanda huwa bidla organizzattiva ġenwina u sinifikanti f'din l-iskala, li x'aktarx teħtieġ sponsorship eżekuttiv u pjan ta' investiment ta' diversi kwarti. Ittrattah bl-istess serjetà bħal kwalunkwe investiment kbir ieħor fl-infrastruttura li dan il-ktieb ikopri, u uża l-eżempji speċifiċi u konkreti mis-suġġett 7.1 u s-suġġett 7.3, inflazzjoni tal-metriki u dilwizzjoni tal-kwalità li dashboard ibbilanċjat mill-ġdid kien jaqbad aktar kmieni, biex tibni l-każ intern għall-investiment.

**Gvern.** Il-programmi tat-teknoloġija tal-gvern evalwati primarjament fuq metriki tal-konsenja u tal-output (features ikkonsenjati, skont l-iskeda) dejjem aktar huma vulnerabbli eżattament għall-iskettiċiżmu li s-suġġett 5.3 iddeskriva, u l-argument ta' dan is-suġġett ikompli jsaħħaħ dik il-vulnerabbiltà hekk kif l-adozzjoni tal-għodda tal-AI tinfirex fl-industrija usa' li minnha jirreklutaw l-aġenziji tal-gvern u li magħha jitqabblu. Ibni t-telemetrija tar-riżultati bħala l-bażi primarja għar-rappurtar pubbliku u l-ġustifikazzjoni tal-baġit, billi tpoġġi l-organizzazzjoni tiegħek quddiem, aktar milli wara, din il-bidla.

## Eżempji

**Intrapriża.** Il-mexxejja tal-inġinerija ta' kumpanija tas-softwer, imqanqla direttament mill-kważi żball ta' inflazzjoni tal-metriki deskritt fl-eżempju tat-teknoloġija finanzjarja tas-suġġett 7.1, wettqu awditu sħiħ tal-proporzjon tal-investiment tagħha fil-metriki u sabu li kważi 70% tal-ispazju fuq id-dashboard u l-isforz ta' strumentazzjoni kienu ddedikati għal metriki tal-output u tal-attività, b'investiment modest u inkonsistenti biss fit-telemetrija tar-riżultati. Matul is-sena ta' wara, il-kumpanija deliberatament ibbilanċjat mill-ġdid dan il-proporzjon, billi rtirat diversi metriki tal-output li l-awditu tas-suġġett 7.1 kien immarka bħala l-aktar esposti u investiet il-kapaċità meħlusa fl-istrumentazzjoni tal-adozzjoni tal-features u tar-riżultati tan-negozju (suġġetti 5.2, 5.3). Id-dashboard li rriżulta, ippreżentat fil-laqgħa tal-bord tas-sena ta' wara, ġie b'mod espliċitu kkreditat mill-istess membru tal-bord li qabel kien xettiku bħala bażi aktar affidabbli b'mod sinifikanti biex jiġi evalwat l-investiment tal-inġinerija mill-verżjoni mimlija output li ssostitwixxa.

**Gvern.** Aġenzija nazzjonali tas-servizzi diġitali, li kienet qed tibni programm ġdid tal-metriki tal-inġinerija mill-bidu speċifikament għax id-dashboard preċedenti tagħha ddominat mill-metriki tal-output kien ġibed xettiċiżmu leġiżlattiv sostnut, adottat il-prinċipju ta' dan is-suġġett b'mod espliċitu bħala d-deċiżjoni fundatriċi tad-disinn tagħha: it-telemetrija tar-riżultati, il-ħin tal-istennija taċ-ċittadin, ir-rata tat-tlestija tas-servizz, ir-rata tal-ħarba tad-difetti, tkun il-bażi primarja għar-rappurtar pubbliku kollu, bil-metriki tal-output u tal-konsenja miżmuma biss bħala għodod dijanjostiċi interni, qatt bħala l-evidenza tat-titlu ppreżentata esternament. Dan id-disinn bir-riżultati l-ewwel, mibni deliberatament fid-dawl tal-bidla tal-AI ġenerattiva li din il-parti tiddeskrivi, ta lir-rappurtar tal-aġenzija dewmien u kredibbiltà mal-kumitat ta' sorveljanza tagħha li l-programm predeċessur tagħha, mibni madwar is-suppożizzjonijiet tal-metriki tal-output ta' ġenerazzjoni preċedenti, qatt ma kien kiseb.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq li timpenja ruħek b'mod deċiżiv għat-telemetrija tar-riżultati huwa programm tal-metriki li jibqa' affidabbli u kredibbli matul il-bidla teknoloġika kurrenti u dak kollu li jiġi warajha, aktar milli wieħed li jeħtieġ riforma sinifikanti oħra d-darba li jmiss li l-output isir irħis permezz ta' xi bidla teknoloġika futura. L-eżempju tal-kumpanija tas-softwer hawn fuq juri dan b'mod konkret: id-dashboard ibbilanċjat mill-ġdid direttament sewwa l-kredibbiltà li l-verżjoni preċedenti mimlija output kienet qiegħdet f'riskju ġenwin.

L-ispiża totali tas-sjieda hija l-investiment fl-infrastruttura tat-telemetrija tar-riżultati li dan is-suġġett jirrakkomanda, xogħol ġenwinament sinifikanti u ta' diversi kwarti għal organizzazzjoni kbira, imqabbel mar-riskju dejjiemi u fit-tul ta' programm tal-metriki li jsir progressivament inqas affidabbli hekk kif l-output ikompli jorħos. Din mhix spiża li dan il-ktieb jitlobok taċċettaha b'ħeffa; hija l-konsegwenza diretta u meħtieġa li tieħu l-argument fundatur tas-suġġett 1.3 bis-serjetà daqs kemm din il-parti finali tal-ktieb titlobok li tagħmel.

## Anti-mudelli u nases

- **Tittratta din il-bidla bħala li teħtieġ biss aġġustament inkrementali aktar milli bbilanċjar mill-ġdid ġenwin:** tissottovaluta l-iskala tal-bidla li l-AI ġenerattiva daħħlet f'dak li jfissru l-metriki tal-output.
- **Iżżid metriki tar-riżultati flimkien ma' sett mhux mibdul u xorta dominanti ta' metriki tal-output:** tipproduċi nefħa tad-dashboard aktar milli l-ibbilanċjar mill-ġdid ġenwin li dan is-suġġett jargumenta għalih.
- **Tibni investiment fit-telemetrija tar-riżultati bħala reazzjoni għal għodda speċifika kurrenti tal-AI aktar milli bħala kapaċità dejjiema:** tħalli l-organizzazzjoni esposta għall-bidla teknoloġika li jmiss bl-istess mod.
- **Tfalli li tibni paċenzja organizzattiva għall-feedback aktar bil-mod tat-telemetrija tar-riżultati:** tirriskja li terġa' lura għal metriki tal-output aktar mgħaġġla, iżda issa mhux affidabbli, taħt pressjoni għal riżultati ta' malajr.
- **Tirtira metriki tal-output mingħajr sostituzzjoni ġenwina bit-telemetrija tar-riżultati:** tħalli lakuna tal-kejl aktar milli titjib ġenwin.
- **Tippreżenta din il-bidla lill-partijiet interessati bħala sempliċement rispons għall-għodda tal-AI aktar milli bħala t-twettiq tal-prinċipju fundatur ta' dan il-ktieb:** tissottovaluta d-dewmien u l-ġeneralità tal-argument.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Id-dashboard jibqa' ddominat mill-metriki tal-output, bl-ebda rispons deliberat għall-bidla li din il-parti tiddeskrivi.
- **Livell 2, Żvilupp (Develop):** Żdiedu xi metriki tar-riżultati, iżda l-proporzjon ġenerali tal-investiment jibqa' mimli output u l-ebda metrika ma ġiet irtirata deliberatament.
- **Livell 3, Standardizzazzjoni (Standardize):** Sar awditu deliberat u bbilanċjar mill-ġdid lejn it-telemetrija tar-riżultati, b'metriki tal-output ġenwinament skaduti rtirati, fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** L-infrastruttura tat-telemetrija tar-riżultati hija ttrattata bħala investiment tal-inġinerija ta' prima klassi u kontinwu, u l-paċenzja organizzattiva għall-feedback aktar bil-mod tagħha hija kkultivata u protetta b'mod attiv.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Il-programm tal-metriki tal-organizzazzjoni huwa mmexxi mit-telemetrija tar-riżultati bħala prinċipju ta' disinn dejjiemi u permanenti, ippruvat reżiljenti matul il-bidla teknoloġika kurrenti u mibni b'mod espliċitu biex jibqa' reżiljenti matul dak kollu li jiġi wara.

## Ideat għad-diskussjoni

1. X'inhu l-proporzjon attwali kurrenti tagħna tal-investiment bejn il-metriki tar-riżultati u tal-output?
2. Liema metrika waħda tal-output għandna nirtiraw dan il-kwart, u liema metrika tar-riżultat għandha tissostitwiha?
3. Fejn l-impazjenza organizzattiva ġibdetna lura lejn metriki tal-output aktar mgħaġġla iżda inqas affidabbli reċentement?
4. L-investiment tagħna fit-telemetrija tar-riżultati huwa dejjiemi, jew marbut speċifikament mas-sitwazzjoni kurrenti tagħna tal-għodda tal-AI?
5. X'kien jeħtieġ biex nimpenjaw ruħna għal kollox għall-argument ta' dan is-suġġett, aktar milli naġġustaw b'mod inkrementali?

## Punti ewlenin

- It-telemetrija tar-riżultati ssir **meħtieġa, mhux sempliċement preferibbli**, ladarba l-AI ġenerattiva tagħmel l-output irħis; dan huwa l-prinċipju fundatur tas-suġġett 1.3, issa urġenti.
- Il-metriki li **jissopravivu din il-bidla** huma dawk li dan il-ktieb jibni lejhom mill-bidu sat-tmiem: id-difetti li jaħarbu, l-adozzjoni, ir-riżultati tan-negozju, l-affidabbiltà, u l-benessri.
- **Awditja u bbilanċja mill-ġdid il-proporzjon tal-investiment tiegħek fil-metriki** deliberatament, billi tirtira metriki tal-output ġenwinament skaduti aktar milli biss iżżid metriki tar-riżultati ħdejhom.
- Ibni **paċenzja organizzattiva għall-feedback aktar bil-mod tat-telemetrija tar-riżultati**, u irreżisti l-ġibda lura lejn metriki tal-output aktar mgħaġġla iżda issa mhux affidabbli taħt pressjoni.
- Ibni dan l-investiment bħala **kapaċità dejjiema**, indipendenti minn kwalunkwe għodda jew fornitur speċifiku tal-AI, li tipproteġi l-programm tal-metriki tiegħek kontra bidliet teknoloġiċi futuri kif ukoll dik kurrenti.

## Referenzi u qari addizzjonali

- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (il-pedament tal-kejl ibbażat fuq ir-riżultati li dan il-ktieb kollu, u dan is-suġġett tal-għeluq tal-Parti 7, jibni fuqu).
- *Lean Analytics*, minn Alistair Croll u Benjamin Yoskovitz (id-distinzjoni bejn metriki azzjonabbli u tal-vanità li l-argument ta' dan is-suġġett jestendi għall-era tal-AI).
- *The Innovator's Dilemma*, minn Clayton M. Christensen (il-mudell ġenerali ta' metriki u prattiki stabbiliti li jsiru responsabbiltajiet taħt bidla teknoloġika li tfixkel).
- *Measure What Matters*, minn John Doerr (l-istabbiliment ta' miri orjentati lejn ir-riżultati bħala prinċipju organizzattiv għal programm tal-metriki, il-mudell li dan is-suġġett jargumenta li għandu issa jkun id-default, mhux l-eċċezzjoni).
