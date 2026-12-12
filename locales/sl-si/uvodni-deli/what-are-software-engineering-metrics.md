# Kaj so metrike programskega inženirstva?

[Metrike programskega inženirstva](https://en.wikipedia.org/wiki/Software_metric)
so količinske mere za vrednotenje, spremljanje in izboljševanje kakovosti,
učinkovitosti in vpliva procesov, produktov in ekip razvoja programja. Dobro
uporabljene delujejo kot sistemska diagnostična orodja: razkrivajo operativna
ozka grla, utemeljujejo odpravo tehničnega dolga in usklajujejo inženirsko
dejavnost s konkretnimi poslovnimi izidi. Slabo uporabljene popačijo vedenje,
škodijo zaupanju in nagrajujejo prav napačne stvari.

Ta knjiga obstaja, ker večina ekip seže po metrikah, preden se odloči, *čemu*
metrika sploh služi. Nadzorna plošča se napolni z vsem, kar je lahko prešteti,
vodstvo začne spraševati »je ta številka gor ali dol«, in v četrtletju ekipa
optimizira številko namesto izida, ki naj bi ga predstavljala. Ta odpoved ima
ime, [Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law): ko mera
postane cilj, preneha biti dobra mera. Vsaka tema v knjigi je napisana s tem
zakonom za hrbtom.

## Dva temeljna okvira

Panoga se je v veliki meri zedinila o dveh raziskovalno podprtih okvirih za
merjenje inženirske dostave in zdravja ekip.

**[Metrike DORA](https://dora.dev/guides/dora-metrics/)** (programa DevOps
Research and Assessment) merijo pretočnost in stabilnost sistema: pogostost
uvajanja, lead time za spremembe, stopnjo neuspešnih sprememb in čas okrevanja
po neuspelem uvajanju. Del 2 knjige vse štiri obravnava v posebni referenčni
temi ob okviru Flow, ki ga uporablja za širše urejanje metrik dostave in toka,
ker DORA dobro meri mehaniko cevovoda, o tem, kakšna vrednost po njem teče, pa
ne pove nič.

**[Okvir SPACE](https://queue.acm.org/detail.cfm?id=3454124)**, ki so ga
ustvarili raziskovalci pri Microsoftu, GitHubu in Univerzi v Viktoriji, surovo
pretočnost uravnoteži z izkušnjo razvijalcev po petih razsežnostih:
zadovoljstvo in dobro počutje, uspešnost, dejavnost, komunikacija in
sodelovanje ter učinkovitost in tok. Del 3 ga obravnava poglobljeno.

Poleg teh dveh okvirov ekipe spremljajo lokalne metrike po področjih: metrike
kode in kakovosti (del 4), produktne in poslovne metrike (del 5) ter metrike
zanesljivosti, delovanja in varnosti (del 6). Del 7 obravnava že potekajoč
premik: orodja generativne UI so surovi izložek kode naredila skoraj
brezplačen, zato več metrik, na katere se je panoga zanašala desetletje, ne
pomeni več tega, kar je.

## Komu je namenjena

Primarno občinstvo so ljudje, ki izbirajo, kaj ekipa meri in zakaj: inženirski
vodje, višji in glavni inženirji, ekipe platforme in DevOps ter vodje programov
in produktov, ki prvič gradijo nadzorno ploščo ali kazalnik metrik ali
popravljajo takšnega, ki je začel popačiti vedenje. Sekundarno občinstvo je
vsak inženir, ki želi razumeti, zakaj organizacija spremlja to, kar spremlja, in
kako ugovarjati, ko je metrika zlorabljena.

## Kako jo brati

Začnite tukaj, nato preberite [uvod](introduction.md) o zgradbi knjige ali
skočite neposredno na [kazalo](table-of-contents.md). Vsaka tema stoji
samostojno: najprej navede načela, daje konkretna priporočila, poimenuje, kako
se obravnavana metrika izigra, in se konča z modelom zrelosti, vprašanji za
razpravo in viri. Knjige vam za uporabo ni treba prebrati od začetka do konca.
