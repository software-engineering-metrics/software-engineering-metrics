# 5.2 Metrike prevzema in uporabe funkcij

## Pregled in motivacija

**Prevzem funkcije** meri, ali ljudje, za katere je funkcija nastala, z njo
dejansko delajo, v kolikšni meri in ali ta raba traja skozi čas. V zelo
neposrednem pomenu je to preizkus resničnosti za vse, kar merijo deli 2 do 4 te
knjige: organizacija lahko pogosto uvaja, vzdržuje odlično izkušnjo razvijalcev
in dostavlja brezhibno testirano kodo ter še vedno gradi stvari, ki jih nihče ne
želi. Podatki o prevzemu so kraj, kjer inženirska organizacija ugotovi, ali se
njen izložek sploh povezuje s kakšnim pravim izidom, natanko razlikovanje vhod,
izložek, izid iz teme 1.3, uporabljeno na najkonkretnejšem primeru v tej knjigi:
določeni, dostavljeni funkciji.

Osrednja skrb te teme je, da je podatke o prevzemu, bolj kot skoraj katerokoli
drugo družino metrik v knjigi, lahko meriti tako, da laskajo namesto
informirajo. Funkcija lahko kaže impresiven začetni prevzem zgolj zaradi
radovednosti ali prisilne izpostavljenosti (pojavno okno, ki se prikaže, ne glede
na to, ali ga uporabnik želi), medtem ko prava, trajna dostava vrednosti,
merjena po tem, ali ljudje ob zbledeli novosti funkcijo še uporabljajo, pove
povsem drugo zgodbo. Razlikovanje pravega prevzema od začasnega skoka je
osrednji tehnični izziv te teme, napaka pri njem pa organizacije redno vodi v
slavljenje funkcij, ki tiho spodletijo, in opuščanje tistih, ki so šele začele
najti svoje občinstvo.

Za velike ekipe so podatki o prevzemu funkcij tisto, kar prednostno razvrščanje
na časovnici utemelji z dokazi namesto s tem, kdo najbolj prepričljivo zagovarja
delo svoje ekipe. Velika podjetja z velikimi portfelji izdelkov potrebujejo
podatke o prevzemu, da ugotovijo, katere naložbe si služijo mesto; javne
organizacije, ki gradijo digitalne storitve za državljane, jih potrebujejo za
dokaz, da je javna naložba ustvarila storitve, ki jih ljudje uporabljajo, ne le
storitve, ki tehnično obstajajo.

## Ključna načela

- **Začetni in trajni prevzem sta različna signala.** Skok iz radovednosti ali
  prisilne izpostavljenosti ni isto kot prava, trajna dostava vrednosti.
- **Prevzem merite glede na občinstvo, za katero je nastal,** ne brez
  razlikovanja glede na vso bazo uporabnikov.
- **Funkcija z nizkim prevzemom ni samodejno neuspeh.** Morda je slabo
  izsledljiva, slabo ciljana ali preprosto nova; preiščite, preden sklepate.
- **Ohranjanje rabe šteje več kot en posnetek prevzema.** Spremljajte, ali se
  ljudje, ki so funkcijo preizkusili, k njej vračajo.
- **Podatki o prevzemu so izpostavljeni izigravanju s prisilno izpostavljenostjo
  ali temnimi vzorci.** Številka, napihnjena s tem, da se funkciji ni lahko
  izogniti, ni pristen signal.

## Priporočila

### Ločite začetni preizkus od trajne ohranitve

Spremljajte dve ločeni številki: odstotek ciljnega občinstva, ki funkcijo vsaj
enkrat preizkusi (začetni prevzem), in odstotek, ki jo po smiselnem obdobju,
denimo štirih ali osmih tednih, še uporablja (ohranjen prevzem). Funkcija z
visokim začetnim preizkusom in nizko ohranitvijo nakazuje, da je odkrivnost
delovala, a funkcija sama ni prinesla dovolj vrednosti, da bi se ljudje vračali,
zelo drugačna diagnoza in zelo drugačen popravek kot nizek začetni preizkus z
visoko ohranitvijo, ki nakazuje res dragoceno funkcijo, za katero ne ve dovolj
ljudi.

### Pred merjenjem prevzema natančno določite ciljno občinstvo

Prevzem, merjen glede na vso bazo uporabnikov, lahko zavaja, če je bila funkcija
mišljena le za določen segment: funkcija za skrbnike v podjetjih, merjena glede
na pretežno posamične uporabnike, bo vedno videti s porazno nizkim prevzemom, ne
glede na to, kako dobro služi tistim, za katere je nastala. Ciljno občinstvo
izrecno določite pred lansiranjem in prevzem merite glede na ta konkretni
imenovalec, ne na skupno število uporabnikov.

