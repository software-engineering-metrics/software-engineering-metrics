# 8.3 Uvajanje metrik brez vzbujanja strahu

## Pregled in motivacija

Ta tema je v pravem pomenu praktični vrhunec vsega, kar je knjiga trdila, odkar
je tema 1.2 uvedla Goodhartov zakon: program metrik, uveden slabo, na način, ki
vzbudi strah namesto zaupanja, zagotovi natanko izigravanje, pred katerim je
svarila vsaka naslednja tema, ne glede na to, kako skrbno je bila zasnovana vsaka
posamična metrika. Organizacija lahko vse tehnične podrobnosti naredi prav,
pošten prikaz, parjenje z varovali, skrbno upravljanje, in vseeno ustvari
pokvarjen, nezaupanja vreden program metrik, če samo uvajanje inženirje nauči, da
te številke obstajajo, da jih sodijo, ne da jim pomagajo.

Mehanizem je preprost in v raziskavah vedenja v organizacijah, ki jih knjiga
navaja ves čas, dobro dokumentiran: ljudje, ki se bojijo, da bo metrika
uporabljena proti njim, kar spodkopava [psihološko
varnost](https://en.wikipedia.org/wiki/Psychological_safety), se odzovejo natanko, kot napoveduje tema 1.2,
optimizirajo številko namesto osnovne resničnosti, ker je spodbuda za
samozaščito takojšnja in osebna, škoda za učenje organizacije pa razpršena in
zapoznela. To ni odpoved značaja posameznika; je razumen odziv na resnično
grožnjo, edina trajna rešitev pa je odstranitev grožnje, ne prošnja ljudem, naj
se kljub njej vedejo bolj pošteno.

Za velike ekipe napotki te teme najbolj štejejo v trenutku začetnega uvajanja,
ko zaupanje še ni vzpostavljeno v nobeno smer in zgodnji vtisi postavijo trajna
pričakovanja. Velika podjetja, ki uvajajo nov program metrik po vsej
organizaciji, tvegajo, da en slabo obravnavan zgodnji incident, ko se metrike ene
ekipe uporabijo kaznovalno, zastrupi zaupanje po celotnem uvajanju; javne
organizacije, ki programe metrik pogosto uvajajo v okolju obstoječih zaščit
sindikatov, kulture javne službe ali zgodovinskega nezaupanja do merilnih pobud,
morajo napotke te teme uporabljati posebej skrbno in potrpežljivo.

## Ključna načela

- **Strah podatke pokvari hitreje in temeljiteje kot vsaka tehnična napaka v
  zasnovi metrik.** Popolno zasnovana, a slabo uvedena metrika se vseeno
  izigra.
- **Zaupanje se vzpostavi z dokazano, dosledno nekaznovalno rabo, ne le z
  izjavo o politiki.** Zaupanje gradijo dejanja skozi več ciklov, same besede
  ne.
- **Zgodnji incidenti pri uvajanju postavijo trajna pričakovanja.** Prvih nekaj
  primerov, ko se metrika dotakne česa posledičnega, določi, kako bo program
  zaznavan v prihodnje.
- **Preglednost namena in postopka zmanjša strah bolj kot samo pomirjanje.**
  Ljudje zaupajo temu, kar vidijo in razumejo, ne le temu, kar jim povejo.
- **To je trajna organizacijska disciplina, ne enkratna napoved uvajanja.**
  Strah se lahko postopoma prikrade nazaj tudi po res zaupanja vrednem začetku.

## Priporočila

### Namen in nenamene sporočite izrecno, pred uvajanjem, ne po nastali skrbi

Po disciplini listine metrik iz teme 1.4 namen novega programa metrik in,
ključno, njegove izrecne nenamene (nikoli uporabljen za ocenjevanje uspešnosti
posameznikov brez ločene, jasno razkrite politike, po temi 1.1) sporočite pred
zagonom, ne odzivno, ko so inženirji že začeli skrbeti. Proaktivna, vnaprejšnja
preglednost o tem, čemu metrika ni namenjena, prepreči tesnobno ugibanje, ki
sicer zapolni praznino in oblikuje zgodnje, težko popravljive vtise.

### V proces zasnove vključite ljudi, ki jih merite

Inženirji, ki pomagajo zasnovati metrike, ki bodo opisovale njihovo delo, se jih
veliko manj bojijo ali jim zamerijo kot tisti, ki jim je sistem vsiljen brez
njihovega vpliva. Predstavnike ekip neposredno vključite v izbiro metrik za
spremljanje, način prikaza in veljavna varovala, po doslednem poudarku te knjige
na lastništvu na ravni ekipe (tema 1.4) namesto zgolj mandata od zgoraj.

### Začnite z le diagnostično rabo in jo dokažite skozi več ciklov, preden se sploh razmisli o ocenjevalni

Po razlikovanju med diagnostičnim in ocenjevalnim iz teme 1.1: nov program
metrik začnite v čisto diagnostičnem načinu, uporabljenem le za razumevanje in
izboljšanje sistemov, brez kakršnekoli povezave z ocenjevanjem posameznikov ali
ekip, in to disciplino vidno ohranite skozi več poročevalnih ciklov, preden se
sploh začne pogovor o širši rabi. Tako, z dokazanim zadržanjem skozi čas,
zgrajeno zaupanje je veliko trajnejše od zaupanja, ki ga trdi le dokument o
politiki.

### Na prvi slabo obravnavan incident odgovorite takoj in vidno

Če se metrika uporabi kaznovalno, tudi enkrat in neformalno, to obravnavajte
takoj, vidno in neposredno, namesto da tiho mine. Odziv organizacije na prvi
primer napačne obravnave ima nesorazmerno velik pomen za oblikovanje zaupanja
cele ekipe ali organizacije v ves program v prihodnje; hiter, pregleden popravek
signalizira pravo zavezo navedenemu nekaznovalnemu namenu, molk ali tiha,
neobravnavana izjema pa potrdi natanko strah, ki sploh spodbuja izigravanje.

### Tveganje izigravanja naredite za skupen, pregleden pogovor, ne skrito skrb vodstva

Namesto da tveganje izigravanja obravnavate kot nekaj, o čemer vodstvo skrbi
zasebno, logiko parjenja z varovali iz teme 1.2 odprto delite z merjenimi
ekipami: neposredno pojasnite, zakaj konkretno varovalo obstaja, kateri vzorec
izigravanja naj ujame, in povabite ekipo, naj sama presodi, ali je dobro
zasnovano. Ta preglednost, ki celotno ekipo postavi kot partnerja pri
preprečevanju izigravanja namesto kot subjekte, ki jih za njim opazujejo, zgradi
bistveno drugačen odnos do programa metrik kot sistem, ki od zgoraj tiho nadzira
izigravanje in o tveganju nikoli ne govori odprto.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Mandat od zgoraj z minimalno vključenostjo ekip | Hitro uvajanje, dosledna zasnova | Visoko tveganje izigravanja zaradi strahu in nizko zaupanje od začetka |
| Uvajanje s soustvarjanjem in vključenostjo ekip | Zgradi pravo zaupanje in podporo, manjše tveganje izigravanja | Počasnejše uvajanje, več koordinacije |
| Ocenjevalna raba od prvega dne | Zdi se učinkovito, metrike hitro poveže s posledicami | Vzbudi največ strahu in tveganja izigravanja, preden je vzpostavljeno zaupanje |
| Podaljšano le diagnostično obdobje dokazovanja pred ocenjevalno rabo | Zgradi trajno, na dokazih utemeljeno zaupanje | Počasneje uresniči morebitno ocenjevalno rabo, ki jo vodstvo sčasoma želi |

Osrednja napetost je **hitrost uvajanja proti gradnji zaupanja**. Hitro uvajanje
od zgoraj program metrik hitro zažene, a z resničnim tveganjem, da vzbudi
natanko strah in izigravanje, pred katerim je knjiga svarila od uvodne teme;
počasnejše, s sodelovanjem ekip in najprej diagnostično uvajanje traja dlje, a
zgradi trajno zaupanje, zaradi katerega se podatke sploh splača zbirati.
Napetost odločno razrešite v prid gradnji zaupanja, ker program metrik, ki se
hitro zažene, a daje izigrane, nezaupanja vredne podatke, v pravem pomenu ni
dosegel ničesar od tega, za kar se je knjiga zavzemala, ne glede na to, kako
hitro je bil uveden.

## Vprašanja za razpravo z ekipo

1. **Sta bila namen in izrecni nenameni trenutnega programa metrik sporočena
   pred uvajanjem ali so inženirji zanj najprej izvedeli in šele pozneje slišali
   pomirjanja o rabi?** Če je pomirjanje prišlo odzivno namesto proaktivno, je
   že zaporedje morda negativno oblikovalo zgodnje zaupanje, kar je vredno
   pošteno imenovati.

2. **So bili ljudje, ki jih merite, vključeni v zasnovo metrik, ki opisujejo
   njihovo delo, ali je bil sistem vsiljen brez vpliva?** Dejanski postopek
   uvajanja ocenite prav po tem preizkusu, ker vključenost šteje neodvisno od
   tega, kako dobra se je izkazala nastala zasnova.

3. **Je program metrik skozi več poročevalnih ciklov ohranil res le diagnostično
   rabo ali se je ocenjevalna prikradla prej, kot bi priporočalo uvajanje za
   gradnjo zaupanja?** Dejansko zgodovino pošteno sledite; drsenje se tu pogosto
   zgodi postopno in neformalno, ne z eno izrecno spremembo politike.

4. **Je bila kakšna metrika, tudi enkrat in neformalno, uporabljena kaznovalno
   in kako se je organizacija odzvala?** Če se je to zgodilo, pošteno ocenite,
   ali je bil odziv hiter in viden ali tih in neobravnavan, ker je ta odziv
   zaupanje v ves program oblikoval veliko bolj kot sam incident.

5. **Ali merjene ekipe razumejo, zakaj vsako varovalo obstaja, ali logika
   preprečevanja izigravanja ostaja zasebna skrb vodstva, o kateri jim nikoli
   neposredno ne povedo?** Pogovorite se, ali je utemeljitev varoval (tema 1.2)
   dejansko pregledno deljena ali ostaja neizrečen, zakulisen premislek
   zasnove.

6. **Če bi uvajanje metrik danes začeli od začetka in napotke te teme uporabili v
   celoti, kako drugačen bi bil proces od tistega, kar se je res zgodilo?** Ta
   retrospektivni miselni poskus pogosto razkrije konkretna, poimenljiva mesta,
   kjer je bila gradnja zaupanja pod časovnim pritiskom skrajšana, iz česar se
   splača učiti, tudi če prvotnega uvajanja ni mogoče razveljaviti.

## Pogled po sektorjih

**Startup.** Zaupanje je v tem obsegu pogosto lažje vzpostaviti, ker neposreden
vsakodnevni pogovor naravno daje preglednost, ki jo ta tema priporoča. Tveganje
je preskok namernega sporočanja namena in nenamenov preprosto zato, ker se v
majhni, tesno povezani ekipi zdi nepotrebno, predpostavka, ki se tiho razbije,
ko ekipa zraste in novi sodelavci pridejo brez skupnega konteksta.

**Malo podjetje.** Preprost, neposreden pogovor o tem, zakaj se uvaja nova
metrika in za kaj bo in ne bo uporabljena, opravljen pred uvajanjem namesto po
nastali skrbi, v tem obsegu zajame večino vrednosti te teme brez formalnega
postopka.

**Veliko podjetje.** Obseg in neosebnost velike organizacije naredita napotke te
teme hkrati težje dobro izvedljive in bolj kritične za pravilnost, ker en slabo
obravnavan incident lahko zastrupi zaupanje po desetinah ekip, ki zanj izvedo iz
druge roke namesto neposredne izkušnje. Namerno vlagajte v podaljšano, najprej
diagnostično obdobje dokazovanja, ki ga ta tema priporoča, in še pred katerimkoli
incidentom vzpostavite jasen, hiter, viden protokol odziva na vsako zlorabo
metrik.

**Javna uprava.** Javne organizacije programe metrik pogosto uvajajo v okolje
obstoječih sindikalnih zaščit, ustaljene kulture javne službe in včasih
zgodovinskega nezaupanja do merilnih pobud, povezanih s preteklimi spori o
upravljanju uspešnosti. Napotke te teme uporabite posebej potrpežljivo in
formalno, morda z neposrednim vplivom predstavnikov sindikata ali zaposlenih na
zasnovo, in pričakujte res daljšo časovnico gradnje zaupanja kot v tipičnem
zasebnem sektorju.

## Primeri

**Veliko podjetje.** Prvo uvajanje celovite nadzorne plošče inženirskih metrik v
programskem podjetju, ki jo je povsem zasnovala centralna ekipa platforme brez
vpliva ekip, je naletelo na razširjen, tih upor: inženirji po vsej organizaciji
so začeli v nekaj tednih neformalno izigravati lastne poročane številke, natanko
kot tema 1.2 napoveduje za nezaupan sistem metrik od zgoraj. Ponovni zagon šest
mesecev pozneje, tokrat z neposrednim vključevanjem predstavnikov ekip v izbiro
metrik in zasnovo varoval ter izrecno zavezo in nato dejansko vzdrževanim
šestmesečnim le diagnostičnim obdobjem pred vsakim pogovorom o širši rabi, je v
letu dni dal merljivo zaupanja vrednejše podatke: interna revizija, ki je
primerjala samoporočana in iz cevovoda instrumentirana števila uvajanj, je
ugotovila, da se je vrzel med njima v primerjavi z zgodnjimi meseci prvotnega
uvajanja bistveno zaprla.

**Javna uprava.** Prvi poskus uvedbe inženirskih metrik v državni agenciji je bil
dve leti prej v celoti opuščen po enem samem incidentu, ko je vodja v pogovoru o
uspešnosti neformalno omenil podatke o dejavnosti posameznika, osamljen, a
neobravnavan incident, ki je za leta po vsej agenciji zastrupil zaupanje v vso
pobudo, zaposleni pa so o »tistih metrikah« še dolgo po tihi opustitvi prvotnega
programa govorili z vidno skepso. Nov, namerno ponovno zagnan program je to
zgodovino izrecno, neposredno in javno obravnaval, priznal preteklo napačno
ravnanje, se zavezal konkretni, objavljeni politiki nekaznovalne rabe z
imenovanim odgovornim pokroviteljem vodstva in vzpostavil hiter, pregleden
protokol odziva za vsako prihodnjo skrb o zlorabi. Prav to izrecno priznanje
pretekle odpovedi, namesto preprostega ponovnega zagona, kot da zgodovine ni
bilo, so predstavniki zaposlenih posebej navedli kot razlog, da je drugi poskus
pridobil pravo zaupanje, prvi pa ne.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos uvajanja, ki gradi zaupanje in se izogiba strahu, so preprosto zaupanja
vredni podatki, brez katerih vse drugo skrbno delo zasnove metrik v knjigi ne da
nič resnično vrednega. Zgornji primer velikega podjetja to kaže konkretno in
merljivo: podatki ponovno zagnanega programa so bili dokazljivo točnejši od
tistih iz prvotnega, na strahu temelječega uvajanja, neposreden, merljiv donos
dodatne naložbe v gradnjo zaupanja.

Skupni stroški lastništva so predvsem čas in organizacijsko potrpljenje:
podaljšano, najprej diagnostično obdobje dokazovanja, trud vključevanja ekip v
zasnovo in trajna disciplina hitrega in vidnega odziva na vsako zlorabo. Ta
strošek je precejšen, a je nujna, neizogibna cena zaupanja vrednih podatkov, od
katerih je odvisna vsaka druga tema knjige; hitro uvajanje, ki to naložbo
preskoči, ustvari program metrik, ki je videti popoln, a je tiho ničvreden,
pokvarjen prav z izigravanjem, pred katerim je knjiga svarila od prve vsebinske
teme.

## Protivzorci in pasti

- **Uvajanje od zgoraj brez vključenosti ekip v zasnovo metrik:** vzbudi strah in
  izigravanje od začetka ne glede na to, kako dobro so metrike zasnovane.
- **Odzivno namesto proaktivno sporočanje namena in nenamenov:** pusti, da
  tesnobno ugibanje zapolni praznino in oblikuje zgodnje, težko popravljive
  vtise.
- **Hitenje k ocenjevalni rabi pred iztekom pravega le diagnostičnega obdobja
  zaupanja:** najpogostejši način, da nov program metrik takoj sproži
  izigravanje.
- **Tih, neobravnavan odziv na incident zlorabe metrik:** potrdi natanko strah,
  ki spodbuja izigravanje, in trajno škodi zaupanju v ves program.
- **Ohranjanje logike varoval in preprečevanja izigravanja kot zasebne skrbi
  vodstva:** zamudi priložnost gradnje zaupanja z odprto, deljeno utemeljitvijo z
  merjenimi ekipami.
- **Ponovni zagon prej slabo obravnavanega programa metrik brez neposrednega
  priznanja pretekle odpovedi:** ponovi prvotno napako nezadostne preglednosti,
  tokrat še z neobravnavano zgodovino.

## Model zrelosti

- **Raven 1, Začetek:** Metrike se uvajajo od zgoraj brez vključenosti ekip,
  namen in nenameni pa se sporočajo odzivno, če sploh.
- **Raven 2, Razvoj:** Nekaj sporočanja in vključenosti ekip obstaja, a brez
  trajnega le diagnostičnega obdobja in jasnega protokola odziva na zlorabo.
- **Raven 3, Standardizacija:** Novi programi metrik se po vsej organizaciji
  dosledno uvajajo s proaktivnim sporočanjem, vključenostjo ekip v zasnovo in
  zavezanim le diagnostičnim obdobjem dokazovanja.
- **Raven 4, Upravljanje:** Obstaja in je bil preizkušen hiter, pregleden
  protokol odziva na zlorabo, utemeljitev varoval pa se z merjenimi ekipami
  praviloma odprto deli.
- **Raven 5, Orkestracija:** Organizacija ima dokazano, trajno bero zaupanja
  vrednih podatkov o metrikah z malo izigravanja, neposredno pripisljivo
  disciplinirani praksi uvajanja, ki gradi zaupanje, ta bera pa se dejavno
  varuje in krepi z vsako novo uvedeno metriko.

## Ideje za razpravo

1. Je bil namen trenutnega programa metrik sporočen pred nastankom skrbi ali po njem?
2. So bili merjeni ljudje res vključeni v zasnovo metrik ali je bil sistem vsiljen?
3. Je organizacija kdaj kaznovalno napačno obravnavala metriko in kako se je odzvala?
4. Ali merjene ekipe razumejo, zakaj naša varovala obstajajo, ali ta utemeljitev ostaja zasebna?
5. Če bi program metrik danes ponovno zagnali z vso pozornostjo do te teme, kaj bi naredili drugače?

## Ključne ugotovitve

- **Strah podatke pokvari hitreje in temeljiteje kot vsaka tehnična napaka** v
  zasnovi metrik; popolno zasnovana, a slabo uvedena metrika se vseeno izigra.
- **Merjene ekipe neposredno vključite v zasnovo metrik** in namen ter izrecne
  nenamene sporočite proaktivno, pred uvajanjem.
- **Začnite le diagnostično in to dokažite skozi več ciklov,** preden se sploh
  razmisli o ocenjevalni rabi.
- **Na prvi slabo obravnavan incident odgovorite takoj in vidno**; molk potrdi
  natanko strah, ki spodbuja izigravanje.
- **Utemeljitev varoval in preprečevanja izigravanja pregledno delite** z
  merjenimi ekipami in gradite partnerstvo namesto nadzornega odnosa.

## Viri in nadaljnje branje

- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (notranja in zunanja motivacija, neposredno pomembna za to, zakaj strah
  pokvari vedenje, ki ga vodijo metrike).
- *The Tyranny of Metrics*, by Jerry Z. Muller (organizacijski in kulturni
  stroški slabo uvedenih programov metrik).
- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (načela neobtoževalne kulture, ki jih ta tema z odziva na incidente razširi na
  uvajanje programa metrik na splošno).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (raziskava organizacijske kulture, na kateri temelji
  zaupanja vredna, visoko učinkovita praksa inženirskih metrik).
