# 2.2 Voo elemendid: funktsioonid, defektid, riskid ja võlg

## Ülevaade ja motivatsioon

**Voo element** on Flow Framework'i tööüksus ja iga voo element kuulub täpselt ühte neljast tüübist: **funktsioonid**, uus kliendile tarnitud äriväärtus või võimekus; **defektid**, kasutajate või testimise leitud vigade kvaliteediparandused; **riskid**, äri kaitsev turbe-, vastavus-, privaatsus- ja juhtimistöö; ning **võlg**, [tehniline võlg](https://en.wikipedia.org/wiki/Technical_debt), arhitektuurilised täiustused ja taristutöö, mis võimaldab tulevast kiirust. Teema 2.1 tutvustas raamistikku, kuhu need neli kategooriat kuuluvad; see teema süveneb liigitusse endasse, sest kategooriad annavad väärtust ainult siis, kui meeskond liigitab töö neisse ausalt ja järjepidevalt.

Voo elementide määrav omadus on, et jaotamine nelja tüübi vahel on **nullsummamäng**: igal perioodil on kindel hulk insenervõimsust ning iga funktsioonile kulutatud tund on tund, mida ei kulutata võlale, riskile ega defektitööle. See pole uus fakt tarkvara tarne kohta, iga insenerijuht teab juba, et võimsus on lõplik, kuid enamikul organisatsioonidel pole järjepidevat ausat viisi tegelikku jaotust näha. Sprindi kiirus loendab story pointe tüübist hoolimata; maha põletatud backlog näeb ühesugune välja, olgu selle taga uus ostukorvi voog või kolm kuud ilutut turvaparandust. Voo elemendid on olemas just selle nähtamatu jaotuse nähtavaks tegemiseks.

Suurte meeskondade jaoks muudab see nähtavus ressursivestluse olemust. Selle asemel et insenerijuht esitaks kvantifitseerimata argumendi, et „vajame rohkem aega tehnilisele võlale", annab voo elementide liigitamine päris numbri, võlg neelas eelmise kvartali võimsusest 30%, mida saab äriliste osapooltega arutada, kaitsta ja teadlikult kohandada. Paljusid paralleelseid tootesarju juhtivad ettevõtted ja valitsusasutused, mis tasakaalustavad uut kodanikele suunatud funktsionaalsust pärandsüsteemi riskiga, sõltuvad sellisest kaitstavast kvantifitseeritud kompromissist palju rohkem kui eraviisilisest mitteametlikust tundest, et „kulutame liiga palju aega hooldusele".

## Põhiprintsiibid

- **Iga voo element kuulub täpselt ühte tüüpi.** Ühe liigituse nõudmine segatud või ebamäärase asemel teeb liigituse koondaruandluses kasutatavaks.
- **Jaotus on nullsummaline, mitte liituv.** Funktsioonidele rohkem võimsust tähendab samal perioodil paratamatult vähem võimsust defektidele, riskile ja võlale.
- **Universaalselt tervet jaotust pole olemas.** Kasvufaasis noor toode peaks õigustatult kalduma funktsioonidele; päris tehnilist riski kandev küps süsteem peaks õigustatult kalduma võla- ja riskitöö poole.
- **Võla- ja riskitöö on ilma selle distsipliinita krooniliselt alateatatud.** See toimub vaikselt, neelatuna üldistesse „inseneriülesannetesse", kuni voo elementide liigitamine sunnib selle päevavalgele.
- **Liigituse kvaliteet määrab liigituse kogu väärtuse.** Ebajärjekindlalt rakendatud või tagantjärele mängitud liigitus annab numbreid, mis eksitavad, mitte ei informeeri.

## Soovitused

### Liigitage iga element vastuvõtul, kasutades iga tüübi kirjalikku määratlust

