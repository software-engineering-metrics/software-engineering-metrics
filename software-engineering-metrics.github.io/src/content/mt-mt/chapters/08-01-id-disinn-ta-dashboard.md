# 8.1 Id-disinn ta' dashboard tal-metriki tal-inġinerija

## Ħarsa ġenerali u motivazzjoni

Kull metrika li dan il-ktieb kopra eventwalment trid tgħix x'imkien li nies reali fil-fatt iħarsu lejh, u [dashboard](https://en.wikipedia.org/wiki/Dashboard_(business)) iddisinjat ħażin jista' jħassar ix-xogħol bir-reqqa ta' kull suġġett preċedenti: metriki onesti, iggvernati tajjeb, u mqabbla mal-garanziji ppreżentati b'mod diżonest, imħawda, jew lill-udjenza żbaljata jipproduċu eżattament it-taħwid u n-nuqqas ta' fiduċja li dan il-ktieb ħadem biex jipprevjeni. Dan is-suġġett huwa dwar is-sengħa speċifika tad-disinn tad-dashboard: li tagħżel x'turi lil min, li tivviżwalizzah onestament, u li tistruttura l-artefatt kollu sabiex fil-fatt jintuża biex jittieħdu deċiżjonijiet aktar milli jiġi injorat jew, agħar, moqri ħażin.

Id-dixxiplina ċentrali li dan is-suġġett jirrakkomanda hija disinn speċifiku għall-udjenza. Dashboard mibni għall-istandup ta' kuljum ta' tim tal-inġinerija individwali jeħtieġ metriki differenti, granularità differenti, u densità viżwali differenti minn wieħed mibni għal reviżjoni eżekuttiva ta' kull kwart, u dashboard wieħed, "daqs wieħed għal kulħadd," li jipprova jaqdi ż-żewġ udjenzi normalment ma jaqdi lil ebda waħda tajjeb. Dan is-suġġett jittratta d-disinn tad-dashboard bħala dixxiplina ġenwina tad-disinn, mhux biss ħsieb wara tar-rappurtar, billi jistrieħ fuq il-prinċipji tal-onestà statistika tas-suġġett 1.6 mill-bidu sat-tmiem: kull għażla ta' viżwalizzazzjoni jew tgħin jew tfixkel il-ħila tal-qarrej li jasal għall-konklużjoni t-tajba mid-data.

Għal timijiet kbar, id-disinn tad-dashboard huwa fejn il-ħafna garanziji individwali fil-livell tal-metrika ta' dan il-ktieb jew jissopravivu fil-prattika jew jintilfu. L-organizzazzjonijiet tal-intrapriża li jħaddmu għexieren ta' dashboards tat-timijiet jeħtieġu konsistenza mingħajr riġidità, standards maqsuma li xorta jippermettu li jiġu ssodisfati l-ħtiġijiet speċifiċi ta' kull udjenza; l-organizzazzjonijiet tal-gvern, li d-dashboards tagħhom jistgħu jiffaċċjaw skrutinju pubbliku jew iservu bħala l-bażi għar-rappurtar ta' sorveljanza, jeħtieġu li l-istandards onesti ta' viżwalizzazzjoni li dan is-suġġett jirrakkomanda jiġu applikati b'rigoru partikolari, peress li chart qarrieqa skoperta minn reviewer estern tagħmel ħsara lill-kredibbiltà ferm lil hinn mill-metrika speċifika involuta.

## Prinċipji ewlenin

- **Iddisinja għal udjenza u deċiżjoni speċifiċi, mhux għal kopertura komprensiva.** Dashboard li jipprova jaqdi lil kulħadd normalment ma jaqdi lil ħadd tajjeb.
- **Kull għażla ta' viżwalizzazzjoni jew tgħin jew attivament tqarraq.** Applika l-onestà statistika tas-suġġett 1.6 b'mod rigoruż: tendenza reali, assi onesti, inċertezza viżibbli.
- **Inqas metriki magħżula tajjeb jegħlbu l-kopertura komprensiva.** Il-prinċipju li jimxi ma' dan il-ktieb, mis-suġġett 1.1 'il quddiem, japplika direttament għad-disinn tad-dashboard.
- **Dashboard jeħtieġ sid u kadenza ta' reviżjoni**, eżattament bħal kwalunkwe metrika iggvernata oħra (suġġett 1.4), jew jiddegrada f'artefatt mhux miżmum u mhux fdat.
- **Il-pari tal-garanziji jappartjenu fl-istess veduta.** Qatt ma tissepara metrika inċentivata mill-garanzija tagħha fuq dashboards differenti jew sezzjonijiet differenti.

