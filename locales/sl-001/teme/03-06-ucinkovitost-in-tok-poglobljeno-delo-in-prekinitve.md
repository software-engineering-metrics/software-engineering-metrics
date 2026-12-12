# 3.6 Učinkovitost in tok: poglobljeno delo in prekinitve

## Pregled in motivacija

**Učinkovitost in tok**, zadnja razsežnost SPACE (tema 3.1), meri odsotnost
trenja in zmožnost vzdrževanja neprekinjenega, osredotočenega dela. Ta razsežnost
leži na meji med metrikami toka dostave iz dela 2 (učinkovitost toka iz teme 2.5
meri, kako delo potuje skozi sistem ekipe) in nečim bolj osebnim: posameznikovo
kognitivno izkušnjo globokega, osredotočenega inženirskega dela in tem, kako
pogosto jo prekinitve razbijejo. Programsko inženirstvo je bolj kot večina
umskega dela odvisno od tega, da v delovnem spominu hkrati držite veliko
konteksta, zato je nenavadno občutljivo na ceno prekinitev.

Raziskave o tej ceni so skladne in streznitvene: vrnitev k globokemu,
zapletenemu delu po prekinitvi ne traja sekund, redno traja veliko minut,
včasih skoraj pol ure, da se povsem obnovi [delovni spomin](https://en.wikipedia.org/wiki/Working_memory), ki ga je
inženir držal pred prekinitvijo. Inženir, katerega dan sestanki, obvestila in
preklapljanja razbijejo na petnajstminutne bloke, lahko kaže veliko dejavnosti
(tema 3.4) in opravi veliko manj res težkega dela, kot bi ga z dvema zaščitenima,
neprekinjenima urama. Ta razsežnost obstaja prav zato, da to nevidno ceno naredi
vidno.

Za velike ekipe se cena prekinitev strukturno kopiči: več sestankov, več
režije usklajevanja med ekipami, več kanalov in obvestil v klepetu, več
procesnih kontrolnih točk, vse posamično razumno, skupaj pa dan hudo razdrobi.
Velika podjetja in javne organizacije s težjim upravljanjem in potrebo po
usklajevanju so tej razdrobljenosti posebej podvržene, ta razsežnost pa vodstvu
da konkreten način, da jo meri in se pred njo brani, namesto da »čas za
osredotočenost« obravnava kot nejasno kulturno željo, ki je nihče dejansko ne
ščiti.

## Ključna načela

- **Preklapljanje konteksta ima resnično, merljivo ceno, ne le občuteno.**
  Vrnitev v delo po prekinitvi redno traja veliko minut, ne sekund.
- **Obremenitev s sestanki in pogostost prekinitev sta merljivi, ne le
  anekdotični.** Podatki iz koledarjev in orodij ju razkrijeta neposredno.
- **Zaščiten, neprekinjen čas je redek vir, ki ga je treba namenoma braniti,** ne
  nekaj, kar ob rasti organizacije preživi privzeto.
- **Ta razsežnost pogosto pojasni vrzel med dejavnostjo in uspešnostjo** (temi
  3.3 in 3.4): visoka dejavnost ob nizki uspešnosti včasih izhaja iz
  razdrobljenih dni s prekinitvami.
- **Posamezne razlike v potrebah po osredotočenosti so resnične,** ta razsežnost
  pa naj informira norme ekipe, ne vsiljuje togega, enakega urnika vsem.

## Priporočila

### Obremenitev s sestanki in razdrobljenost merite neposredno iz koledarskih podatkov

Iz koledarja izračunajte število in trajanje neprekinjenih blokov dveh ur ali več
v tipičnem tednu inženirja. Ta ena številka, včasih imenovana **čas za
osredotočenost** ali **čas ustvarjalca**, je neposreden, instrumentabilen
nadomestek za to razsežnost in pogosto se pokaže, da inženir z nazivno polnim
delovnim časom po odštetju sestankov v tipičnem tednu skoraj nima takih blokov,
ugotovitev, ki navadno bolj preseneti vodstvo kot inženirje same.

### Pogostost prekinitev spremljajte iz podatkov orodij, kjer so na voljo

Količino obvestil, pogostost vhodnih sporočil v delovnih urah in hitrost
preklapljanja med nalogami je mogoče približno oceniti iz obstoječih orodij za
sodelovanje. Podatke uporabljajte združene na ravni ekipe po istem načelu kot
podatke o dejavnosti (tema 3.4): nikoli kot mehanizem nadzora posameznikov,
vedno kot signal ekipe o tem, ali je režija usklajevanja presegla tisto, kar
ščiti pravo osredotočenost.

### Izrecne bloke časa za osredotočenost zaščitite kot normo ekipe ali organizacije

Najučinkovitejši poseg, na katerega ta razsežnost kaže, je preprost in poceni:
določite konkretne, zaščitene bloke časa, običajno dopoldne ali popoldne ob
določenih dneh, v katerih se sestanki privzeto ne načrtujejo. To zahteva
podporo organizacije prek nadzora ene ekipe, ker se sestanki pogosto načrtujejo
čez meje ekip, a kjer se izvaja dosledno, je eden od posegov z največjim donosom
in najnižjim stroškom v tej knjigi.

### Podatke o toku povežite z vrzeljo med dejavnostjo in uspešnostjo

Ko ekipa kaže visoko dejavnost (tema 3.4), a ravno ali padajočo uspešnost (tema
3.3), preverite podatke o toku in prekinitvah, preden predpostavite, da vrzel
odraža zmožnost posameznika ali ekipe. Močno razdrobljen urnik lahko ustvari
natanko ta vzorec: veliko vidnega gibanja, malo dokončanega res težkega dela, ker
težko delo zahteva prav vzdrževano osredotočenost, ki jo razdrobljenost uniči.

### Spoštujte posamezne razlike namesto vsiljevanja enega togega urnika

Vsak inženir ne potrebuje ali ne dela najbolje z enakim vzorcem časa za
osredotočenost; nekateri res najbolje razmišljajo v krajših sunkih, drugi
potrebujejo dolge neprekinjene odseke. Podatke te razsežnosti uporabite za
oblikovanje norm in privzetih nastavitev na ravni ekipe, zaščitenih blokov, iz
katerih se je mogoče odjaviti, namesto obveznih, ne pa enega uveljavljenega
urnika, ki predpostavlja enake potrebe vseh.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez zaščite časa za osredotočenost | Največja prožnost pri sestankih | Razdrobljeni dnevi zmanjšajo zmogljivost za res težko delo |
| Zaščiteni bloki na ravni ekipe | Nizek strošek, velik donos, neposredno brani globoko delo | Zahteva soglasje usklajevanja prek ene ekipe |
| Obdobja brez sestankov po vsej organizaciji | Najmočnejša zaščita, najteže razjedljiva | Zahteva široko zavezo organizacije in je lahko toga za vloge z več usklajevanja |
| Prostovoljno individualno načrtovanje osredotočenosti | Spoštuje razlike v slogu dela | Šibkejša privzeta zaščita; pod pritiskom urnika jo je lahko razjesti |

Osrednja napetost je **potreba po usklajevanju proti zaščiti osredotočenosti**.
Velike organizacije sestanke in medekipno usklajevanje res potrebujejo za
delovanje in ta potreba neposredno nasprotuje neprekinjenemu času, ki ga globoko
inženirsko delo zahteva. Napetost razrešite ne z odpravljanjem usklajevanja,
temveč z določitvijo časa za osredotočenost kot izrecnega, zaščitenega privzetega
pravila namesto preostanka po sprejemu vsake prošnje za sestanek in s tem
zaščito osredotočenosti obravnavajte kot vir, ki ga namenoma branite.

## Vprašanja za razpravo z ekipo

1. **Koliko neprekinjenih dvournih blokov ima tipičen inženir naše ekipe v tednu,
   izmerjeno iz resničnih koledarskih podatkov?** Večina ekip tega nikoli ni
   neposredno preverila, odgovor pa je po meritvi navadno nižji, kot bi kdo
   uganil po vtisu.

2. **Smo kdaj videli vrzel med dejavnostjo in uspešnostjo, ki bi jo lahko
   pojasnili podatki o toku?** Poglejte obdobje, ko se je ekipa zdela zaposlena,
   a je na res težkem delu premalo dostavila, in preverite, ali vrzel pojasnijo
   sestanki ali razdrobljenost.

3. **Kaj bi bilo potrebno za vzpostavitev zaščitenega bloka brez sestankov v naši
   ekipi in kaj ga danes ovira?** Poimenujte konkretno oviro, navade
   načrtovanja med ekipami, pričakovanje vodstva o stalni dosegljivosti, in se
   pogovorite, ali je res tako trdna, kot se zdi.

4. **Ali spoštujemo posamezne razlike v potrebah po osredotočenosti ali naš
   trenutni urnik predpostavlja, da vsi delajo enako?** Člane ekipe neposredno
   vprašajte, kako najraje strukturirajo osredotočeno delo, namesto da
   predpostavite en vzorec za vse.

5. **Kako se je naša obremenitev s sestanki spremenila v zadnjem letu in ali je
   kdo trend opazil pred to razpravo?** Razdrobljenost se pogosto prikrade
   postopoma, z enim razumno videti ponavljajočim se sestankom naenkrat, in redko
   izhaja iz ene namerne odločitve.

6. **Če bi po vsej organizaciji zaščitili dve celi popoldnevi na teden za globoko
   delo, čemu bi morali reči ne in ali bi se splačalo?** To konkretno vprašanje o
   kompromisu napetost med usklajevanjem in osredotočenostjo potegne na plan
   namesto da ostane abstraktna želja.

## Pogled po sektorjih

**Startup.** Obremenitev s sestanki je pri majhni ekipi navadno naravno nizka,
tveganje pa je preklapljanje konteksta zaradi hkratnega nošenja več klobukov, ne
zaradi načrtovanih sestankov. Čas za osredotočenost zaščitite namenoma tudi v
majhnem obsegu, ker je navado lažje vzpostaviti zgodaj kot pozneje.

**Malo podjetje.** Preprosta neformalna norma, na primer brez notranjih
sestankov pred poldnevom, lahko zajame večino koristi te razsežnosti brez orodij
za analitiko koledarjev. V tem obsegu disciplina šteje več kot meritev.

**Veliko podjetje.** Obremenitev s sestanki in režija medekipnega usklajevanja se
tu slabo obnašata z obsegom, razdrobljenost pa se pogosto prikrade skozi veliko
posamično razumnih ponavljajočih se sestankov, ki jih nihče ni pogledal skupaj.
Razpoložljivost časa za osredotočenost neposredno merite s koledarskimi podatki
po organizaciji in zaščitene bloke obravnavajte kot politiko vse organizacije, ne
možnost posamezne ekipe, ki jo povozijo navade medekipnega načrtovanja.

**Javna uprava.** Težke zahteve upravljanja in usklajevanja, pogoste v javnih
organizacijah, naredijo to razsežnost posebej pomembno za namerno zaščito, ker je
naravni vlek k več postopkom in več preglednim sestankom močan. Pri
utemeljevanju deležnikom, ki manj sestankov morda vidijo kot manj nadzora namesto
kot zaščito prave inženirske zmogljivosti, zaščito osredotočenosti izrecno
predstavite kot naložbo v produktivnost.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo finančno-tehnološkega podjetja je
opazilo vztrajno vrzel med dejavnostjo commitov in zmožnostjo ekipe, da res
zapletene funkcije dostavi po urniku. Analiza koledarjev je ugotovila, da ima
mediani inženir na teden manj kot tri ure neprekinjenega časa v dvournih blokih,
razdrobljenega po urniku ponavljajočih se statusnih sestankov, od katerih so bili
mnogi dodani postopoma v dveh letih, ne da bi se kdo kdaj odločil za tako
skupno obremenitev. Podjetje je uvedlo dve obvezni popoldnevi brez sestankov na
teden za vso organizacijo, poznejša anketa in pregled dostavnih metrik čez šest
mesecev pa sta pokazala boljše ocene zadovoljstva in merljivo krajši cycle time
(tema 2.6) prav pri zapletenih večdnevnih funkcijah.

**Javna uprava.** Inženirska ekipa zvezne agencije, ki deluje ob težkih zahtevah
upravljanja, je po tem, ko je več inženirjev v izstopnih pogovorih izrazilo
skrb, z revizijo koledarjev ugotovila, da inženirji porabijo skoraj 40 %
delovnih ur na statusnih in skladnostnih preglednih sestankih. Namesto odprave
upravljavskih zahtev, ki so imele pravi nadzorni namen, je odvečne statusne
sestanke združila v en tedenski pregled in rutinske preglede skladnosti
preusmerila v asinhroni pregled dokumentacije namesto živih sestankov, s čimer je
obremenitev s sestanki skoraj prepolovila ob ohranjeni nadzorni funkciji,
poznejši podatki ankete pa so pokazali občutno izboljšanje sporočenega časa za
osredotočenost.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos zaščite časa za osredotočenost je nesorazmerno velik glede na strošek:
zgornji finančno-tehnološki primer kaže merljivo izboljšanje dostave zaradi
spremembe, ki ni stala nič poleg discipline urnika, dve popoldnevi brez
sestankov na teden. Ker je globoko, zapleteno delo odvisno prav od vzdržane,
neprekinjene pozornosti, lahko celo skromno povečanje prave razpoložljivosti časa
za osredotočenost da nesorazmerno izboljšanje zmogljivosti organizacije za
najtežje in najdragocenejše delo.

Skupni stroški lastništva so skoraj povsem organizacijska disciplina namesto
naložbe v orodja: koledarski podatki so navadno že na voljo, poseg sam, zaščita
določenih blokov, pa razen pripravljenosti reči ne sestankom v njih ne stane
nič. Glavni tekoči strošek je branjenje zaščitenega časa pred postopno erozijo,
ko neizogibno nastajajo nove potrebe po usklajevanju.

## Protivzorci in pasti

- **Obravnavanje razdrobljenih dni kot neizogibne cene obsega:** kopiči se
  postopoma in redko izhaja iz ene namerne odločitve, zato ga je lahko pustiti
  nerešenega.
- **Zamenjevanje visoke dejavnosti z visoko uspešnostjo brez preverjanja podatkov
  o toku:** razdrobljen urnik lahko ustvari natanko ta zavajajoči vzorec.
- **Vsiljevanje enega togega urnika osredotočenosti vsem:** prezre resnične
  razlike v tem, kako ljudje najbolje delajo.
- **Raba podatkov o prekinitvah ali obvestilih kot nadzora posameznikov:** ponovi
  prav tisto zlorabo, pred katero tema 3.4 svari za podatke o dejavnosti.
- **Dopuščanje, da zaščiten čas za osredotočenost postopoma razjedo izjeme:**
  isto tveganje erozije, pred katerim tema 2.5 svari za meje WIP, uporabljeno na
  zaščiti osredotočenosti.
- **Dodajanje zahtev upravljanja ali usklajevanja brez merjenja njihovega
  skupnega stroška sestankov:** razdrobljenost se prikrade z enim razumno videti
  dodatkom naenkrat.

## Model zrelosti

- **Raven 1, Začetek:** Čas za osredotočenost in cena prekinitev se ne merita in
  ne ščitita; obremenitev s sestanki raste, ne da bi kdo spremljal skupni
  učinek.
- **Raven 2, Razvoj:** Nekaj neformalnega zavedanja o razdrobljenosti obstaja,
  koledarski podatki pa se ne analizirajo in zaščiten čas ni formalno
  vzpostavljen.
- **Raven 3, Standardizacija:** Razpoložljivost časa za osredotočenost se meri iz
  koledarskih podatkov, zaščiteni bloki brez sestankov pa so vzpostavljeni kot
  norma ekipe ali organizacije.
- **Raven 4, Upravljanje:** Podatki o toku se dejavno povezujejo z vrzelmi med
  dejavnostjo in uspešnostjo za diagnozo slabše uspešnosti zaradi
  razdrobljenosti, zaščiten čas pa se spremlja glede erozije.
- **Raven 5, Orkestracija:** Organizacija zaščito osredotočenosti obravnava kot
  prvovrstno naložbo v produktivnost, lahko pokaže konkretna izboljšanja dostave
  in zadovoljstva, izsledena vanjo, in jo proaktivno brani pred postopnim
  pritiskom, ki bi jo sicer razjedel.

## Ideje za razpravo

1. Koliko res neprekinjenih ur je imel vsak od nas prejšnji teden?
2. Se je naša obremenitev s sestanki postopoma povečevala, ne da bi se kdo tako namenoma odločil?
3. Kje je nedavna vrzel med dejavnostjo in uspešnostjo morda v resnici težava s tokom?
4. Kateri ponavljajoči se sestanek bi najprej črtali, če bi morali zmanjšati razdrobljenost?
5. Koliko bi nas v resnici stalo vzpostaviti dve zaščiteni popoldnevi brez sestankov na teden?

## Ključne ugotovitve

- Učinkovitost in tok merita **odsotnost trenja** in zmožnost vzdrževanja
  **neprekinjenega, osredotočenega dela**, od katerega je programsko
  inženirstvo nenavadno močno odvisno.
- **Preklapljanje konteksta ima resnično, merljivo ceno**, pogosto veliko minut
  za vrnitev, ne sekund.
- **Razpoložljivost časa za osredotočenost merite neposredno iz koledarskih
  podatkov**; rezultat vodstvo navadno preseneti.
- Ta razsežnost pogosto **pojasni vrzel med dejavnostjo in uspešnostjo**, ki bi
  jo sicer napačno diagnosticirali.
- **Zaščiteni bloki časa za osredotočenost** so poceni poseg z velikim donosom, a
  jih je treba namenoma braniti pred postopno erozijo.

## Viri in nadaljnje branje

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Deep Work: Rules for Focused Success in a Distracted World*, by Cal
  Newport (cena preklapljanja konteksta in vrednost zaščitenega časa za
  osredotočenost).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (cena prekinitev in zasnova okolij, ki varujejo osredotočenost).
- Mark, Gloria, Daniela Gudith, and Ulrich Klocke, "The Cost of Interrupted
  Work: More Speed and Stress" (2008): empirična raziskava o času okrevanja po
  prekinitvi.