### Nizek prevzem preiščite, preden sklepate, da je funkcija spodletela

Nizka številka prevzema ima več možnih vzrokov, ki kličejo po zelo različnih
odzivih: funkcija res ni dragocena, funkcija je dragocena, a slabo izsledljiva
(uporabniki ne vedo, da obstaja), funkcija je dragocena, a slabo pojasnjena
(uporabniki jo vidijo, a ne razumejo namena), ali pa je merilno okno preprosto
prekratko, da bi počasneje prevzeta funkcija že našla občinstvo. Preden se
odločite za nadaljnjo naložbo, preoblikovanje ali opustitev, preiščite, kaj od
tega velja.

### Pazite na prevzem, napihnjen s prisilno izpostavljenostjo ali [temnimi vzorci](https://en.wikipedia.org/wiki/Dark_pattern)

Številka prevzema, ki jo poganja to, da se funkciji težko izogne, vsiljiv
uvajalni potek, okno, ki ga mora uporabnik zapreti, privzeta nastavitev, ki jo je
težko spremeniti, ne meri prave dostave vrednosti in slavljenje take številke,
kot da bi jo merila, ponovi vzorec izigravanja z nadomestkom iz teme 1.2 v
produktni obliki. Surove številke prevzema, kjer je izvedljivo, parite s
signalom zadovoljstva ali signalom v slogu Net Promoter za konkretno funkcijo,
da se prisilna izpostavljenost, ki ne preide v pravo zadovoljstvo, ujame namesto
slavi.

### Trende prevzema povežite s konkretnimi produktnimi in inženirskimi odločitvami

Ko prevzem nepričakovano zraste ali pade, spremembo izsledite do konkretne
odločitve, spremembe vmesnika, spremembe privzetih nastavitev, trženjske akcije,
izboljšanja ali poslabšanja zmogljivosti, namesto obravnavanja premika kot
nepojasnjene skrivnosti. To podatke o prevzemu poveže z uporabnim produktnim in
inženirskim učenjem in sklene zanko med konkretno spremembo in njenim izmerjenim
učinkom na dejansko rabo.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Merjenje glede na vso bazo uporabnikov | Preprosto, en imenovalec | Zavajajoče pri funkcijah za določen segment |
| Merjenje glede na določeno ciljno občinstvo | Pošten, točen odraz namenjenega dosega | Zahteva namerno določitev občinstva pred lansiranjem |
| Samo začetni preizkus | Hiter signal, na voljo takoj po lansiranju | Ne pove, ali funkcija daje trajno vrednost |
| Začetni preizkus in ohranitev | Loči radovednost od prave vrednosti | Treba čakati (tedne), preden nastane celotna slika |

Osrednja napetost je **hitrost proti poštenosti**. Podatki o začetnem preizkusu
so na voljo skoraj takoj po lansiranju in zadostijo organizacijskemu pritisku po
zgodnjem poročanju, a sami ne morejo ločiti radovednosti ali prisilne
izpostavljenosti od prave, trajne vrednosti. Napetost razrešite tako, da podatke
o začetnem preizkusu sporočite zgodaj in jasno označene kot začasne ter se javno
zavežete k nadaljnjemu branju ohranitve po fiksnem, vnaprej določenem roku, da
zgodnje navdušenje ne okosti v nepreverjeno zgodbo o uspehu, preden pravi signal
sploh nastane.

## Vprašanja za razpravo z ekipo

1. **Za našo zadnjo dostavljeno funkcijo poznamo začetni preizkus in ohranjeno
   rabo ločeno ali le eno združeno številko?** Če obstaja le združena, ta vrzel
   skriva natanko razlikovanje radovednosti od vrednosti, ki ga ta tema
   obravnava kot osrednjega.

2. **Je bilo ciljno občinstvo funkcije izrecno določeno pred lansiranjem in ali
   prevzem merimo glede na to skupino?** Preverite, ali trenutni imenovalec
   ustreza tistim, za katere je funkcija res nastala, ali ga razredči nepomembna
   širša populacija.

3. **Pri funkciji z nizkim prevzemom smo preiskali, kateri od več možnih
   vzrokov, majhna vrednost, slaba odkrivnost, slaba razlaga, premalo časa,
   dejansko velja?** Ta konkretni diagnostični seznam preglejte za pravo,
   trenutno funkcijo z nizkim prevzemom, namesto privzetega »očitno ni
   dragocena«.

4. **Je kateri del sporočene številke prevzema napihnjen s prisilno
   izpostavljenostjo, vsiljivo privzeto nastavitvijo ali oknom, ki ga je treba
   zapreti, namesto pravo, prostovoljno rabo?** Bodite pošteni; to je pogost in
   lahek vzorec, zlasti pod pritiskom za zgodnje pozitivne rezultate.