## Rakkomandazzjonijiet

### Iddisinja dashboards distinti għal udjenzi u deċiżjonijiet distinti

Ibni veduti separati u speċifiċi għall-iskop aktar milli dashboard wieħed li jaqdi kull udjenza: dashboard operattiv fil-livell tat-tim (kadenza ta' kuljum jew ta' kull ġimgħa, metriki granulari ta' konsenja u kwalità għall-użu tat-tim stess), dashboard tal-mexxejja (kadenza ta' kull xahar jew kwart, ippeżat lejn ir-riżultati skont is-suġġett 7.4, inqas metriki, aktar kuntest), u, fejn relevanti, dashboard li jħares lejn barra (għall-klijenti, il-korpi ta' sorveljanza, jew il-pubbliku, iggvernat bir-reqqa skont ir-rigoru skalat mal-konsegwenzi tas-suġġett 1.4). Kull wieħed jaqdi deċiżjoni differenti u għandu jiġi ddisinjat għal dik id-deċiżjoni speċifikament, mhux bħala veduta ffiltrata ta' dashboard prinċipali wieħed.

### Applika standards onesti ta' viżwalizzazzjoni b'mod konsistenti

Segwi l-prinċipji tal-onestà statistika tas-suġġett 1.6 bħala rekwiżiti iebsa tad-disinn, mhux irfinar fakultattiv: ibda l-assi tal-valuri minn żero sakemm ma tkunx dokumentata eċċezzjoni ddikjarata u viżibbli, uri t-tendenza maż-żmien aktar milli stampa waħda, uża medjani u perċentili aktar milli medji għal data mgħawġa, u annota l-kuntest (deploys, inċidenti, bidliet organizzattivi) sabiex qarrej ikun jista' jiddistingwi bidla ġenwina mill-istorbju. Evita l-manipulazzjonijiet speċifiċi taċ-charts li s-suġġett 1.6 semma direttament: assi doppji li jimplikaw korrelazzjoni falza, firxiet ta' dati magħżula b'mod selettiv, u effetti 3-D li jgħawġu l-proporzjon.

### Qatt ma tissepara metrika mill-garanzija mqabbla tagħha fuq veduti differenti

Skont il-prinċipju tat-tqabbil mal-garanziji tas-suġġett 1.2 bħala regola iebsa tad-disinn tad-dashboard: il-frekwenza tad-deployment u r-rata tal-falliment tal-bidliet (suġġett 2.10) jappartjenu fl-istess veduta, dejjem viżibbli flimkien, qatt maqsuma fuq dashboard tal-"veloċità" u dashboard separat tal-"kwalità" li udjenzi differenti jistgħu jaraw f'iżolament. Din mhix preferenza minuri tat-tqassim; li tissepara metrika mill-garanzija tagħha fuq dashboards differenti terġa' toħloq eżattament ir-riskju ta' espożizzjoni għall-inċentivi li s-suġġett 1.2 iwissi dwaru, anke jekk iż-żewġ numri teknikament jiġu segwiti x'imkien.

### Assenja sid imsemmi u kadenza ta' reviżjoni lil kull dashboard

Applika d-dixxiplina ta' governanza tas-suġġett 1.4 direttament lill-artefatt tad-dashboard innifsu, mhux biss lill-metriki individwali li juri: semmi sid responsabbli għall-preċiżjoni u r-relevanza kontinwi tad-dashboard, u stabbilixxi kadenza ta' reviżjoni li fiha jiżdiedu, jiġu rtirati, jew jiġu kkunsidrati mill-ġdid il-metriki. Dashboard bl-ebda sid jiddegrada eżattament bil-mod li tiddegrada metrika mingħajr sid (suġġett 1.4), billi jakkumula tiles skaduti li ħadd m'għandu l-awtorità jew ir-responsabbiltà li jiżbor.

### Ibni fih dikjarazzjoni espliċita u viżibbli ta' għalxiex id-dashboard mhuwiex

Skont id-distinzjoni bejn dijanjostiku u evalwattiv tas-suġġett 1.1, iddikjara direttament u b'mod viżibbli fuq kwalunkwe dashboard li l-metriki tiegħu jistgħu plawsibbilment jiġu użati ħażin għall-evalwazzjoni individwali, eżattament għalxiex id-dashboard mhuwiex: "dawn il-metriki jiddeskrivu s-saħħa tat-tim u tas-sistema; ma jintużawx fir-reviżjonijiet tal-prestazzjoni individwali." Din id-dikjarazzjoni espliċita, applikata speċjalment għal kwalunkwe dashboard li jkun fih data tal-attività (suġġett 3.4) jew data tat-tagħbija on-call (suġġett 6.3), hija għażla żgħira ta' disinn b'effett kbir fuq il-prevenzjoni ta' eżattament it-tiżżerżiq evalwattiv li dan il-ktieb iwissi dwaru mill-bidu sat-tmiem.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Dashboard wieħed u komprensiv għall-udjenzi kollha | Sempliċi biex tibni u żżomm artefatt wieħed | Ma jaqdi lil ebda udjenza speċifika tajjeb; qawwi wisq għal xi wħud, insuffiċjenti għal oħrajn |
| Dashboards speċifiċi għall-udjenza | Kull wieħed jaqdi d-deċiżjoni attwali tiegħu tajjeb | Aktar artefatti biex tibni, iżżomm, u żżomm konsistenti |
| Kopertura komprensiva tal-metriki fuq kull veduta | Xejn ma jinqabeż | Għeja tad-dashboard; tidfen il-metriki li fil-fatt jimportaw għad-deċiżjoni ta' dik l-udjenza |
| Għażla minima u mmexxija mid-deċiżjoni tal-metriki għal kull dashboard | Iffokata, azzjonabbli, aktar faċli biex tiġi fdata | Teħtieġ dixxiplina deliberata ta' kurazija u tirriskja li tħalli barra xi ħaġa relevanti |

It-tensjoni ċentrali hija **komprensività kontra fokus**, it-tensjoni fundatriċi tas-suġġett 1.1 applikata speċifikament għad-disinn tad-dashboard. Dashboard komprensiv jinħass aktar sigur, xejn ma jitħalla barra, iżda normalment jaqdi l-udjenza attwali tiegħu agħar minn wieħed iffokat mibni speċifikament madwar id-deċiżjonijiet li dik l-udjenza jeħtieġ tieħu. Solvi t-tensjoni billi tibni dashboards multipli u speċifiċi għall-iskop aktar milli wieħed komprensiv, billi taċċetta l-ispiża modesta addizzjonali ta' manutenzjoni ta' diversi artefatti ffokati bi tpartit ma' li kull wieħed fil-fatt ikun utli għall-udjenza intiża tiegħu.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Id-dashboard kurrenti tagħna jipprova jaqdi udjenzi multipli fl-istess ħin, u jekk iva, lil min fil-fatt jaqdi tajjeb?** Għaddi mid-dashboard eżistenti tiegħek u identifika l-udjenza primarja attwali tiegħu kontra l-udjenza intiża; nuqqas ta' qbil hawn huwa komuni u jixraq li jissemma direttament.

2. **Xi waħda mid-dashboards tagħna tissepara metrika inċentivata mill-garanzija mqabbla tagħha fuq veduti differenti?** Awditja d-dashboards kurrenti tiegħek speċifikament għal dan il-mudell, billi tiċċekkja kull waħda mill-metriki DORA tal-Parti 2 u l-pari tagħhom bħala punt ta' bidu.

3. **Il-viżwalizzazzjonijiet tad-dashboard tagħna kienu jgħaddu mill-istandards onesti ta' viżwalizzazzjoni tas-suġġett 1.6: assi bbażati fuq żero, tendenza fuq stampa, medjani fuq medji għal data mgħawġa?** Irrevedi ċ-charts kurrenti attwali tiegħek kontra din il-lista ta' verifika direttament.

4. **Kull dashboard li nżommu għandu sid imsemmi u kadenza ta' reviżjoni, jew xi wħud sempliċement jeżistu mingħajr ma ħadd ikun responsabbli li jżommhom preċiżi u relevanti?** Jekk xi dashboard jonqsu sid imsemmi, dik il-lakuna tixraq li tingħalaq immedjatament, peress li dashboard bla sid jiddegrada eżattament bil-mod li tiddegrada metrika bla sid.

5. **Xi dashboard li l-metriki tiegħu jistgħu plawsibbilment jiġu użati ħażin għall-evalwazzjoni individwali jiddikjara b'mod espliċitu għalxiex mhuwiex?** Iċċekkja kwalunkwe dashboard li fih data tal-attività jew tat-tagħbija on-call speċifikament għal din id-dikjarazzjoni espliċita.

6. **Jekk erġajna ddisinjajna d-dashboards tagħna mill-bidu llum, udjenza wara udjenza, billi nibdew mid-deċiżjoni li kull udjenza jeħtieġ tieħu, kemm kien ikun differenti r-riżultat minn dak li bħalissa jeżisti?** Dan l-esperiment tal-ħsieb ta' spiss jiżvela kemm struttura tad-dashboard akkumulat permezz tal-inerzja aktar milli permezz ta' disinn deliberat.

## Perspettiva skont is-settur

**Startup.** Dashboard wieħed u sempliċi normalment huwa xieraq f'din l-iskala, peress li t-tim kollu u l-mexxejja ta' spiss huma l-istess grupp żgħir ta' nies li jieħdu l-biċċa l-kbira l-istess deċiżjonijiet. Iffoka fuq l-istandards onesti ta' viżwalizzazzjoni u d-dikjarazzjoni espliċita "mhux għall-evalwazzjoni" anke fuq skala żgħira, peress li dawn id-drawwiet huma ferm aktar faċli biex jiġu stabbiliti kmieni milli jiġu installati wara aktar tard.

**Negozju żgħir.** Il-biċċa l-kbira tal-għodda lesti jipprovdu dashboards default raġonevoli; id-dixxiplina ewlenija hija li tagħżilhom sal-ftit metriki li fil-fatt jinformaw deċiżjoni reali għan-negozju speċifiku tiegħek, aktar milli turi kull metrika li l-għodda tiġri li tikkalkula b'default.

**Intrapriża.** Il-konsistenza mingħajr riġidità hija l-isfida ċentrali hawn: għexieren ta' dashboards tat-timijiet jeħtieġu biżżejjed standard maqsum (regoli onesti ta' viżwalizzazzjoni, tqabbil mal-garanziji, dixxiplina tas-sjieda) biex ikunu affidabbli u komparabbli, waqt li xorta jħallu l-ħtiġijiet operattivi speċifiċi ta' kull tim jiffurmaw il-veduta tiegħu stess. Investi fi standard maqsum ta' disinn tad-dashboard, infurzat permezz tal-governanza (suġġett 1.4), aktar milli jew mudell riġidu "daqs wieħed għal kulħadd" jew dashboards lokali kompletament mhux strutturati u inkonsistenti.

