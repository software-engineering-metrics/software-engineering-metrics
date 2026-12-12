# Metrike programskega inženirstva

Praktična knjiga o dobrem merjenju **programskega inženirstva**: kako izbrati
metrike, ki odražajo prave izide namesto dejavnosti, okviri, na katerih knjiga
gradi (okvir Flow, okvir SPACE, teorija čakalnih vrst in metrike DORA),
družine metrik, ki štejejo, in kako voditi program metrik, ki ekipo izboljšuje,
namesto da jo nadzoruje.

Knjiga zajema dostavo in tok, izkušnjo razvijalcev, kodo in kakovost, produktne
in poslovne izide, zanesljivost in varnost ter to, kako generativna UI
preoblikuje, kaj te številke pomenijo.

- **[Kaj so metrike programskega inženirstva?](uvodni-deli/what-are-software-engineering-metrics.md):** začnite tukaj
- **[Uvod](uvodni-deli/introduction.md):** kaj je ta knjiga in kako jo brati
- **[Kazalo](uvodni-deli/table-of-contents.md):** celoten seznam tem

## Kako brati to knjigo

Deli so cela števila, teme decimalke. Tema **N.0** uvede vsak del; **N.1, N.2, …**
so njegove teme. Del 9 zbira priloge (slovar pojmov, referenco formul,
kontrolne sezname, predloge, samooceno zrelosti, vire in stvarno kazalo). Vsaka
tema o družini metrik navaja načela, priporočila, kompromise, pogled po
sektorjih, primere (veliko podjetje in javna uprava), poslovno utemeljitev
(ROI/TCO), protivzorce, model zrelosti, vprašanja za razpravo in vire ter
poimenuje, kako se metrika izigra in katero varovalo to ujame. Sprejemajte
postopoma, brez velikega poka.

## Kazalo

### Del 1: Temelji merjenja
- [1.0 Uvod](teme/01-00-uvod-v-del-1-temelji-merjenja.md)
- [1.1 Zakaj meriti programsko inženirstvo](teme/01-01-zakaj-meriti-programsko-inzenirstvo.md)
- [1.2 Goodhartov zakon in psihologija metrik](teme/01-02-goodhartov-zakon-in-psihologija-metrik.md)
- [1.3 Izidi pred izložki: izbira, kaj meriti](teme/01-03-izidi-pred-izlozki-kaj-meriti.md)
- [1.4 Upravljanje in lastništvo metrik](teme/01-04-upravljanje-in-lastnistvo-metrik.md)
- [1.5 Viri podatkov in instrumentacija](teme/01-05-viri-podatkov-in-instrumentacija.md)
- [1.6 Statistična pismenost za inženirske metrike](teme/01-06-statisticna-pismenost-za-inzenirske-metrike.md)

### Del 2: Metrike toka
- [2.0 Uvod](teme/02-00-uvod-v-del-2-metrike-toka.md)
- [2.1 Okvir Flow](teme/02-01-okvir-flow.md)
- [2.2 Elementi toka: funkcije, napake, tveganja in dolg](teme/02-02-elementi-toka-funkcije-napake-tveganja-dolg.md)
- [2.3 Hitrost toka in porazdelitev toka](teme/02-03-hitrost-toka-in-porazdelitev-toka.md)
- [2.4 Čas toka in obremenitev toka](teme/02-04-cas-toka-in-obremenitev-toka.md)
- [2.5 Učinkovitost toka in delo v teku](teme/02-05-ucinkovitost-toka-in-delo-v-teku.md)
- [2.6 Cycle time in njegove sestavine](teme/02-06-cycle-time-in-njegove-sestavine.md)
- [2.7 Teorija čakalnih vrst](teme/02-07-teorija-cakalnih-vrst.md)
- [2.8 Metrike vitkega toka vrednosti](teme/02-08-metrike-vitkega-toka-vrednosti.md)
- [2.9 Metrike pull requestov in pregledov kode](teme/02-09-metrike-pull-requestov-in-pregledov-kode.md)
- [2.10 Okvir metrik DORA](teme/02-10-okvir-metrik-dora.md)

### Del 3: Izkušnja razvijalcev in okvir SPACE
- [3.0 Uvod](teme/03-00-uvod-v-del-3-izkusnja-razvijalcev-in-space.md)
- [3.1 Okvir SPACE](teme/03-01-okvir-space.md)
- [3.2 Metrike zadovoljstva in dobrega počutja](teme/03-02-metrike-zadovoljstva-in-dobrega-pocutja.md)
- [3.3 Metrike uspešnosti in nadomestni kazalniki izidov](teme/03-03-metrike-uspesnosti-in-nadomestki-izidov.md)
- [3.4 Metrike dejavnosti in njihove meje](teme/03-04-metrike-dejavnosti-in-njihove-meje.md)
- [3.5 Metrike komunikacije in sodelovanja](teme/03-05-metrike-komunikacije-in-sodelovanja.md)
- [3.6 Učinkovitost in tok: poglobljeno delo in prekinitve](teme/03-06-ucinkovitost-in-tok-poglobljeno-delo-in-prekinitve.md)
- [3.7 Ankete o izkušnji razvijalcev in metrike DevEx](teme/03-07-ankete-o-izkusnji-razvijalcev-in-metrike-devex.md)