5. **Ko se je prevzem funkcije bistveno premaknil, smo ta premik izsledili do
   konkretne spremembe?** Če je odgovor navadno »nismo prepričani«, ta vrzel
   omejuje, koliko se organizacija iz lastnih podatkov o prevzemu res lahko
   nauči.

6. **Ali številke prevzema parimo s kakšnim signalom zadovoljstva za isto
   funkcijo ali spremljamo le surovo rabo?** Visok prevzem z nizkim
   zadovoljstvom je opozorilo, ki ga sama surova raba povsem spregleda.

## Pogled po sektorjih

**Startup.** Prevzem funkcij je pogosto edini najpomembnejši signal mladega
podjetja, tesno vezan na ujemanje izdelka in trga. Od prvega lansiranja
spremljajte posebej ohranitev, ne le začetni preizkus, ker je ločevanje prave
vrednosti od zgodnje radovednosti ključno, ko je preživetje podjetja morda
odvisno od pravilne diagnoze.

**Malo podjetje.** Večina analitičnih platform osnovne podatke o rabi poroča ob
minimalni pripravi; glavna disciplina je jasno določiti ciljno občinstvo pred
merjenjem, namesto poročanja prevzema glede na vso bazo strank ne glede na to,
za koga je funkcija nastala.

**Veliko podjetje.** Podatki o prevzemu so v tem obsegu bistveni za pošteno, na
dokazih utemeljeno razvrščanje prednosti po velikem portfelju, disciplina
ločevanja začetnega preizkusa od trajne ohranitve pa tu šteje še bolj, ker dovolj
velika baza uporabnikov skoraj vsako lansiranje, ne glede na pravo vrednost,
obdari z impresivnim začetnim skokom.

**Javna uprava.** Prevzem digitalne storitve za državljane je neposredna,
konkretna mera, ali je javna naložba prešla v pravo javno korist, in je pred
nadzornim organom pogosto veliko prepričljivejša metrika od štetja dostave ali
dejavnosti. Prevzem merite glede na populacijo, za katero je storitev res
nastala, in bodite pošteni glede ovir (digitalna pismenost, dostop, ozaveščenost),
ki lahko pojasnijo nizek prevzem onkraj zasnove storitve.

## Primeri

**Veliko podjetje.** Programsko podjetje za vodenje projektov je lansiralo novo
funkcijo sodelovalnega urejanja in slavilo impresivno 60-odstotno stopnjo
začetnega preizkusa v prvih dveh tednih. Nadaljnje branje ohranitve po osmih
tednih je pokazalo, da le 8 % začetnih preizkuševalcev funkcijo še redno
uporablja, in razkrilo, da je visoko stopnjo preizkusa skoraj povsem poganjal
opazen, težko zavrniti uvajalni namig namesto prave, trajne zainteresiranosti.
Preiskava kakovostnih povratnih informacij zgodnjih preizkuševalcev, ki so
funkcijo opustili, je razkrila konkretno, popravljivo težavo uporabnosti,
neintuitiven vzorec interakcije, ki ga je ciljna prenova odpravila, ohranjena
raba pa se je po popravku skoraj potrojila, čeprav ni nikoli dosegla
zavajajoče visoke začetne številke.

**Javna uprava.** Državna služba za zaposlovanje je lansirala novo spletno orodje
za iskanje dela, sprva poročala prevzem glede na vso registrirano bazo
uporabnikov agencije in dobila porazno nizek odstotek, ki je ogrožal nadaljnje
financiranje programa. Popravljena analiza, ki je prevzem merila posebej glede na
podskupino registriranih, ki dejavno iščejo delo v ciljnih panogah orodja,
dejansko namenjeno občinstvo, je pokazala bistveno višjo in točnejšo stopnjo
prevzema. Skupaj s ciljno akcijo prav za to določeno občinstvo in poznejšim
branjem ohranitve z močno trajno rabo med uporabniki si je program zagotovil
nadaljnje financiranje na podlagi popravljene, pošteno ciljane metrike namesto
zavajajoče razredčene izvirne.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos strogega merjenja prevzema funkcij je na dokazih utemeljena naložba na
časovnici: organizacija, ki zna ločiti pravo, ohranjeno vrednost od začetnega
preizkusa iz radovednosti, lahko samozavestno vlaga naprej v funkcije, ki res
delujejo, in trud preusmeri stran od tistih, ki ne, namesto lova na zavajajoči
začetni skok ali prezgodnjega opuščanja res dragocene, a počasi odkrite
funkcije.