**Gvern.** Dashboards li jiffaċċjaw skrutinju estern jew ta' sorveljanza jeħtieġu rigoru partikolari fil-viżwalizzazzjoni onesta u dokumentazzjoni espliċita tal-governanza, peress li chart qarrieqa skoperta minn reviewer estern tagħmel ħsara lill-kredibbiltà istituzzjonali ferm lil hinn mill-metrika speċifika involuta. Applika l-ogħla standard tar-rakkomandazzjonijiet ta' dan is-suġġett speċifikament għal kwalunkwe dashboard li jħares lejn barra.

## Eżempji

**Intrapriża.** Kumpanija tat-teknoloġija tal-loġistika kienet, għal snin, żammet dashboard waħdani tas-"saħħa tal-inġinerija" li kien jaraw kemm it-timijiet individwali tal-inġinerija kif ukoll it-tim eżekuttiv tal-mexxejja, b'aktar minn erbgħin tile li jkopru kollox mill-għadd individwali ta' commits sar-riżultati tan-negozju ta' kull kwart. L-ebda udjenza ma sabitu ġenwinament utli: l-inġiniera injoraw it-tiles tar-riżultati tan-negozju bħala irrelevanti għax-xogħol tagħhom ta' kuljum, u l-eżekuttivi ġew meġħluba b'metriki granulari tal-konsenja bl-ebda kuntest għall-interpretazzjoni. Li jinqasam f'dashboard operattiv iffokat u ta' sitt tiles għat-tim u dashboard separat ta' tmien tiles għall-mexxejja, it-tnejn isegwu l-istandards tat-tqabbil mal-garanziji u tal-viżwalizzazzjoni onesta ta' dan is-suġġett, ipproduċa involviment li jitkejjel ogħla u, kritikament, l-eżekuttivi rrappurtaw għall-ewwel darba li setgħu jispjegaw xi jfissru n-numri meta mistoqsija mill-mexxejja tagħhom stess.

