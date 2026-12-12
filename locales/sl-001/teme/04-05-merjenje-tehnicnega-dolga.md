# 4.5 Merjenje tehničnega dolga

## Pregled in motivacija

**[Tehnični dolg](https://en.wikipedia.org/wiki/Technical_debt)**, metafora, ki
jo je skoval Ward Cunningham, opisuje nakopičeni strošek preteklih bližnjic,
priročnih odločitev, ki so nekaj dostavile prej, a kodno zbirko pozneje naredile
težje spremenljivo, enako kot finančni dolg omogoča porabo zdaj za ceno obresti
pozneje. Vsaka kodna zbirka nosi nekaj tehničnega dolga in to ni samodejno
neuspeh; prava vrednost metafore je, da dolg predstavi kot obvladljiv kompromis
namesto sramotne skrivnosti ali neizogibnega trajnega bremena. Ta tema govori o
tem, kako ta kompromis z merjenjem narediti viden in obvladljiv, namesto da
ostane nejasna, večno odložena skrb, ki jo vsak inženir čuti, a nihče ne more z
dokazi ukrepati.

Teme pred to, zapletenost (4.1), pokritost (4.2), spreminjanje in vroče točke
(4.3) ter statična analiza (4.4), vsaka pokažejo en vidik tehničnega dolga.
Naloga te teme je sinteza: te ločene signale, skupaj s postavkami, ki se v
nobenem avtomatiziranem pregledu nikoli ne pojavijo (nedokumentirana
arhitekturna bližnjica, namenoma odložena selitev), spremeniti v en sam,
prednostno urejen, viden zaostanek, ki se za naložbe pošteno kosa s funkcijskim
delom, namesto da privzeto izgublja le zato, ker nima pripete metrike in
zagovornika na načrtovalnih sestankih.

Za velike ekipe se neupravljan tehnični dolg kopiči na način, ki je res nevaren
in ga je lahko podceniti: vsaka nova bližnjica naredi naslednjo spremembo malo
težjo, kar ustvari pritisk za nove bližnjice, ki se kopičijo naprej. Velika
podjetja in javne organizacije, ki sisteme vzdržujejo več let, so temu učinku
kopičenja posebej izpostavljene, osrednje priporočilo te teme, viden,
količinsko ovrednoten, prednostno urejen zaostanek dolga, pa je mehanizem, ki
organizaciji omogoča, da kompromis res upravlja namenoma, namesto da zdrsne v
krizo.

## Ključna načela

- **Tehnični dolg je namerna metafora za obvladljiv kompromis, ne sramotna
  skrivnost.** Nekaj zavestno prevzetega dolga je razumna poslovna odločitev.
- **Neizmerjen dolg privzeto izgubi tekmo za prednost s funkcijskim delom,** ne
  ker bi štel manj, temveč ker nima vidnega zagovornika.
- **Dolg ovrednotite v merilih, ki jih lahko odločevalci tehtajo: strošek
  popravka proti strošku nošenja.** Nejasna trditev »koda je zanič« redko
  dobro tekmuje s konkretno zahtevo po funkciji.
- **Dolg se obrestuje.** Vsaka nova bližnjica naredi prihodnje spremembe mejno
  težje in ta učinek se brez upravljanja pospešuje.
- **Ne bi smeli odplačati vsega dolga.** Nekaj se ga splača nositi neomejeno, če
  strošek popravka presega strošek življenja z njim.

## Priporočila

### Zgradite viden, enoten zaostanek tehničnega dolga

Signale iz prejšnjih tem tega dela, osamelce zapletenosti, področja z nizko
stopnjo ubitih mutantov, vroče točke, nerešene ugotovitve statične analize,
skupaj s postavkami dolga, ki jih lahko prepozna le človek (arhitekturna
bližnjica, odložena nadgradnja odvisnosti, nedokumentiran obvod), združite v en
viden zaostanek, spremljan z enako strogostjo in vidnostjo kot funkcijski. Dolg,
ki živi le v spominu posameznih inženirjev ali v raztresenih komentarjih v kodi,
za razvrščanje dejansko ne obstaja.

### Za vsako postavko ocenite strošek popravka in strošek nošenja

Za vsako postavko ocenite dve številki: strošek popravka (inženirski čas,
tveganje popravka samega) in strošek nošenja nepopravljenega (koliko počasneje
gre povezano delo, koliko dodatnega tveganja napak nosi, koliko blokira drugo
delo). Ta okvir, neposredno prevzet iz logike metafore finančnega dolga, da
odločevalcem pravo podlago za primerjavo s stroškom in pričakovano vrednostjo
funkcijskega dela, namesto abstraktne, neovrednotene pritožbe.

### Prednosti določite po vplivu, ne po starosti ali najglasnejšem zagovorniku

Postavke dolga razvrstite po kombinaciji stroška nošenja in pogostosti
dotikanja prizadete kode (podatki o spreminjanju iz teme 4.3 so tu neposredno
koristni): postavka v redko spreminjanem kotu zbirke je, naj bo še tako
neprijetna, veliko manj pomembna od tiste neposredno na poti najdejavnejšega
razvoja. Uprite se razvrščanju po tem, katera postavka je na zaostanku najdlje
ali kateri inženir jo najvztrajneje zagovarja, ker ne eno ne drugo zanesljivo ne
sovpada z dejanskim poslovnim vplivom.

### Dodelite namensko, zaščiteno zmogljivost za sanacijo dolga

Zaostanek dolga, ki se mora postavko za postavko v vsakem načrtovalnem ciklu
kosati z vsako prihajajočo zahtevo po funkciji, navadno dosledno izgublja, ker
ima funkcijsko delo praviloma jasnejšega, neposrednejšega poslovnega
zagovornika. Posebej za sanacijo dolga dodelite zaščiten odstotek inženirske
zmogljivosti, pogost vzorec je nekje med 10 % in 20 %, določen vnaprej namesto
pogajan v vsakem sprintu znova, da se odplačevanje dolga zgodi samoumevno in ne
šele po krizi.

### Nekaj dolga sprejmite kot trajnega in to povejte izrecno

Ne sodi vsaka postavka v dejaven načrt sanacije. Kjer strošek popravka res
presega strošek neomejenega nošenja, zlasti pri kodi v stabilnem, redko
dotaknjenem, kmalu upokojenem sistemu, to odločitev izrecno dokumentirajte in
postavko premaknite v namenoma odloženo kategorijo, namesto da neomejeno sedi v
dejavnem zaostanku, kjer njena stalna prisotnost tiho nakazuje delo, ki se nikoli
ne bo zgodilo.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez formalnega spremljanja dolga | Brez režije | Dolg privzeto izgubi tekmo za prednost; nevidno se kopiči |
| Neformalno, priložnostno zavedanje | Malo režije, nekaj vidnosti | Nedosledno; odvisno od spomina in zagovorništva posameznikov |
| Formalni, ovrednoten zaostanek dolga | Pošteno tekmuje za naložbe; omogoča informirane kompromise | Zahteva tekoče vzdrževanje in disciplino vrednotenja |
| Zaščitena, namenska zmogljivost za sanacijo | Zagotovi dosledno, ne le odzivno odplačevanje | Kratkoročno zmanjša zmogljivost za funkcijsko delo |

Osrednja napetost je **takojšen pritisk dostave proti dolgoročni
vzdržljivosti**. Funkcijsko delo ima skoraj vedno jasnejšega, neposrednejšega
poslovnega zagovornika kot sanacija dolga, kar ustvarja strukturni pritisk, da
dolg izgubi vsako posamezno odločitev o prednosti, tudi ko je njegov skupni
strošek visok. Napetost razrešite tako, da sanacijo dolga z zaščiteno, vnaprej
dodeljeno zmogljivostjo povsem umaknete iz tekme postavko za postavko, da se
kompromis določi namenoma in vnaprej, namesto da se v vsakem načrtovalnem ciklu
znova obravnava in navadno izgubi.

## Vprašanja za razpravo z ekipo

1. **Imamo en sam viden zaostanek tehničnega dolga ali zavedanje o dolgu živi
   večinoma v glavah posameznih inženirjev?** Če je pošten odgovor slednje, je to
   največja vrzel, ki jo ta tema priporoča zapreti najprej.

2. **Bi lahko za našo najpomembnejšo postavko dolga strošek popravka in strošek
   nošenja navedli dovolj natančno za pošteno primerjavo z zahtevo po
   funkciji?** Če ne, to vrednotenje skupaj vadite na resnični, trenutni
   postavki.

3. **Kolikšen odstotek inženirske zmogljivosti dejansko gre za sanacijo dolga in
   je bil odstotek določen namenoma ali je preprosto tisto, kar preživi po
   dodelitvi funkcijskega dela?** Poglejte dejanske nedavne sprinte in izračunajte
   pravo številko namesto vtisa.

4. **Je zaostanek dolga razvrščen po pravem poslovnem vplivu ali po tem, katera
   postavka je bila najvztrajneje omenjana ali tam sedi najdlje?** Trenutne
   prednosti navzkrižno preverite s podatki o spreminjanju (tema 4.3) in poglejte,
   ali se ujemajo.

5. **Katere postavke dolga bi morali izrecno sprejeti kot trajne, namesto da
   neomejeno sedijo v dejavnem zaostanku?** Poiščite vsaj eno pravo postavko,
   kjer strošek popravka res presega strošek nošenja, in se pogovorite o njenem
   premiku v izrecno odloženo stanje.

6. **Kako se je zaostanek dolga spremenil v zadnjem letu, raste, se krči ali
   miruje, in ali se trend ujema z intuicijo?** To spremljajte skozi čas namesto
   le enega posnetka; trend je pogosto informativnejši kot absolutna velikost v
   danem trenutku.

## Pogled po sektorjih

**Startup.** Nameren, informiran dolg je na tej stopnji pogosto razumna
strategija: hitra dostava za preverjanje hipoteze z jasnim načrtom za vrnitev k
posameznim bližnjicam, če se izdelek izkaže, je upravičena menjava, ne neuspeh.
Tveganje je, da izgubite sled, katere bližnjice so bile namerne in povratne in
katere so z rastjo zbirke tiho postale trajne, nepreverjene obveznosti.

**Malo podjetje.** Preprost, skupni seznam, tudi neformalen, z znanimi
bližnjicami in grobim stroškom popravka, v tem obsegu navadno zadošča. Glavna
disciplina, vredna sprejema, je občasni pregled seznama, namesto da se tiho
kopiči in z domačnostjo postane neviden.

**Veliko podjetje.** Zaščitena, vnaprej dodeljena zmogljivost za sanacijo tu
šteje najbolj, ker posamična tekma za prednost med dolgom in funkcijami hkrati po
desetinah ekip brez strukturne protiuteži zanesljivo daje prednost funkcijam.
Prakso vrednotenja dolga poenotite po organizaciji, da je postavke mogoče
pošteno primerjati med ekipami pri portfeljskih odločitvah o naložbah.

**Javna uprava.** Dolgoživi sistemi v letih ali desetletjih postopnih, posamično
razumnih sprememb zahtev nabirajo dolg, pogosto sploh brez formalnega
spremljanja, dokler kriza ne izsili zadeve. Ovrednoten, viden zaostanek dolga je
res prepričljivo orodje za utemeljitev proračuna za posodobitev nadzornim
organom, ker nejasno trditev »sistem je star« spremeni v konkretno, stroškovno
ovrednoteno utemeljitev naložbe.

## Primeri

**Veliko podjetje.** Sistem zaračunavanja telekomunikacijskega podjetja je več
kot desetletje nabiral neformalno priznan, nikoli formalno spremljan tehnični
dolg, inženirji pa so na retrospektivah redno navajali, da je »stroj za
zaračunavanje zmeda«, brez nadaljevanja. Nova direktorica inženiringa je od
vsake ekipe zahtevala ovrednoten zaostanek dolga z oceno stroška popravka in
nošenja za vsako postavko in za naprej dodelila fiksnih 15 % inženirske
zmogljivosti za sanacijo dolga. V enem letu je bilo odpravljenih pet postavk z
najvišjim stroškom nošenja, majhen delež vsega zaostanka po številu, stopnja
neuspešnih sprememb (tema 2.10) pri uvajanjih, povezanih z zaračunavanjem, pa se
je merljivo izboljšala, kar je pokazalo nesorazmeren učinek ciljanja postavk z
najvišjim stroškom nošenja namesto obdelave zaostanka v poljubnem vrstnem redu.

**Javna uprava.** Osrednji sistem za obdelavo podatkov državne statistične
agencije, zgrajen pred več kot dvajsetimi leti, kljub razširjenemu neformalnemu
priznanju osebja, da so pomembni deli krhki in slabo razumljeni, ni nikoli imel
formalne ocene dolga. Strukturirana ocena dolga, ki je združila ugotovitve
statične analize, podatke o vročih točkah in pogovore z redkimi preostalimi
inženirji, ki so razumeli najstarejše komponente, je ustvarila ovrednoten,
prednostno urejen zaostanek, ki je neposredno podprl večletno prošnjo za
proračun posodobitve. Ključno je ocena tudi izrecno prepoznala več stabilnih,
redko dotaknjenih starejših komponent kot razumne za pustiti nespremenjene in se
tako izognila nepotrebno širokemu in dragemu popolnemu prepisu v prid ciljni
naložbi v področja, ki so po podatkih nosila najvišji tekoči strošek.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos namernega upravljanja tehničnega dolga je preprečen obrestni strošek:
vsaka neobravnavana bližnjica naredi prihodnje spremembe mejno težje in ta
učinek se brez posega pospešuje, dokler nazadnje ne nastane zbirka, tako krhka,
da tudi preproste spremembe postanejo počasne in tvegane. Zgornji
telekomunikacijski primer donos kaže konkretno: ciljanje majhnega števila postavk
z najvišjim stroškom nošenja je dalo merljivo izboljšanje dostave in kakovosti,
nesorazmerno skromnemu deležu celotnega zaostanka, ki so ga te postavke
predstavljale.

Skupni stroški lastništva so zaščitena zmogljivost za sanacijo, navadno 10 % do
20 % inženirskega časa, kar je resničen, viden strošek, ki kratkoročno tekmuje s
hitrostjo funkcij. Ta strošek se splača plačati, ker nadomestek, neupravljan,
obrestujoč se dolg, sčasoma stane veliko več v upočasnjeni dostavi in višjih
stopnjah napak po vsej zbirki, ne le pri posameznih neobravnavanih postavkah.

## Protivzorci in pasti

- **Brez vidnega, spremljanega zaostanka dolga:** dolg privzeto izgubi tekmo za
  prednost in se nevidno kopiči.
- **Nejasne, neovrednotene trditve o dolgu:** v načrtovanju redko dobro
  tekmujejo s konkretnimi, ovrednotenimi zahtevami po funkcijah.
- **Razvrščanje dolga po starosti ali glasnosti zagovorništva namesto po
  vplivu:** napačno usmeri omejeno zmogljivost za sanacijo.
- **Brez zaščitene zmogljivosti za sanacijo:** odplačevanje se zgodi le odzivno,
  po krizi, namesto kot redna, namerna praksa.
- **Obravnavanje vsega dolga kot enako vrednega popravka:** zapravlja trud na
  postavkah z majhnim vplivom, postavke z visokim stroškom nošenja pa ostanejo
  neobravnavane.
- **Dopuščanje, da dolg neomejeno sedi na dejavnem zaostanku brez odločitve o
  trajnosti:** nakazuje prihodnje delo, ki se nikoli ne bo zgodilo, in gosti pravo
  razvrščanje.

## Model zrelosti

- **Raven 1, Začetek:** O tehničnem dolgu se govori neformalno, brez
  spremljanega zaostanka ali vrednotenja; dosledno izgubi proti funkcijskemu
  delu.
- **Raven 2, Razvoj:** Nekatere ekipe dolg spremljajo neformalno, ni pa
  doslednega vrednotenja, medekipne vidnosti ali zaščitene zmogljivosti za
  sanacijo.
- **Raven 3, Standardizacija:** Po vsej organizaciji obstaja viden, ovrednoten
  zaostanek dolga z dosledno dodeljeno zaščiteno zmogljivostjo za sanacijo.
- **Raven 4, Upravljanje:** Postavke dolga so razvrščene po izmerjenem vplivu
  (strošek nošenja s spreminjanjem), trajno sprejet dolg pa je izrecno
  dokumentiran namesto nejasen.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna, merljiva
  izboljšanja dostave ali kakovosti zaradi ciljne sanacije dolga, upravljanje
  dolga pa je redni, zaupanja vreden vhod v inženirske naložbe ob funkcijskem
  delu.

## Ideje za razpravo

1. Katera je naša trenutno edina postavka dolga z najvišjim stroškom nošenja in bi jo lahko ovrednotili?
2. Kolikšen odstotek zmogljivosti danes dejansko gre za sanacijo dolga?
3. Katero postavko dolga bi morali izrecno sprejeti kot trajno, namesto da nejasno sedi na zaostanku?
4. Je zaostanek dolga v zadnjem letu rasel, se krčil ali miroval?
5. Kaj bi ovrednotena ocena dolga razkrila, česar trenutno neformalno zavedanje ne vidi?

## Ključne ugotovitve

- Tehnični dolg je **obvladljiv kompromis, ne sramotna skrivnost**;
  ovrednotite ga, namesto da ostane nejasna, večno odložena skrb.
- Za vsako postavko **ovrednotite strošek popravka in strošek nošenja**, da
  pošteno tekmuje s funkcijskim delom.
- **Prednosti določite po vplivu** (strošek nošenja s spreminjanjem), ne po
  starosti ali glasnosti zagovorništva.
- Dodelite **zaščiteno, namensko zmogljivost za sanacijo**, določeno vnaprej,
  ker dolg sicer zanesljivo izgubi tekmo postavko za postavko s funkcijami.
- **Nekaj dolga izrecno sprejmite kot trajnega**, kjer strošek popravka presega
  strošek nošenja, namesto da nejasno ostane v dejavnem zaostanku.

## Viri in nadaljnje branje

- Cunningham, Ward, "The WyCash Portfolio Management System" (poročilo o
  izkušnji na OOPSLA, 1992): izvor metafore tehničnega dolga.
- *Managing Technical Debt: Reducing Friction in Software Development*, by
  Philippe Kruchten, Robert Nord, and Ipek Ozkaya (celovita obravnava merjenja
  in upravljanja tehničnega dolga).
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (tehnike sanacije, na katerih na koncu temelji zaostanek dolga).
- *Your Code as a Crime Scene*, by Adam Tornhill (analiza vročih točk kot vhod
  v razvrščanje dolga, tema 4.3).
