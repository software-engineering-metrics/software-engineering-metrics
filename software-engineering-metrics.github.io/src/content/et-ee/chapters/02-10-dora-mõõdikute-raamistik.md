# 2.10 DORA mõõdikute raamistik

## Ülevaade ja motivatsioon

**[DORA mõõdikud](https://dora.dev/guides/dora-metrics/)** pärinevad [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment programmist, mitmeaastasest uurimisprojektist, mis avaldati hiljem Nicole Forsgreni, Jez Humble'i ja Gene Kimi raamatuna *Accelerate* ja küsitles kümneid tuhandeid inseneriala asjatundjaid, et leida, millised tarnepraktikad korreleeruvad organisatsiooni tulemuslikkusega. Tulemuseks oli neli paarikaupa mõõdikut: juurutussagedus ja muudatuste täitmisaeg mõõdavad kiirust; muudatuste ebaõnnestumise määr ja ebaõnnestunud juurutuse taastumisaeg, mida sageli lühendatakse keskmiseks taastumisajaks (MTTR), mõõdavad stabiilsust. Uurimisleid, mis tegi raamistiku märkimisväärseks, oli see, et eliitsooritajad olid korraga kiired ja stabiilsed, lükates ümber eelduse, et kiirus ja ohutus on omavahel vahetuskaubad, ning see leid on endiselt selgeim näide, mis sellel raamatul teema 1.2 kaitsemõõdiku paaritamise põhimõttest on: stiimuliga kiirusemõõdik paaritatuna stabiilsuse kaitsemõõdikuga on see, mida parima tulemuslikkusega organisatsioonid tegelikult teevad.

See raamat käsitleb DORA-t selles osas teadlikult viimasena, mitte osa korraldava raamistikuna. See paigutus pole uurimuse tagasilükkamine, sest see jääb tõeliselt rangeks ja kasutamist väärivaks. See peegeldab konkreetset tegelikku piirangut: DORA mõõdab, kui kiiresti ja ohutult torujuhe liigub, kuid vaikib sellest, mis torujuhtmes liigub. Meeskond võib näidata suurepäraseid DORA numbreid, samal ajal kui tegelik väljund on vaikselt nihkunud defektide ümbertegemise poole või näljutanud tehnilise võla ja turbetöö võimsust, muster, mille toomiseks pinnale on teemade 2.1 kuni 2.4 Flow Framework spetsiaalselt ehitatud ja mida DORA ei näe. Kasutage DORA-t nii, nagu see teema seda esitab: hästi valideeritud kitsam võrdlusmõõt torujuhtme mehaanika kohta, mitte kogu tarne tervise pilt.

Suurte meeskondade jaoks on DORA allesjäänud tegelik väärtus võrreldavus. Torujuhtme ja intsidentide andmetest järjepidevalt arvutatud mõõdik laseb organisatsioonil võrrelda tarnevõimekust paljude eri valdkondades töötavate meeskondade vahel ilma õunte ja apelsinide probleemita, mis vaevab enamikku meeskondadevahelisi võrdlusi. Ettevõtted kasutavad seda endiselt platvormiinvesteeringute prioriseerimiseks; valitsusorganisatsioonid näitavad sellega endiselt tõenditega, et moderniseerimisprogramm parandas mõõdetavalt tarne mehaanikat. Käsitlege seda DORA õige piiritletud ülesandena ja kasutage selle osa varasemaid Flow Framework'i teemasid laiema küsimuse jaoks, kas üldse tarnitakse õigeid asju.

## Põhiprintsiibid

- **DORA mõõdab torujuhet, mitte seda läbivat väärtust.** Teema 2.1 nimetab selle lünga otse; kasutage voo jaotust (teema 2.3), et näha, mida DORA ei näe.
- **Kiirust ja stabiilsust mõõdetakse koos, mitte kunagi eraldi.** DORA-teadlik armatuurlaud ilma mõlema pooleta ei kasuta raamistikku tegelikult.
- **Määratluse järjepidevus on olulisem kui toores number.** Meeskond, mis liigub järjepidevalt määratletud mõõdiku järgi „keskmiselt" „kõrgele" tulemuslikkusele, on tõeline signaal; kahe erinevalt arvutatud meeskonna võrdlus pole.
- **DORA mõõdab süsteemi, mitte üksikisikuid.** Nende mõõdikute rakendamine üksikutele inseneridele lõhub raamistiku statistilise aluse ja kutsub just seda mängimist, mille eest teema 1.2 hoiatab.
- **Kõik neli mõõdikut on asendajad, mitte eesmärgid.** Need korreleeruvad organisatsiooni tulemuslikkusega; numbri enda tagaajamine, lahus tõelisest tarne parandamisest, nurjab raamistiku eesmärgi.

## Soovitused

### Instrumenteerige juurutussagedus torujuhtmest, loendades ainult tootmisväljalaskeid

**Juurutussagedus** mõõdab, kui sageli meeskond edukalt tootmisse väljalaske teeb. Loendage ainult edukaid tootmisjuurutusi, instrumenteerituna automaatselt CI/CD torujuhtme andmetest, mitte kunagi enda teatatult. Jälgige konkreetselt asendamise mängimist, ühe tähendusrikka muudatuse jagamist mitmeks triviaalseks juurutuseks pelgalt arvu paisutamiseks, jälgides sageduse kõrval juurutuse suurust: kahanev keskmine suurus kasvava arvu kõrval on selgeim märk, et see toimub.

### Instrumenteerige muudatuste täitmisaeg esimesest commit'ist tootmiseni

**Muudatuste täitmisaeg** mõõdab aega koodimuudatuse esimesest commit'ist selle eduka juurutamiseni tootmisse. Esitage nii mediaan kui ka kõrge protsentiil, mitte ainult keskmine, järgides teema 1.6 juhiseid kallutatud ajapõhiste andmete kohta, ja jälgige määratluse nihet kummaski otspunktis, mis meelitab numbrit ilma ühegi tõelise paranemiseta.

### Määratlege muudatuste ebaõnnestumise määr kirjalikult enne meeskondade võrdlemist

**Muudatuste ebaõnnestumise määr** mõõdab nende juurutuste protsenti, mis põhjustavad parandamist nõudva rikke, tagasipööramise, kiirparanduse või intsidendi. Neist neljast on seda kõige raskem järjepidevalt määratleda, sest „rike" pole iseenesest objektiivne. Leppige kirjalikus määratluses kokku enne meeskondade võrdlemist; ilma selleta võib näiliselt õiglane võrdlus rängalt eksitada. Jälgige kahtlaselt kiiret paranemist ilma selle taga oleva protsessimuudatuseta, mis on selgeim määratluse mängimise, mitte tõelise edasimineku märk.

### Mõõtke taastumisaega avastamisest, mitte juurutuse sündmusest

**Ebaõnnestunud juurutuse taastumisaeg** mõõdab, kui kaua võtab teenuse taastamine, kui juurutus põhjustab rikke. Pange kell käima avastamisest, mitte juurutuse sündmusest endast, et number peegeldaks tegelikku taastumise viivitust, mitte seirelünka. Investeerige konkreetselt automaatse tagasipööramise võimekusse, mis on ainus kõige levinum hoob selle mõõdiku tõeliseks parandamiseks, mitte intsidendi enneaegselt lahendatuks kuulutamiseks.

### Kasutage numbri liikumise põhjuse diagnoosimiseks voomõõdikuid, mitte DORA-t

Kui DORA mõõdik nihkub, selgitavad neli numbrit üksi harva, miks. Kasutage tsükliaja lahutust (teema 2.6), voo koormust (teema 2.4) ja voo jaotust (teema 2.3) DORA koondnumbrite all oleva diagnostilise kihina ning ärge kasutage DORA mõõdikut kunagi individuaalses tulemuslikkuse hindamises, mis on raamistiku kõige kahjulikum väärkasutus.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Täielik DORA raamistik, kõik neli mõõdikut paaritatud | Uurimustega valideeritud, paaritamise kaudu mängimiskindel, võimaldab õiglast meeskondadevahelist võrdlust | Vaikib tarnitava väärtuse liigist; vajab selle pildi jaoks kõrvale Flow Framework'i |
| DORA selle osa ainsa korraldava mõõdikukomplektina | Lihtne, enamikule inseneeriajuhtidele tuttav | Jätab väärtuse segu küsimuse täielikult märkamata, mis on selle raamatu põhjus DORA siin tahaplaanile panna |
| DORA koos Flow Framework'iga | Nii torujuhtme mehaanika kui väärtuse segu nähtavad | Nõuab ühe asemel kahe mõõdikusõnavara hooldamist |
| DORA rakendatud individuaaltasandil | Tundub mõnele juhile otse tegutsemiskõlblik | Lõhub raamistiku statistilise kehtivuse; tugev Goodharti seaduse oht |

Keskne pinge on **mehaaniline rangus versus ärilise loetavus**. DORA neli mõõdikut on täpselt määratletud ja uurimustega valideeritud, mis teeb need suurepäraseks torujuhtme tulemuslikkuse võrdlemiseks meeskondade vahel, kuid see sama täpsus on piiritletud kitsalt torujuhtme endaga ega ütle midagi selle kohta, kas seda läbib õige töö. Lahendage pinge, hoides DORA võrdluskihina torujuhtme tervise jaoks, mis on teema 2.10 õige koht selle raamatu ülesehituses, ning kasutades selle osa varasemaid Flow Framework'i teemasid ärile suunatud väärtuse segu küsimuse jaoks, selle asemel et sundida DORA-t vastama küsimusele, milleks seda kunagi ei kavandatud.

## Küsimused meeskonnaga arutamiseks

1. **Kas instrumenteerime kõiki nelja DORA mõõdikut torujuhtmest või on mõned neist enda teatatud hinnangud?** Objektiivsel uurimustega valideeritud mõõtmisel rajanev raamistik kaotab suure osa väärtusest hetkel, mil numbrist saab parim arvamus. Auditeerige iga mõõdiku tegelik andmeallikas (teema 1.5).

2. **Kas kõik meeskonnad, mida DORA mõõdikutega võrdleme, jagavad juurutuse, muudatuse ja rikke samu määratlusi?** Eri määratlustega meeskondade võrdlus pole tegelikult võrdlus ning võib anda ebaõiglaseid hinnanguid suhtelise tulemuslikkuse kohta.

3. **Kas keegi meie organisatsioonis on kasutanud DORA mõõdikut individuaalses tulemuslikkuse hindamises, ametlikult või mitteametlikult?** See on raamistiku kõige kahjulikum väärkasutus ja toimub sageli vaikselt. Küsige otse ja olge valmis ebamugavaks, kuid vajalikuks vastuseks.

4. **Kas meie DORA numbrid võiksid olla suurepärased, samal ajal kui voo jaotus (teema 2.3) on vaikselt nihkunud ümbertegemise poole või funktsioonidest eemale?** Just seda lünka DORA üksi ei näe. Tõmmake mõlemad numbrikomplektid koos ja kontrollige, kas need räägivad kooskõlalist lugu.

5. **Kui üks meie DORA mõõdik liigub, kas meil on voomõõdikute diagnostika selgitamaks, miks?** DORA number üksi ütleb, et midagi muutus, mitte mis. Kontrollige, kas teie meeskonnad suudavad küsimusele „miks täitmisaeg sel kuul kasvas" vastata andmetega või ainult spekulatsiooniga.

6. **Kuidas muutuksid meie neli DORA numbrit, kui püüaksime igaüht teadlikult mängida, ja kas me märkaksime?** Käige juurutussagedus, täitmisaeg, muudatuste ebaõnnestumise määr ja taastumisaeg ükshaaval läbi, mis on teema 1.2 põhidistsipliini praktiline rakendus sellele konkreetsele raamistikule.

## Sektori vaade

**Idufirma.** DORA kiirusemõõdikud tulevad tavaliselt loomulikult väikesele meeskonnale, kes juba sageli juurutab; raskem distsipliin on muudatuste ebaõnnestumise määra ja taastumisaja aus instrumenteerimine, mitte stabiilsuse eeldamine, sest midagi pole veel rängalt katki läinud. DORA paaritamine kasvõi mitteametliku voo elementide jaotusega (teema 2.2) varakult väldib vale tarne tervise tunde tekkimist ainuüksi torujuhtme kiiruse ümber.

**Väikeettevõte.** Enamik tänapäevaseid CI/CD ja versioonihaldusplatvorme eksportib juurutussageduse ja täitmisaja andmed minimaalse seadistusega; juurutuste sidumine intsidentidega muudatuste ebaõnnestumise määra jaoks vajab tavaliselt rohkem käsitööd. Alustage kahest kiirusemõõdikust ja lisage stabiilsuse jälgimine kohe, kui on olemas mitteametlik intsidentide logi, millega siduda.

**Suurettevõte.** DORA suurim allesjäänud väärtus selles mahus on õiglane järjepidev meeskondadevaheline võrdlus platvormiinvesteeringute otsusteks. Ühtlustage määratlused organisatsiooniüleselt (teema 1.4), automatiseerige instrumenteerimine tsentraalselt ja paaritage iga DORA aruanne voo jaotuse vaatega, et juhtkond näeks nii torujuhtme kiirust kui väärtuse segu koos, mitte üht teiseta.

**Valitsus.** DORA mõõdikud annavad moderniseerimisprogrammile endiselt kaitstava uurimustel põhineva viisi näidata tarne mehaanika paranemist järelevalveorganitele. Esitage kõik neli mõõdikut koos, mitte kunagi valides välja meelitavat poolt, ja paaritage need voo jaotusega, et aruanne vastaks ka raskemale ja olulisemale küsimusele, mida kiirem torujuhe tegelikult tarnib.

## Näited

**Ettevõte.** Suure telekommunikatsioonifirma platvormi moderniseerimisprogramm instrumenteeris kõik neli DORA mõõdikut järjepidevalt neljakümnes tootemeeskonnas ja näitas kaheksateistkümne kuuga tõelist liikumist madala tulemuslikkuse klassist kõrge tulemuslikkuse klassi, juurutussagedus umbes kümnekordistus, täitmisaeg langes nädalatelt päevadele, muudatuste ebaõnnestumise määr püsis. Esitlust vaadanud nõukogu liige küsis küsimuse, millele DORA numbrid üksi vastata ei osanud: kui suur osa sellest kiiremast tarnest oli uus kliendiväärtus ja kui suur ümbertegemine. Inseneriorganisatsioonil polnud vastust, kuni võttis järgmises kvartalis kasutusele voo elementide liigitamise, mis näitas, et funktsioonitöö osakaal kogu väljundis oli tegelikult langenud, isegi kui DORA kiirusenumbrid paranesid, leid, mis kujundas ümber programmi järgmise aasta prioriteedid.

**Valitsus.** Osariigivalitsuse IT moderniseerimisbüroo võttis DORA mõõdikud lepingutingimuseks, et võrrelda mitme konkureeriva tarnija meeskonna tarnevõimekust, mis on raamistiku võrreldavuse tõhus kasutus. Ühe tarnija suur juurutussagedus korreleerus, kui sellega koos nõuti muudatuste ebaõnnestumise määra, rikete määraga, mis oli ligi kolm korda kõrgem kui teistel, teave, mis informeeris otse büroo lepingu pikendamise otsust. Büroo lisas hiljem samadesse lepingutesse voo jaotuse nõude, kui avastas, et parimate DORA numbritega tarnija oli ka see, kes kulutas väikseima osa võimsusest lepingus konkreetselt nõutud turbe parandamise tööle.

## Ärianalüüs: motivatsioonid, ROI ja TCO

DORA hästi omaksvõtu tasuvus selle õiges ulatuses on kaitstav tõenditel põhinev vastus küsimusele „kas meie tarnetorujuhe muutub kiiremaks ja ohutumaks", mis jääb inseneerias üheks paremini kindlalt vastatavaks küsimuseks. See vastus põhjendab platvormi ja tööriistade investeeringuid päris numbritega ning laseb juhtkonnal võrrelda konkureerivaid investeeringuid õiglasel järjepideval alusel, täpselt nagu alati.

Omamise kogukulu on lõimimistöö juurutuse sündmuste sidumiseks intsidendikirjetega muudatuste ebaõnnestumise määra ja taastumisaja jaoks, mis pole tühine suures heterogeenses tööriistamaastikus. DORA paaritamise lisakulu selle osa varasemate Flow Framework'i teemadega on võrdlemisi väike, sest voo elementide liigitamine on olemasolevale tööle laotud aruandluskokkulepe, mitte paralleelne mõõtesüsteem, ning tasuvus, just selle väärtuse segu pimeala püüdmine, mida ülaltoodud telekommunikatsiooni näide illustreerib, on seda tagasihoidlikku lisainvesteeringut väärt.

## Antimustrid ja lõksud

- **DORA käsitlemine kogu tarne tervise pildina:** mängimisvektor, mille vastu selle teema paigutus on mõeldud. Organisatsioon võib esitada tõeliselt suurepäraseid DORA numbreid, kiired sagedased stabiilsed juurutused, samal ajal kui tegelikult tarnitav väärtus on vaikselt nihkunud ümbertegemise poole või funktsioonidest eemale, ja DORA neli mõõdikut üksi ei paljasta seda nihet kunagi, sest neid pole kunagi selle mõõtmiseks kavandatud. Kaitsemeede on paaritada iga DORA aruanne voo jaotusega (teema 2.3), et kiire stabiilne torujuhe, mis tarnib vale töösegu, oleks nähtav, mitte peetud ehtsaks tarne terviseks.
- **Ainult DORA kiiruse poole esitamine:** nurjab raamistiku keskse leiu, et kiirus ja stabiilsus liiguvad kõrgete sooritajate puhul koos.
- **DORA mõõdikute kasutamine individuaalsetes tulemuslikkuse hindamistes:** lõhub raamistiku statistilise kehtivuse ja kutsub tugevat mängimist.
- **Ebajärjekindlate määratlustega meeskondade võrdlemine:** annab võrdlusi, mis näevad õiglased välja, kuid pole.
- **Enda teatatud DORA numbrid torujuhtmest instrumenteeritute asemel:** toob sisse just selle kallutatuse, mille kõrvaldamiseks raamistik kavandati.
- **DORA käsitlemine diagnostilisena, mitte kokkuvõttena:** jätab meeskonna võimetuks selgitama, miks number liikus, ilma selle all oleva voomõõdikute kihita.

## Küpsusmudel

- **Tase 1, algatamine:** DORA mõõdikud, kui neid üldse jälgitakse, on enda teatatud, ebajärjekindlalt määratletud ja neid ei paaritata kunagi vooandmetega.
- **Tase 2, arendamine:** Mõned meeskonnad instrumenteerivad DORA-t torujuhtmest, kuid määratlused erinevad ja võrdluseks pole voo jaotuse vastet.
- **Tase 3, standardimine:** Kõik neli DORA mõõdikut on järjepidevalt torujuhtme ja intsidentide andmetest instrumenteeritud ühiste määratlustega ning neid näidatakse rutiinselt voo jaotuse kõrval.
- **Tase 4, haldamine:** DORA ja voomõõdikuid vaadatakse organisatsiooni igal tasandil standardse paarina koos üle ning DORA-t ei kasutata kunagi individuaalseks hindamiseks.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata konkreetseid juhtumeid, kus voo jaotus tabas väärtuse segu probleemi, mille suurepärased DORA numbrid üksi olid varjanud, ning kasutab mõlemat raamistikku teadlikult erinevate küsimuste jaoks, millele kumbki vastab.

## Arutelu ideed

1. Kuhu paigutavad meie neli DORA mõõdikut meid praegu ausalt tulemuslikkuse klasside spektril?
2. Kas meie DORA numbrid võiksid näida suurepärased, samal ajal kui voo jaotus on vaikselt nihkunud? Kas oleme kunagi kontrollinud?
3. Kas keegi on kunagi kasutanud DORA numbrit üksikisiku hindamiseks, kasvõi mitteametlikult?
4. Kui konkurent avaldaks oma DORA numbrid, kas meie omad võrdleksid soodsalt ja kas see võrdlus ütleks tegelikult, kes tarnib rohkem päris väärtust?

## Peamised järeldused

- DORA neli mõõdikut, **juurutussagedus, täitmisaeg, muudatuste ebaõnnestumise määr ja taastumisaeg**, paaritavad kujunduslikult kiiruse stabiilsusega ja on endiselt tõeliselt uurimustega valideeritud.
- See raamat paigutab DORA **selle osa lõppu**, sest see mõõdab torujuhet, mitte seda läbivat väärtust; paaritage see täielikuma pildi saamiseks voo jaotusega (teema 2.3).
- Teema keskne mängimisvektor on **suurepäraste DORA numbrite pidamine täielikuks tarne terviseks**; kaitsemeede on esitada DORA alati koos voo jaotusega.
- **Ärge kunagi kasutage DORA mõõdikuid individuaalsetes tulemuslikkuse hindamistes**; raamistiku kehtivus sõltub süsteemi, mitte üksikisiku tasandi mõõtmisest.
- Kasutage **voomõõdikuid diagnostilise kihina** DORA koondnumbrite all, kui üks neist liigub.

## Viited ja lisalugemine

- Forsgren, Nicole, Jez Humble ja Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr ja George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois ja John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
