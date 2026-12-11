# 2.1 Flow Framework

## Pregled i motivacija

**Flow Framework** je upravljački i strukturni model koji je stvorio Mik Kersten i objavio u svojoj knjizi *Project to Product* 2018. Postoji da odgovori na pitanje na koje čiste metrike cjevovoda ne mogu: ne samo koliko brzo i koliko sigurno kod putuje od commita do produkcije, nego kakva se vrijednost uopće kreće cjevovodom i odražava li ta mješavina stvarnu strategiju poslovanja. Okvir tretira softversku isporuku kao **[tok vrijednosti](https://en.wikipedia.org/wiki/Value_stream)**, sveobuhvatni slijed aktivnosti koji pretvara ideju u vrijednost koju kupac prima, posuđujući izravno iz tradicije mapiranja toka vrijednosti lean proizvodnje.

Ova knjiga koristi Flow Framework kao organizacijsku strukturu 2. dijela. Tema 2.2 uvodi njegove četiri stavke toka, teme 2.3 i 2.4 uvode njegovih pet metrika toka, tema 2.8 prati te metrike do njihova podrijetla u klasičnom Lean mapiranju toka vrijednosti, a tema 2.10 pokriva DORA metrike kao uži, na cjevovod usmjeren referentni okvir kojim ovaj dio više ne vodi. To je namjeran izbor, a ne odbacivanje istraživanja DORA-e. DORA mjeri propusnost i stabilnost sustava s istinskom statističkom strogošću, ali šuti o pitanju koje poslovnog vođu najviše zanima: s obzirom na sve što je inženjerska organizacija isporučila ovaj kvartal, koliko je toga bila nova vrijednost za kupce, a koliko je tiho potrošeno na popravak grešaka, upravljanje rizikom ili otplatu duga. Flow Framework postoji upravo da tu mješavinu učini vidljivom.

Za velike timove ta razlika nije akademska. Platformska organizacija koja vodi desetke tokova vrijednosti može imati izvrsne DORA brojeve, brza, česta, stabilna postavljanja, dok se njezin stvarni produktni izlaz tiho pomaknuo prema gotovo čistom održavanju, obrazac nevidljiv nadzornoj ploči koja mjeri samo mehaniku cjevovoda. Poduzeća i vladine organizacije, koje moraju opravdati inženjersko ulaganje dionicima koji misle poslovnim, a ne cjevovodnim terminima, trebaju rječnik koji povezuje aktivnost isporuke sa strateškom namjerom. To je ono što ovaj okvir pruža.

## Ključna načela

- **Tok vrijednosti je jedinica mjerenja, a ne tim ili cjevovod.** Proteže se od potrebe kupca ili poslovanja do isporučenog ishoda, prelazeći koje god granice timova rad zapravo prelazi.
- **Stavke toka čine "što" vidljivim, a ne samo "koliko brzo".** Četiri kategorije iz teme 2.2, značajke, greške, rizici i dug, pretvaraju implicitnu odluku o prioritetima u izričitu, mjerljivu.
- **Raspodjela kapaciteta među stavkama toka je igra s nultom sumom.** Više kapaciteta potrošenog na jednu vrstu stavke je manje kapaciteta dostupnog drugima; okvir taj kompromis čini vidljivim umjesto da ga ostavi implicitnim.
- **Pet metrika toka odgovara na poslovna pitanja, a ne samo inženjerska.** Dizajnirane su da se predstave netehničkom dioniku, a ne zadrže unutar inženjerskog tima.
- **Upravljanje tokom vrijednosti treba biti kontinuirano, a ne jednokratna vježba mapiranja.** Statične mape toka vrijednosti zastarijevaju; okvir je izgrađen da se instrumentira iz alata koje timovi već koriste.

## Preporuke

### Mapirajte svoj tok vrijednosti prije instrumentiranja bilo čega

Prije usvajanja bilo koje metrike toka prođite stvarni put koji komad posla prolazi od utvrđene poslovne potrebe do kupca koji prima vrijednost, imenujući svaku fazu i svaku predaju među timovima. To je klasična vježba [mapiranja toka vrijednosti](https://en.wikipedia.org/wiki/Value_stream_mapping), prilagođena iz lean proizvodnje, a preskakanje je najčešći razlog zašto usvajanje Flow Frameworka proizvodi brojeve kojima nitko ne vjeruje: metrike izračunate prema neispitanom, neformalno shvaćenom procesu rijetko odgovaraju onome što se zaista događa.

### Povežite metrike toka s alatima koje vaši timovi već koriste

Flow Framework izgrađen je za kontinuirano, automatizirano upravljanje tokom vrijednosti, a ne povremenu ručnu vježbu mapiranja. Integrirajte praćenje stavki toka izravno u alate kroz koje rad već teče, Jira, Azure DevOps, GitHub, umjesto izgradnje paralelnog sustava praćenja koji timovi moraju ručno ažurirati. Stanje stavke toka treba se ažurirati samo kako se temeljni tiket ili pull request kreće, ista disciplina instrumentacije-umjesto-samoprijave koju tema 1.5 preporučuje za svaku metriku u ovoj knjizi.

### Predstavite raspodjelu toka izravno poslovnim dionicima, a ne samo inženjerskom vodstvu

Najveća propuštena prilika s ovim okvirom je tretiranje kao internog inženjerskog alata. Raspodjela toka, udio posla koji ide na značajke naspram grešaka, rizika i duga (tema 2.3), posebno je dizajnirana da bude razgovor koji vodite s vodstvom proizvoda i poslovanja, jer implicitnu odluku o prioritetima, koliko kapaciteta ide na novu vrijednost naspram održavanja svjetla upaljenima, čini izričitom i predmetom pregovora umjesto pretpostavljenom.

### Tretirajte četiri stavke toka kao pravu taksonomiju, a ne formalnost

Zahtijevajte da se svaka jedinica posla klasificira u točno jednu od četiri vrste stavki toka pri unosu, a ne retroaktivno. Klasifikacija primijenjena naknadno ili labavo jer je "u osnovi značajka" nagriza svu vrijednost taksonomije, jer je cijela svrha iskren, dosljedan zapis o tome kamo je kapacitet zaista otišao.

### Preispitajte mapu toka vrijednosti kad se organizacija promijeni, a ne po fiksnom rasporedu

Mapa toka vrijednosti zastarijeva čim se granice timova, alati ili sam proizvod značajno promijene, a ne prema nekom proizvoljnom godišnjem ritmu. Reorganizaciju, veliku migraciju alata ili značajan zaokret proizvoda tretirajte kao okidač za ponovno prolaženje toka vrijednosti, jer metrika toka izračunata prema zastarjeloj mapi tiho mjeri pogrešnu stvar.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Samo metrike cjevovoda (DORA, tema 2.10) | Jednostavne, dobro potvrđene, jeftine za instrumentiranje iz postojećih CI/CD podataka | Šute o tome kakva se vrijednost isporučuje |
| Puno usvajanje Flow Frameworka | Povezuje isporuku s poslovnom strategijom; čini mješavinu vrijednosti vidljivom i predmetom pregovora | Traži iskrenu mapu toka vrijednosti i dosljednu disciplinu klasifikacije stavki toka |
| Statično, jednokratno mapiranje toka vrijednosti | Jeftino, brzo za provesti kao radionicu | Brzo zastarijeva; proizvodi snimak, a ne živu metriku |
| Kontinuirano, alatima integrirano upravljanje tokom vrijednosti | Živi, uvijek ažurni podaci; skalira kroz mnogo tokova vrijednosti | Traži stvaran rad na integraciji alata unaprijed |

Središnja napetost je **poslovna čitljivost naspram truda instrumentacije**. Metrike cjevovoda su jeftine jer cjevovod već proizvodi podatke; metrike toka vrijednosti traže iskrenu mapu cijelog procesa i disciplinirane navike klasifikacije pri unosu koje metrike cjevovoda nikad nisu tražile. Riješite napetost započinjući s jednim tokom vrijednosti, a ne cijelom organizacijom odjednom, mapirajući ga ispravno i tek zatim integrirajući praćenje stavki toka u postojeće alate, umjesto pokušaja uvođenja big-bang u svim timovima istovremeno.

## Pitanja za raspravu s timom

1. **Možemo li sada nacrtati točnu mapu toka vrijednosti za naš najvažniji proizvod ili bismo pogađali nekoliko predaja?** Većina organizacija nikad nije zapravo prošla taj put od početka do kraja. Pokušajte vježbu iskreno i zabilježite svako mjesto na kojem se grupa ne slaže oko onoga što se zaista događa, jer je to neslaganje samo po sebi dijagnostičko.

2. **Kad bismo sve što je naš tim isporučio prošli kvartal klasificirali u značajke, greške, rizik i dug, bi li rezultat iznenadio vodstvo proizvoda?** Većina timova nikad nije napravila tu podjelu izričitom, a odgovor često otkriva teret održavanja ili problem duga koji je prije bio nevidljiv u jednostavnom brojanju "isporučenih story pointa".

3. **Imamo li pravi, alatima integrirani način praćenja stavki toka ili bi to zahtijevalo da netko ručno klasificira i ponovno klasificira posao?** Ručni sustav brzo propada pod stvarnim opterećenjem; alatima integrirani ne. Iskreno procijenite koji ste zaista spremni održavati.

4. **Kad se naša mapa toka vrijednosti zadnji put promijenila i jesmo li ažurirali svoje metrike da to odražavaju?** Reorganizacije i migracije alata tiho poništavaju mapu toka vrijednosti, a malo organizacija se sjeti vratiti se na nju kad se to dogodi.

5. **Predstavljaju li se naše metrike toka ikad izravno poslovnim ili produktnim dionicima ili ostaju unutar inženjerstva?** Najveća prednost okvira nad metrikama samo cjevovoda upravo je taj razgovor, a njegovo preskakanje gubi većinu vrijednosti okvira.

6. **Što bi trebalo da netko igra našu klasifikaciju stavki toka bez da na papiru učini ništa nepošteno?** Prođite kako bi tim pod pritiskom isporuke mogao tiho preimenovati rad na dugu ili riziku u značajke da izgleda produktivnije i raspravite biste li to trenutno primijetili.

## Pogled po sektorima

**Startup.** Puna mapa toka vrijednosti obično je pretjerana za tim od pet ljudi gdje svi već znaju cijeli proces napamet. Korisna navika na ovoj razini je jednostavno izgovaranje četiri vrste stavki toka naglas u razgovorima o planiranju, da rad na dugu i riziku tiho ne nestane iz vida čim se nazire rok za značajku.

**Malo poduzeće.** Usvojite klasifikaciju stavki toka unutar bilo kojeg laganog alata za praćenje koji već koristite, označen stupac ili prilagođeno polje, umjesto bilo kojeg posvećenog proizvoda za upravljanje tokom vrijednosti. Disciplina dosljedne klasifikacije važnija je od sofisticiranosti alata iza nje.

**Veliko poduzeće.** Ovdje okvir zarađuje svoje mjesto, jer velika organizacija koja vodi desetke tokova vrijednosti kroz mnoge linije proizvoda nema drugog pouzdanog načina da na jednom mjestu vidi kako se inženjerski kapacitet zaista raspoređuje na značajke, greške, rizik i dug. Uložite u integraciju alata; ručna alternativa ne preživljava susret sa stvarnim mjerilom.

**Vlada.** Raspodjela toka daje javnosektorskoj inženjerskoj organizaciji obranjiv, poslovno čitljiv odgovor na "zašto se ne isporučuje više nove funkcionalnosti", kad je iskren odgovor rastući udio kapaciteta koji ide na sigurnosnu sanaciju ili naslijeđeni dug. Činjenje tog kompromisa vidljivim i izričitim, umjesto tihog upijanja pritiska, često je najkorisnija pojedinačna stvar koju ovaj okvir nudi vladinom tehnološkom vođi.

## Primjeri

**Veliko poduzeće.** Organizacija platforme za zahtjeve velikog osiguravatelja vjerovala je da prvenstveno isporučuje nove značajke, na temelju svojih izvješća o brzini sprinta. Prva vježba mapiranja toka vrijednosti i klasifikacije stavki toka otkrila je da rad na dugu i riziku, većinom nedokumentirani tehnički dug iz desetljeće starog temeljnog sustava, zapravo troši blizu polovice ukupnog inženjerskog kapaciteta, činjenicu koju nijedno prethodno izvještavanje nije otkrilo jer je taj rad uvijek bio sažet u generičke "inženjerske zadatke". Predstavljanje te podjele izvršnom odboru osiguralo je namjenski proračun za smanjenje duga prvi put u povijesti platforme, umjesto da se rad na dugu i dalje tiho natječe sa svakim zahtjevom za značajku.

**Vlada.** Divizija digitalnih usluga nacionalne porezne uprave koristila je mapiranje toka vrijednosti da dijagnosticira zašto je vodeća značajka okrenuta građanima bila "u tijeku" više od godinu dana unatoč stalnom završavanju sprintova. Mapa je otkrila da tok vrijednosti zapravo obuhvaća pet zasebnih timova s tri predaje koje organizacijska shema ne odražava, a klasifikacija stavki toka pokazala je da je stvarno inženjersko vrijeme značajke mali dio njezinog ukupnog vremena toka, ostatak potrošen na kašnjenja predaje među timovima koja metrike nijednog pojedinog tima nisu mogle vidjeti. Divizija se restrukturirala oko toka vrijednosti, a ne organizacijske sheme, za tu specifičnu liniju proizvoda, znatno skraćujući vrijeme toka unutar dva kvartala.

## Poslovni argument: motivi, ROI i TCO

Povrat usvajanja Flow Frameworka je obranjiv, poslovno čitljiv odgovor na pitanje na koje metrike cjevovoda ne mogu odgovoriti: raspodjeljuje li se inženjerski kapacitet onako kako vodstvo vjeruje. Gornji primjer osiguravatelja, otkrivanje blizu polovice kapaciteta koji ide na prije nevidljiv rad na dugu, čest je obrazac kad organizacija iskreno klasificira svoj rad, a ta vidljivost rutinski otključava ulaganje koje nejasan zahtjev "trebamo više vremena za tehnički dug" nikad ne bi mogao.

Ukupni trošak vlasništva koncentriran je na dva mjesta: početnu vježbu mapiranja toka vrijednosti, koja traži stvarno vrijeme facilitacije da se obavi iskreno, i integraciju alata potrebnu da podaci o stavkama toka ostanu ažurni bez ručnog održavanja. Oba troška su jednokratna ili niskog održavanja kad se dobro urade, što okvir čini znatno jeftinijim za održavanje nego za usvajanje.

## Anti-obrasci i zamke

- **Tretiranje mapiranja toka vrijednosti kao jednokratne radionice koja se nikad ne preispituje:** mapa zastarijeva čim se organizacija promijeni, a metrika izračunata prema zastarjeloj mapi mjeri pogrešnu stvar.
- **Izgradnja paralelnog, ručno održavanog sustava praćenja stavki toka:** brzo propada pod stvarnim opterećenjem; integrirajte umjesto toga u postojeće alate.
- **Klasifikacija stavki toka retroaktivno umjesto pri unosu:** vektor igranja u središtu ove teme. Pod pritiskom isporuke, tim može tiho naknadno preimenovati rad na dugu ili riziku u značajke da izgleda produktivnije dionicima koji vide samo grafikon raspodjele toka, bez da itko ikad donese izričitu, vidljivu odluku da to učini. Zaštitna ograda je zahtijevati klasifikaciju pri unosu, prije nego se ishod zna, i povremeno revidirati uzorak klasificiranih stavki prema onome što je temeljna promjena zaista učinila, ista disciplina revizije koju tema 1.2 traži za svaku metriku u ovoj knjizi.
- **Držanje metrika toka samo unutar inženjerstva:** gubi glavnu prednost okvira, zajednički rječnik s poslovnim dionicima.
- **Mapiranje organizacijske sheme umjesto stvarnog toka vrijednosti:** skriva međutimske predaje koje su često najveći izvor kašnjenja.
- **Usvajanje okvira u cijeloj organizaciji prije potvrde na jednom toku vrijednosti:** riskira veliko ulaganje u metrike kojima nitko ne vjeruje jer se temeljna mapa nikad nije potvrdila točnom.

## Model zrelosti

- **Razina 1, Pokretanje:** Ne postoji mapa toka vrijednosti; rad se prati kao generički tiketi bez klasifikacije stavki toka.
- **Razina 2, Razvoj:** Jedan tok vrijednosti je mapiran, a stavke toka klasificiraju se neformalno, ali je praćenje ručno i nedosljedno primijenjeno.
- **Razina 3, Standardizacija:** Klasifikacija stavki toka integrirana je u postojeće alate i dosljedno se primjenjuje pri unosu kroz glavne tokove vrijednosti.
- **Razina 4, Upravljanje:** Raspodjela toka redovito se pregledava s poslovnim dionicima, a mape toka vrijednosti aktivno se održavaju ažurnima kako se organizacija mijenja.
- **Razina 5, Orkestracija:** Organizacija namjerno raspoređuje inženjersko ulaganje kroz tokove vrijednosti koristeći podatke o toku i može pokazati specifične strateške odluke, proračun za smanjenje duga, restrukturiranje tima, donesene jer je okvir učinio prije nevidljiv kompromis vidljivim.

## Ideje za raspravu

1. Možemo li danas nacrtati točnu mapu toka vrijednosti za naš vodeći proizvod, bez pogađanja?
2. Koji bi postotak kapaciteta prošlog kvartala iskrena klasifikacija stavki toka otkrila da je otišao na dug i rizik, naspram značajki?
3. Dopiru li naše metrike toka trenutno do poslovnih dionika ili ostaju unutar inženjerstva?
4. Koja je najveća međutimska predaja u našem toku vrijednosti koju naša organizacijska shema ne odražava?

## Ključni zaključci

- **Flow Framework**, iz knjige *Project to Product* Mika Kerstena, mjeri kakva se vrijednost kreće cjevovodom isporuke, a ne samo koliko brzo sam cjevovod radi.
- **Tok vrijednosti**, a ne tim ili cjevovod, jedinica je mjerenja okvira, a iskreno mapiranje dolazi prije instrumentiranja bilo čega.
- **Klasifikacija stavki toka pri unosu, a ne naknadno**, zaštitna je ograda protiv središnjeg vektora igranja ove teme: tihog preimenovanja rada na dugu ili riziku u značajke da se izgleda produktivnije.
- **Povežite metrike toka s postojećim alatima**, Jira, Azure DevOps, GitHub, umjesto paralelnog ručnog sustava praćenja koji neće preživjeti stvarno opterećenje.
- Predstavite podatke o toku **izravno poslovnim dionicima**; taj razgovor, a ne interna inženjerska nadzorna ploča, glavna je prednost okvira nad metrikama samo cjevovoda.

## Reference i dodatna literatura

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