**Gvern.** Id-dashboard tas-servizzi diġitali li jħares lejn il-pubbliku ta' gvern ta' stat kien ġie kkritikat pubblikament għal chart li turi l-ħin "medju" tal-ipproċessar bl-użu ta' assi y maqtugħ li viżwalment eżaġera titjib modest, ksur tal-istandards onesti ta' viżwalizzazzjoni tas-suġġett 1.6 li ġurnalist estern tat-teknoloġija qabad u rrapporta dwaru. Id-dashboard iddisinjat mill-ġdid tal-aġenzija, mibni b'mod espliċitu kontra l-istandards ta' dan is-suġġett, assi bbażati fuq żero, medjan aktar milli medja għad-data tal-ħin tal-ipproċessar imgħawġa lejn il-lemin, u kuntest annotat b'mod ċar għal kwalunkwe bidla notevoli, ġie speċifikament imfaħħar f'artikolu ta' segwitu bħala mudell ta' preżentazzjoni trasparenti tad-data fis-settur pubbliku, li direttament sewwa l-kredibbiltà li ċ-chart preċedenti u qarrieqa kienet għamlet ħsara lilha.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq dashboards deliberati, speċifiċi għall-udjenza, u ddisinjati onestament huwa użu ġenwin u fiduċja ġenwina: l-eżempju tal-kumpanija tal-loġistika hawn fuq juri l-ispiża diretta ta' dashboard wieħed iddisinjat ħażin, involviment baxx miż-żewġ udjenzi intiżi, u l-benefiċċju dirett tad-disinn mill-ġdid, involviment li jitkejjel ogħla ladarba kull udjenza kisbet veduta fil-fatt mibnija għad-deċiżjonijiet tagħha stess.