Skupni stroški lastništva so večinoma analitična instrumentacija, navadno že na
voljo v večini sodobnih platform za produktno analitiko, ter disciplina
izrecne določitve ciljnih občinstev in zaveze k nadaljnjim branjem ohranitve
namesto ustavitve pri zgodnjem, nepopolnem signalu. Ta disciplina stane malo in
preprečuje veliko dražjo napako napačnega branja lažnega uspeha ali lažnega
neuspeha.

## Protivzorci in pasti

- **Poročanje le o začetnem preizkusu, nikoli o ohranitvi:** ne loči
  radovednosti ali prisilne izpostavljenosti od prave, trajne vrednosti.
- **Merjenje prevzema glede na napačen imenovalec:** razredči ali napihne
  signal pri funkcijah za določen segment občinstva.
- **Sklep, da je funkcija spodletela, brez preiskave konkretnega vzroka** nizkega
  prevzema: tvega opustitev res dragocene, a slabo odkrite ali slabo časovno
  umeščene funkcije.
- **Slavljenje prevzema, napihnjenega s prisilno izpostavljenostjo ali temnimi
  vzorci:** produktni primer izigravanja z nadomestkom iz teme 1.2.
- **Nikoli izsleditev premikov prevzema do konkretnih odločitev:** omejuje
  učenje organizacije iz lastnih podatkov.
- **Spremljanje rabe brez parnega signala zadovoljstva:** spregleda primer, ko
  visoka raba sobiva z majhno pravo vrednostjo ali zadovoljstvom.

## Model zrelosti

- **Raven 1, Začetek:** Prevzem se ne meri ali se poroča le ena zgodnja,
  neohranjena številka preizkusa.
- **Raven 2, Razvoj:** Nekaj spremljanja prevzema obstaja, a ciljna občinstva niso
  natančno določena in ohranitev se meri nedosledno.
- **Raven 3, Standardizacija:** Začetni preizkus in ohranjen prevzem se za vsako
  večjo funkcijo dosledno spremljata glede na natančno določeno ciljno občinstvo.
- **Raven 4, Upravljanje:** Funkcije z nizkim prevzemom se sistematično
  preiskujejo glede konkretnega temeljnega vzroka pred odločitvijo o prenovi ali
  opustitvi; prevzem se pari s podatki o zadovoljstvu.
- **Raven 5, Orkestracija:** Podatki o prevzemu neposredno in redno informirajo
  prednosti na časovnici in naložbe, organizacija pa premike prevzema samozavestno
  izsledi do konkretnih produktnih in inženirskih odločitev.

## Ideje za razpravo

1. Pri kateri nedavni funkciji sta začetni preizkus in ohranjeni prevzem povedala zelo različni zgodbi?
2. Je bilo ciljno občinstvo naše zadnje funkcije natančno določeno pred lansiranjem ali šele potem?
3. Katera funkcija z nizkim prevzemom zasluži pošteno preiskavo temeljnega vzroka, preden odločimo o njeni usodi?
4. Je kateri del trenutnega poročanja o prevzemu napihnjen s prisilno izpostavljenostjo?
5. Kaj bi parjenje prevzema z zadovoljstvom razkrilo o naši najbolj uporabljani funkciji?

## Ključne ugotovitve

- Ločite **začetni preizkus od trajne ohranitve**; skok iz radovednosti ali
  prisilne izpostavljenosti ni prava, trajna vrednost.
- Prevzem merite glede na **natančno določeno ciljno občinstvo**, ne nepomembno
  širšo bazo uporabnikov.
- **Konkretni vzrok** nizkega prevzema preiščite, preden sklepate o neuspehu;
  več zelo različnih vzrokov kliče po zelo različnih odzivih.
- Pazite na prevzem, **napihnjen s prisilno izpostavljenostjo ali temnimi
  vzorci**, in ga parite s **signalom zadovoljstva**, da to ujamete.
- **Premike prevzema izsledite do konkretnih odločitev**, da podatke spremenite v
  pravo učenje organizacije.

## Viri in nadaljnje branje

- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (uporabne proti
  nečimrnim metrikam, uporabljeno na podatkih o rabi izdelka).
- *Continuous Discovery Habits*, by Teresa Torres (povezovanje produktnih
  odločitev z dokazi o izidih za stranke, vključno s podatki o prevzemu).
- *Hooked: How to Build Habit-Forming Products*, by Nir Eyal (ohranjanje in
  oblikovanje navad ter etična meja med pravo vrednostjo in temnimi vzorci).
- *Measure What Matters*, by John Doerr (zastavljanje ciljev po izidih,
  uporabno pri postavljanju ciljev prevzema).