Leppige kokku lühike kirjalik määratlus selle kohta, mis teie konkreetses kontekstis on funktsioon, defekt, risk ja võlg, ja nõudke, et iga uus tööüksus liigitataks selle määratluse järgi hetkel, kui see väärtusvoogu siseneb, mitte pärast selle valmimist. Ette kokkulepitud määratlus peab vastu kiusatusele liigitada tagantjärele selle järgi, kuidas töö lõpuks välja nägi, mis ongi see mängimisrisk, mida see teema allpool otse nimetab.

### Esitage voo jaotust trendina, mitte üksiku hetkvõttena

Ühe perioodi jaotus ütleb vähem kui trend mitme perioodi üle. Püsiv nihe ühe elemenditüübi poole, funktsioonid tõusevad, samal ajal kui võlg kvartalist kvartalisse vaikselt kahaneb, on palju tugevam signaal kui ühegi perioodi number ja tavaliselt on just see muster, mida tasub osapooltega arutada enne, kui sellest saab kriis, mitte pärast.

### Seadke äriliste osapooltega, mitte ainult inseneridega, teadlik sihtjaotus

Otsustage koos toote- ja ärijuhtkonnaga, kuidas näeb teie konkreetse väärtusvoo praeguses etapis välja terve jaotus, ja vaadake siht perioodiliselt üle, selle asemel et lasta sel vaikimisi nihkuda. Noorel kasvufaasi tootel ja küpsel stabiilsusfaasi süsteemil on õigustatult erinevad terved sihid ning siht ise peaks olema läbiräägitud äriline otsus, mitte midagi, mida insenerid üksi vaikselt otsustavad.

### Kontrollige voo elementide liigitust sõltumatute tõenditega

Võrrelge perioodiliselt oma voo jaotust mõõdikutega, mis ei sõltu enesesildistamisest: läbilipsanud defektide määr (teema 5.1), tehnilise võla mõõtmine (teema 4.5) ja haavatavuste halduse mõõdikud (teema 6.4). Kui defektid või haavatavused kasvavad, samal ajal kui „defektide" ja „riski" voo elementide osakaal püsib paigal või kahaneb, on see lahknevus selgeim saadaolev signaal, et liigitus on reaalsusest eemale nihkunud.

### Jälgige eriti funktsioonitehase mustrit