L-ispiża totali tas-sjieda hija l-isforz tad-disinn u l-manutenzjoni għal dashboards multipli u speċifiċi għall-iskop aktar milli artefatt komprensiv wieħed, flimkien mad-dixxiplina kontinwa ta' governanza (sjieda msemmija, kadenza ta' reviżjoni) li dan is-suġġett jirrakkomanda. Dik l-ispiża hija modesta meta mqabbla mar-riskju ta' dashboard li ma jintużax, jew agħar, wieħed li attivament iqarraq bl-udjenza tiegħu u jagħmel ħsara lill-kredibbiltà, kif juri b'mod konkret l-eżempju tal-gvern hawn fuq.

## Anti-mudelli u nases

- **Dashboard wieħed li jipprova jaqdi kull udjenza:** normalment ma jaqdi lil ħadd tajjeb.
- **Tissepara metrika inċentivata mill-garanzija tagħha fuq veduti differenti:** terġa' toħloq ir-riskju ta' espożizzjoni għall-inċentivi li s-suġġett 1.2 iwissi dwaru.
- **Għażliet diżonesti ta' viżwalizzazzjoni:** assi maqtugħa, firxiet ta' dati magħżula b'mod selettiv, u assi doppji kollha jqarrqu bil-qarrejja, xi drabi b'konsegwenzi reali fuq ir-reputazzjoni.
- **L-ebda sid imsemmi jew kadenza ta' reviżjoni għad-dashboard innifsu:** l-artefatt jiddegrada eżattament bil-mod li tiddegrada metrika bla sid.
- **L-ebda dikjarazzjoni espliċita ta' għalxiex dashboard mhuwiex:** tistieden it-tiżżerżiq evalwattiv li dan il-ktieb iwissi dwaru mill-bidu sat-tmiem.
- **Kopertura komprensiva ta' tiles fuq kurazija ffokata u mmexxija mid-deċiżjoni:** tipproduċi għeja tad-dashboard u tidfen dak li fil-fatt jimporta.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Dashboard wieħed u mhux ikkurat, jekk jeżisti, jaqdi l-udjenzi kollha ħażin, bl-ebda standard onest ta' viżwalizzazzjoni jew tqabbil mal-garanziji.
- **Livell 2, Żvilupp (Develop):** Jeżistu xi veduti speċifiċi għall-udjenza, iżda l-istandards ta' viżwalizzazzjoni huma inkonsistenti u s-sjieda mhix ċara.
- **Livell 3, Standardizzazzjoni (Standardize):** Dashboards speċifiċi għall-udjenza bi standards ta' viżwalizzazzjoni konsistenti u onesti u tqabbil mal-garanziji huma stabbiliti fl-organizzazzjoni kollha, kull wieħed b'sid imsemmi.
- **Livell 4, Ġestjoni (Manage):** Id-dashboards jiġu rreveduti f'kadenza regolari, b'dikjarazzjonijiet espliċiti "mhux għall-evalwazzjoni" fejn relevanti, u t-tiles skaduti jiġu miżbura b'mod attiv.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Il-prattika ta' disinn tad-dashboard tal-organizzazzjoni hija kapaċità fdata u ggvernata tajjeb, u l-organizzazzjoni tista' tindika każijiet speċifiċi fejn dashboards onesti u ddisinjati tajjeb sewwew jew bnew il-fiduċja tal-partijiet interessati.