### Del 4: Metrike kode in kakovosti
- [4.0 Uvod](teme/04-00-uvod-v-del-4-metrike-kode-in-kakovosti.md)
- [4.1 Metrike zapletenosti kode](teme/04-01-metrike-zapletenosti-kode.md)
- [4.2 Pokritost s testi in učinkovitost testov](teme/04-02-pokritost-s-testi-in-ucinkovitost-testov.md)
- [4.3 Spreminjanje kode in analiza vročih točk](teme/04-03-spreminjanje-kode-in-analiza-vrocih-tock.md)
- [4.4 Statična analiza in metrike smradov kode](teme/04-04-staticna-analiza-in-metrike-smradov-kode.md)
- [4.5 Merjenje tehničnega dolga](teme/04-05-merjenje-tehnicnega-dolga.md)
- [4.6 Metrike dokumentacije in znanja](teme/04-06-metrike-dokumentacije-in-znanja.md)

### Del 5: Produktne in poslovne metrike
- [5.0 Uvod](teme/05-00-uvod-v-del-5-produktne-in-poslovne-metrike.md)
- [5.1 Stopnja ubežnih napak in uhajanje kakovosti](teme/05-01-stopnja-ubeznih-napak-in-uhajanje-kakovosti.md)
- [5.2 Metrike prevzema in uporabe funkcij](teme/05-02-metrike-prevzema-in-uporabe-funkcij.md)
- [5.3 Metrike izidov za stranke in podjetje](teme/05-03-metrike-izidov-za-stranke-in-podjetje.md)
- [5.4 Stroški in ekonomika inženiringa na enoto](teme/05-04-stroski-in-ekonomika-inzeniringa-na-enoto.md)
- [5.5 Donos naložbe za inženirske pobude](teme/05-05-donos-nalozbe-za-inzenirske-pobude.md)

### Del 6: Metrike zanesljivosti, delovanja in varnosti
- [6.0 Uvod](teme/06-00-uvod-v-del-6-metrike-zanesljivosti-delovanja-in-varnosti.md)
- [6.1 Kazalniki in cilji ravni storitve ter proračuni napak](teme/06-01-kazalniki-in-cilji-ravni-storitve-ter-proracuni-napak.md)
- [6.2 Metrike incidentov: zaznavanje, odziv in okrevanje](teme/06-02-metrike-incidentov-zaznavanje-odziv-in-okrevanje.md)
- [6.3 Metrike dežurstva, zmogljivosti in operativne obremenitve](teme/06-03-metrike-dezurstva-zmogljivosti-in-operativne-obremenitve.md)
- [6.4 Metrike upravljanja varnosti in ranljivosti](teme/06-04-metrike-upravljanja-varnosti-in-ranljivosti.md)

### Del 7: Metrike v dobi UI
- [7.0 Uvod](teme/07-00-uvod-v-del-7-metrike-v-dobi-ui.md)
- [7.1 Premik paradigme generativne UI](teme/07-01-premik-paradigme-generativne-ui.md)
- [7.2 Merjenje razvoja programja ob pomoči UI](teme/07-02-merjenje-razvoja-programja-ob-pomoci-ui.md)
- [7.3 Tveganja napihovanja metrik in redčenja kakovosti](teme/07-03-tveganja-napihovanja-metrik-in-redcenja-kakovosti.md)
- [7.4 Telemetrija izidov kot nova severnica](teme/07-04-telemetrija-izidov-kot-nova-severnica.md)

### Del 8: Gradnja programa metrik
- [8.0 Uvod](teme/08-00-uvod-v-del-8-gradnja-programa-metrik.md)
- [8.1 Zasnova nadzorne plošče inženirskih metrik](teme/08-01-zasnova-nadzorne-plosce-inzenirskih-metrik.md)
- [8.2 Pokrajina orodij: graditi ali kupiti](teme/08-02-pokrajina-orodij-graditi-ali-kupiti.md)
- [8.3 Uvajanje metrik brez vzbujanja strahu](teme/08-03-uvajanje-metrik-brez-vzbujanja-strahu.md)
- [8.4 Model zrelosti programov inženirskih metrik](teme/08-04-model-zrelosti-programov-inzenirskih-metrik.md)
- [8.5 Časovnica postopnega sprejemanja](teme/08-05-casovnica-postopnega-sprejemanja.md)

### Del 9: Priloge
- [9.0 Priloge](teme/09-00-priloge.md)
- [9.1 Slovar pojmov](teme/09-01-slovar-pojmov.md)
- [9.2 Referenca definicij in formul metrik](teme/09-02-referenca-definicij-in-formul-metrik.md)
- [9.3 Kontrolni seznami](teme/09-03-kontrolni-seznami.md)
- [9.4 Predloge](teme/09-04-predloge.md)
- [9.5 Samoocena zrelosti](teme/09-05-samoocena-zrelosti.md)
- [9.6 Viri in nadaljnje branje](teme/09-06-viri-in-nadaljnje-branje.md)
- [9.7 Stvarno kazalo](teme/09-07-stvarno-kazalo.md)

## Presečne teme

[Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law) velja za
vsako temo: mera, ki postane cilj, preneha biti dobra mera, zato vsaka družina
metrik tu prihaja s pripetim vzvodom izigravanja in varovalom. Ves čas imajo
izidi večjo težo od izložka in dejavnosti. Obveznosti poročanja javne uprave in
velikih podjetij so obravnavane kot vhod v zasnovo, ne kot naknadna misel,
premik k generativni UI pa kot razlog za ponovni premislek o pomenu teh metrik,
ne le kot nov stolpec na nadzorni plošči.

## Onkraj tem

- **[Primeri](primeri/index.md):** majhni, konkretni primeri zamisli knjige v rabi.
- **[O tem projektu](projekt/index.md):** kako je knjiga zgrajena, preverjena in objavljena.
- **[Prispevanje](prispevanje/index.md):** kako pomagati in pravila hišnega sloga.