Kui voo jaotus näitab funktsioone kvartalist kvartalisse neelamas peaaegu kogu võimsust, kusjuures võla- ja riskitöö ei tõuse kunagi sümboolsest osast kõrgemale, tähendab see muster (vahel nimetatakse „funktsioonitehaseks") tavaliselt, et võlga ja riski näljutatakse võimsusest, mitte et süsteem tõesti hooldust ei vajaks. See muster on lühiajaliselt mugav ja hiljem kallis, ilmudes lõpuks kvaliteedi- või turvakriisina, mis saabub voo jaotuse diagrammil hoiatuseta, sest aluseks olev kuhjumine polnud kunagi nähtav.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Formaalset liigitust pole (üldine backlog) | Protsessi üldkulu puudub | Võla-, riski- ja defektitöö jääb nähtamatuks; ressursiotsuseid raske kaitsta |
| Neljatüübiline voo elementide liigitus | Teeb võimsuse jaotuse nähtavaks ja osapooltega läbiräägitavaks | Nõuab vastuvõtuaegset distsipliini ja iga tüübi kirjalikku kokkulepitud määratlust |
| Peenem liigitus (palju alatüüpe) | Rohkem diagnostilist detaili | Rohkem liigitamistööd; rohkem numbreid osapooltele seletada |
| Tagantjärele liigitamine | Lihtsam rakendada, protsessi ette muutmata | Väga avatud mängimisele; liigitus nihkub sinna, mis paremini paistab |

Keskne pinge on **liigitamisdistsipliin versus protsessi üldkulu**. Neljatüübiline liigitus on teadlikult jäme, nii jäme, et elemendi liigitamine võtab sekundeid, mitte vaidlust, kuid see jämedus püsib ainult siis, kui vastuvõtul kirjaliku määratluse järgi liigitamise distsipliini tõesti hoitakse. Lahendage pinge, hoides liigituse täpselt nii lihtsana, neli tüüpi, mitte rohkem, ja investeerides lisarangust auditisammu (sõltumatute tõenditega ristkontroll), mitte keerukamasse liigitusskeemi, mis laguneb päris töökoormuse all.

## Küsimused meeskonnaga arutamiseks

1. **Kui liigitaksime kõik, mida meie meeskond eelmises kvartalis tarnis, milline oleks tegelik jaotus funktsioonide, defektide, riski ja võla vahel ja kas see üllataks meie osapooli?** Enamik meeskondi pole seda harjutust kunagi ausalt teinud. Proovige seda päris andmetega, enne kui eeldate, et vastust juba teate.

2. **Kas meil on kirjalik kokkulepitud määratlus selle kohta, mis meie kontekstis on funktsioon, võlg ja risk, või sõltub liigitus sellest, kes juhtumisi piletit sildistab?** Mitteametlik ebajärjekindel määratlus annab numbreid, mis paistavad täpsed, kuid pole periooditi tegelikult võrreldavad.

3. **Kas meie voo jaotus on kunagi püsivalt ühe tüübi poole nihkunud ilma, et keegi seda teadlikult otsustaks?** Aeglast nihet on perioodi kaupa lihtne märkamata jätta, kuid trendina joonistatuna ilmne. Tõmmake mitme perioodi andmed, kui teil on, ja otsige ausalt seda mustrit.

4. **Milline näeks välja terve voo jaotus meie toote praeguses etapis ja kas oleme selle sihi äriliste osapooltega tegelikult kokku leppinud?** Enamik organisatsioone pole seda sihti kunagi selgeks teinud, mis tähendab, et pole ühist alust märgata, millal tegelik jaotus sellest eemale nihkub.

5. **Kas meie voo jaotus ühtib sõltumatute tõenditega, nagu läbilipsanud defektide määr või avatud haavatavuste arv, või on seal uurimist väärt lahknevus?** Siin on lahknevus selgeim märk, et liigitus on nihkunud sellest, mis töö tegelikult on.

6. **Kas keegi meie meeskonnas võiks tarnesurve all vaikselt nimetada võla- või riskielemendi funktsiooniks ja kas me praegu märkaksime seda?** See on teema keskne mängimisrisk otse sõnastatuna. Arutage, kas praegune protsess püüaks selle tegelikult kinni, mitte ainult kas keegi teeks seda meelega.

## Sektori vaade

**Idufirma.** Formaalne liigitus tundub sageli üldkuluna, kui kogu meeskond juba teab, millega igaüks tegeleb. Kasulik miinimum selles mahus on lihtsalt nimetada neli kategooriat planeerimisel valjult, et võlga ja riski ei lükataks vaikselt tagaplaanile iga kord, kui funktsiooni tähtaeg tekitab surve, muster, mis kuhjub halvasti, kui koodibaas ja meeskond kasvavad.

**Väikeettevõte.** Üks kohandatud väli või silt olemasolevas jälgimistööriistas piisab voo elemendi tüübi püüdmiseks ilma eraldi tööriistainvesteeringuta. Järjepideva vastuvõtul liigitamise distsipliin on palju olulisem kui ükski tööriistade keerukus.

**Suurettevõte.** Siin teenib voo elementide liigitamine raamistiku väärtuse mahus, sest paljusid paralleelseid väärtusvooge juhtival suurorganisatsioonil pole muud usaldusväärset koondviisi näha, kuidas võimsus tegelikult funktsioonide, defektide, riski ja võla vahel jaotub. Investeerige tööriistadesse lõimitud liigitamisse ja perioodilisse ristkontrolli sõltumatute tõenditega; käsitsi juhuslik liigitamine ei ela organisatsiooni päris mahtu üle.

**Valitsus.** Voo jaotus annab avaliku sektori tehnoloogiajuhile kaitstava kvantifitseeritud vastuse küsimusele, miks ei tule rohkem uusi kodanikele suunatud funktsioone, kui aus vastus on, et pärandsüsteemi riski- ja võlakoorem neelab tõelise põhjendatud osa võimsusest. Selle kompromissi selgeks ja läbiräägituks tegemine, mitte vaikne neelamine, kipub järelevalveorganitega rohkem usaldust ehitama kui kvantifitseerimata viide „tehnilisele vajadusele".

## Näited

**Ettevõte.** Suure jaekaubandusettevõtte e-kaubanduse platvormimeeskond uskus sprindi kiiruse põhjal, et tarnib pidevalt funktsioone. Esimene aus voo elementide liigitamise harjutus leidis, et „funktsioonid" moodustasid tegelikult vaid 40% lõpetatud tööst ning võlg, suur osa sellest vananeva kassasüsteemiga seotud, neelas peaaegu kolmandiku võimsusest, ilma et seda oleks üheski varasemas aruandes nii nimetatud. Selle jaotuse esitamine tootejuhtkonnale koos kasvava läbilipsanud defektide määraga, mis kinnitas võlakoormust, kindlustas eraldi moderniseerimiseelarve, mida meeskond oli kaks aastat ainult kvalitatiivsete argumentidega edutult taotlenud.

**Valitsus.** Osariigi mootorsõidukiameti digilubade meeskond liigitas oma backlogi esimest korda pärast avalikku katkestust, mis tõi tähelepanu alla aluseks oleva süsteemi stabiilsuse. Harjutus näitas, et „riskitöö", peamiselt turvapaigad, mida oli nähtavate kodanikele suunatud funktsioonide kasuks korduvalt edasi lükatud, oli eelneva aasta jooksul kahanenud alla 5% võimsusest, muster, mida meeskonna tavaaruandluses polnud kunagi näha olnud. Ameti juhtkond kasutas leidu edaspidise minimaalse riskitöö osakaalu kehtestamiseks, toetudes voo jaotuse andmetele, mitte ainult üldisele poliitikasõnumile.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Voo elementide liigitamise tasuvus on kaitstav kvantifitseeritud alus ressursiotsustele, mille üle varem vaieldi kvalitatiivselt ja mis kaotasid sageli töole, mis oli osapooltele kõige nähtavam. Ülaltoodud jaekaubanduse näide, moderniseerimiseelarve kindlustamine tegelike võimsusandmete, mitte üldise üleskutsega, on muster, mida see distsipliin usaldusväärselt annab: konkreetset numbrit on palju raskem tagasi lükata kui üldist muljet, et „vajame rohkem aega hooldusele".

Omamise kogukulu on väike, kui liigitus ja selle määratlused on kokku lepitud: liigitamine lisab vastuvõtule sekundeid, mitte tähendusrikast protsessikoormust, ja jälgimiseks vajalik tööriistade lõimimine on tavaliselt üks kohandatud väli või silt. Tegelik jooksev kulu on ausa liigitamise hoidmise distsipliin tarnesurve all, mistõttu perioodiline ristkontroll sõltumatute tõenditega on sama oluline kui algne kasutuselevõtt.

## Antimustrid ja lõksud

- **Töö liigitamine tagantjärele, kui tulemus on teada:** selle teema südames olev mängimisvektor. Tarnesurve all saab meeskond vaikselt märgistada võla- või riskitöö hiljem funktsiooniks või ümardada mitmeti mõistetava elemendi tüübi poole, mis jaotusdiagrammil paremini paistab, ilma et ükski üksik otsus eraldi ebaaus näeks. Kaitsemeede on vastuvõtul liigitamine kirjaliku määratluse järgi koos perioodiliste audititega, mis võrdlevad voo jaotust sõltumatute tõenditega, nagu läbilipsanud defektide määr (teema 5.1) ja haavatavuste mõõdikud (teema 6.4), sama sõltumatute tõendite vastu auditeerimise distsipliin, mida teema 1.2 nõuab iga selle raamatu mõõdiku puhul.
- **Funktsioonide laskmine järjepidevalt neelata peaaegu kogu võimsus (funktsioonitehase muster):** näljutab võla- ja riskitööd vaikselt, kuni see ilmneb kriisina.
- **Ühe perioodi jaotuse pidamine kogu pildiks:** jätab märkamata aeglase kuhjuva nihke, mida trendivaade selgelt näitab.
- **Sihtjaotuse seadmine ilma äriliste osapoolteta:** loovutab raamistiku peamise väärtuse, ühise läbiräägitud arusaama kompromissist.
- **Ebajärjekindla või dokumenteerimata määratluse kasutamine iga tüübi kohta:** annab numbreid, mis paistavad täpsed, kuid pole aja jooksul tegelikult võrreldavad.
- **Liigituse üleprojekteerimine paljude alatüüpidega:** lisab liigitamiskoormust, mis murendab distsipliini, lisamata proportsionaalset taipamist.

## Küpsusmudel

- **Tase 1, algatamine:** Tööd jälgitakse üldiselt, voo elementide liigituseta; võla- ja riskitöö on aruandluses nähtamatu.
- **Tase 2, arendamine:** Mõned meeskonnad liigitavad voo elemente mitteametlikult, kuid määratlused on ebajärjekindlad ja liigitamine toimub sageli tagantjärele.
- **Tase 3, standardimine:** Kõik meeskonnad liigitavad vastuvõtul ühise kirjaliku määratluse järgi ja voo jaotust jälgitakse trendina.
- **Tase 4, haldamine:** Voo jaotust kontrollitakse perioodiliselt sõltumatute tõenditega ja sihtjaotused seatakse teadlikult äriliste osapooltega.
- **Tase 5, orkestreerimine:** Voo elementide andmed informeerivad otse ressursi- ja investeerimisotsuseid kogu organisatsioonis ja juhtkond suudab näidata konkreetseid otsuseid, mis tehti, sest liigitamine tegi varem nähtamatu kompromissi selgeks.

## Arutelu ideed

1. Mida näitaks eelmise kvartali töö aus voo elementide jaotus ja kas see üllataks kedagi?
2. Kas meil on iga neljast voo elemendi tüübist kirjalik määratlus või sõltub liigitus sellest, kes tööd sildistab?
3. Kas meie voo jaotus on kunagi ühe tüübi poole nihkunud ilma teadliku otsuseta selle taga?
4. Milliste sõltumatute tõendite vastu saaksime täna voo jaotust kontrollida?

## Peamised järeldused

- **Voo element** kuulub täpselt ühte neljast tüübist, funktsioonid, defektid, riskid või võlg, ja võimsuse jaotus nende vahel on **nullsummaline**.
- **Universaalselt tervet jaotust pole**; õige segu sõltub toote etapist ja peaks olema teadlik äriliste osapooltega läbiräägitud siht.
- Teema keskne mängimisvektor on **tagantjärele liigitamine**, võla- või riskitöö vaikne ümbernimetamine funktsiooniks; kaitsemeede on vastuvõtul liigitamine koos perioodiliste audititega sõltumatute tõendite vastu.
- Jälgige eriti **funktsioonitehase mustrit**, funktsioonid neelavad järjepidevalt peaaegu kogu võimsuse, mis näljutab võla- ja riskitööd, kuni see ilmneb kriisina.
- Voo jaotus on väärtuslikem **trendina** ja selle suurim tulu tuleb selle jagamisest otse äriliste osapooltega.

## Viited ja lisalugemine

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr ja George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