## Ideat għad-diskussjoni

1. Min hija l-udjenza primarja attwali tad-dashboard kurrenti tagħna, kontra l-udjenza intiża tiegħu?
2. Xi waħda mid-dashboards tagħna tissepara metrika mill-garanzija tagħha?
3. Iċ-charts kurrenti tagħna kienu jgħaddu minn awditu ta' viżwalizzazzjoni onesta?
4. Kull dashboard li nżommu għandu sid imsemmi b'mod ċar u responsabbli?
5. Kif kien jidher disinn mill-ġdid mill-bidu, bl-udjenza l-ewwel, tad-dashboards tagħna?

## Punti ewlenin

- Iddisinja **dashboards speċifiċi għall-udjenza** għal deċiżjonijiet speċifiċi, mhux artefatt komprensiv wieħed li jipprova jaqdi lil kulħadd.
- Applika **standards onesti ta' viżwalizzazzjoni** (suġġett 1.6) bħala rekwiżiti iebsa: assi bbażati fuq żero, tendenza fuq stampa, medjani fuq medji għal data mgħawġa.
- **Qatt ma tissepara metrika inċentivata mill-garanzija tagħha** fuq veduti differenti; żomm il-pari tal-garanziji fuq l-istess dashboard.
- Assenja **sid imsemmi u kadenza ta' reviżjoni** lil kull dashboard, eżattament kif is-suġġett 1.4 jeħtieġ għal kwalunkwe metrika iggvernata.
- Iddikjara b'mod espliċitu **għalxiex dashboard mhuwiex**, speċjalment fejn data tal-attività jew tat-tagħbija operattiva tista' tiġi użata ħażin għall-evalwazzjoni individwali.

## Referenzi u qari addizzjonali

- *The Visual Display of Quantitative Information*, minn Edward R. Tufte (it-test fundamentali dwar il-viżwalizzazzjoni onesta u ta' integrità għolja tad-data).
- *Storytelling with Data*, minn Cole Nussbaumer Knaflic (disinn prattiku ta' dashboards u charts għal udjenzi tan-negozju).
- *Information Dashboard Design*, minn Stephen Few (prinċipji ta' disinn speċifiċi għad-dashboard għal komunikazzjoni effettiva u onesta).
- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (id-dixxiplina tat-tqabbil tal-metriki li dan is-suġġett japplika direttament għat-tqassim tad-dashboard).
