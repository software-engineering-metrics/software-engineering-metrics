# 8.2 Pokrajina orodij: graditi ali kupiti

## Pregled in motivacija

Vsaka organizacija, ki uveljavlja napotke te knjige, se prej ali slej sooči s
praktično infrastrukturno odločitvijo: graditi orodja za metrike interno, kupiti
komercialno platformo za inženirsko analitiko ali, v praksi najpogosteje, neko
kombinacijo obojega. Ta tema to odločitev obravnava z isto strogostjo, kot jo
tema 5.5 uporablja pri vsaki drugi inženirski naložbi: s pošteno analizo
stroškov in koristi, lastno obsegu organizacije, obstoječim virom podatkov in
konkretnim metrikam iz knjige, ki jih dejansko nameravate spremljati, namesto s
privzetim odgovorom, ki velja enako ne glede na kontekst.

Trg komercialnih orodij za inženirsko analitiko je precej dozorel in mnoge
platforme zdaj ponujajo solidno, večinoma samodejno instrumentacijo za metrike
DORA (del 2), podatke o pull requestih in pregledih (tema 2.9) in vse pogosteje
infrastrukturo za ankete o izkušnji razvijalcev (tema 3.7). Ta zrelost je
razmerje za mnoge organizacije premaknila k nakupu vsaj temeljne plasti, a ni
odpravila pravih prednosti lastne gradnje za posebne, prilagojene potrebe, zlasti
pri telemetriji izidov, za katero tema 7.4 trdi, da je zdaj nujno središče
programa metrik in ki je pogosto najmanj standardizirana, najbolj organizaciji
lastna kategorija merjenja v knjigi.

Za velike ekipe ima ta odločitev resnične, tekoče posledice za proračun in
inženirsko zmogljivost. Velika podjetja morajo orodja za metrike pogosto
integrirati po res raznoliki pokrajini starih in sodobnih sistemov, kar razmerje
graditi ali kupiti bistveno oblikuje; javne organizacije se pogosto soočajo z
omejitvami naročanja ter zahtevami po suverenosti podatkov ali varnosti, ki
pomembno vplivajo na to, katere komercialne možnosti so sploh izvedljive, in
včasih odločitev nagnejo k lastni gradnji ali k določenim preverjenim
ponudnikom ne glede na to, kaj bi nakazovala sama analiza stroškov in koristi.

## Ključna načela

- **To je redko odločitev vse ali nič.** Večina zrelih programov metrik združuje
  kupljena orodja za dobro standardizirane metrike z lastnimi orodji za
  organizaciji lastno telemetrijo izidov.
- **Kupite za dobro standardizirane, splošno potrebne metrike; gradite za res
  organizaciji lastne.** Metrike DORA in analitika pull requestov so blagovno
  ozemlje; vaše povezovanje s poslovnimi izidi (tema 5.3) običajno ni.
- **Lastništvo in prenosljivost podatkov štejeta enako kot primerjava funkcij.**
  Orodje, ki vaše podatke o metrikah zaklene, je trajno tveganje, ne le
  nevšečnost.
- **Strošek integracije je v analizi graditi ali kupiti pogosto podcenjen,** pri
  obeh možnostih.
- **Omejitve naročanja, varnosti in suverenosti podatkov lahko povozijo čisti
  izračun stroškov in koristi,** zlasti pri javnih organizacijah.

## Priporočila

### Kupite blagovno plast: infrastrukturo za DORA, preglede in ankete

Za družine metrik z zrelimi, splošno dostopnimi komercialnimi orodji,
instrumentacijo metrik DORA (del 2), analitiko pull requestov in pregledov kode
(tema 2.9) in platforme za ankete o izkušnji razvijalcev (tema 3.7), je za
večino organizacij pod določenim obsegom nakup navadno boljša gospodarska
izbira, ker gradnja enakovredne infrastrukture podvaja inženirski trud, v
katerega so mnogi ponudniki že veliko vložili, z omejeno možnostjo pravega
razlikovanja z lastno različico.

### Gradite za res organizaciji lastno telemetrijo izidov

Pri metrikah izidov, za katere tema 7.4 trdi, da naj bodo težišče programa
metrik, povezovanju poslovnih izidov (tema 5.3), prevzemu funkcij, vezanem na
konkreten produkt (tema 5.2), ekonomiki na enoto, vezani na vašo sestavo
stroškov (tema 5.4), so komercialna orodja veliko manj standardizirana in
pogosto poslovne logike in podatkovnega modela organizacije ne zajamejo brez
obsežnega, dragega prilagajanja, ki lahko na koncu stane več kot gradnja
enakovredne zmogljivosti znotraj s popolnim nadzorom nad rezultatom.

### Pred zavezo ponudniku ocenite lastništvo in prenosljivost podatkov

Pred podpisom komercialne pogodbe potrdite, da lahko vse zgodovinske podatke o
metrikah izvozite v uporabni, standardni obliki, in razumite, kaj se zgodi s temi
podatki in njihovo zgodovino, če zamenjate ponudnika ali storitev opustite.
Odnos s ponudnikom, iz katerega je zaradi [zaklenjenosti
podatkov](https://en.wikipedia.org/wiki/Vendor_lock-in) težko izstopiti, je trajno organizacijsko tveganje, ne le
nevšečnost, ocena pa zasluži isto resnost kot vsaka druga pomembna, večletna
infrastrukturna zaveza.

### Strošek integracije realno proračunajte na obeh straneh odločitve

Ne glede na to, ali gradite ali kupite, je strošek integracije, povezovanja
orodja z dejanskim nadzorom različic, CI/CD, sledenjem incidentov in poslovnimi
sistemi, v začetnem načrtovanju obeh poti pogosto podcenjen. V analizi graditi
ali kupiti ga izrecno proračunajte kot ločeno, pomembno postavko, namesto da
predpostavite, da bo komercialno orodje delovalo takoj z minimalno nastavitvijo
ali da je strošek integracije lastne rešitve majhen dodatek k strošku razvoja.

### Omejitve naročanja, varnosti in suverenosti upoštevajte izrecno in zgodaj

Pri javnih in reguliranih velikih organizacijah zahteve po suverenosti podatkov,
potrebe po varnostnem certificiranju in postopki naročanja lahko bistveno zožijo
ali izločijo nekatere komercialne možnosti ne glede na kakovost funkcij in včasih
odločitev nagnejo k lastni gradnji ali manjšemu naboru posebej preverjenih
ponudnikov. Te omejitve prepoznajte izrecno in zgodaj v vrednotenju, namesto da
jih odkrijete šele, ko je v možnost, ki se zaradi razlogov, nepovezanih z
dejansko zmogljivostjo, izkaže za neizvedljivo, že vloženo veliko truda.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Nakup komercialnih orodij | Hitro uvajanje, zrel nabor funkcij, vzdržuje ponudnik | Manj prilagodljivo za organizaciji lastne metrike izidov; možna zaklenjenost |
| Gradnja lastnih orodij | Povsem prilagojeno, popolno lastništvo in nadzor podatkov | Pomembna, tekoča inženirska naložba; podvaja trud pri blagovnih metrikah |
| Hibrid: kupiti blagovno plast, graditi plast izidov | Uravnoteži stroškovno učinkovitost in pravo prilagoditev, kjer največ šteje | Zahteva integracijsko delo za skladno povezavo kupljenih in lastnih komponent |
| Kupiti vse, tudi telemetrijo izidov, z obsežnim prilagajanjem ponudnika | En sam odnos s ponudnikom, morda preprostejše naročanje | Lahko postane enako drago kot gradnja z manj končnega nadzora |

Osrednja napetost je **potreba po prilagoditvi proti strošku razvoja**. Metrike,
ki imajo od prilagoditve največ koristi, telemetrija izidov, vezana na vaše
poslovanje, je tudi najdražje dobro zgraditi; metrike, ki jih je najceneje
kupiti, DORA in analitika pregledov, so hkrati tiste, kjer prava prilagoditev
šteje najmanj. Napetost razrešite z neposrednim ujemanjem odločitve s tem
vzorcem: kupite, kjer vam standardizacija dobro služi, gradite, kjer vaš
konkretni kontekst to res zahteva, in strošek integracije realno proračunajte na
obeh straneh te delitve.

## Vprašanja za razpravo z ekipo

1. **Ali bi pri vsaki družini metrik iz knjige res imeli korist od prilagoditve
   ali bi nam standardizirano komercialno orodje služilo enako dobro?** Izrecno
   preglejte dele 2 do 6 in vsako družino po tem preizkusu razvrstite v stolpec
   kupiti ali graditi.

2. **Smo ocenili možnosti izvoza in prenosljivosti pri trenutnem ali
   potencialnem ponudniku ali predpostavljamo, da bi lahko lahko odšli, če bi
   bilo treba?** To neposredno preverite namesto predpostavljanja; zaklenjenost
   podatkov se pogosto odkrije šele, ko organizacija res poskusi zamenjati.

3. **Je naša prvotna analiza graditi ali kupiti realno upoštevala strošek
   integracije ali se je osredotočila predvsem na licenčnine proti urah
   razvoja?** Ponovno preglejte nedavno odločitev o orodju in preverite, ali je
   bil strošek integracije res ocenjen ali močno podcenjen.

4. **Se soočamo z omejitvami naročanja, varnosti ali suverenosti podatkov, ki bi
   izločile nekatere komercialne možnosti ne glede na kakovost funkcij?** Te
   omejitve izrecno prepoznajte pred, ne po vlaganju večjega truda vrednotenja v
   možnosti, ki se morda izkažejo za neizvedljive.

5. **Je trenutna pokrajina orodij nameren hibrid, ki gradnjo in nakup ujema s
   tem, kje ima vsako smisel, ali se je nabrala z priložnostnimi, posamično
   razumnimi odločitvami skozi čas?** Bodite pošteni glede tega, kateri vzorec
   dejansko opisuje trenutno stanje.

6. **Koliko truda in tveganja bi nas stala današnja zamenjava ponudnika orodij za
   metrike, če bi morali?** To konkretno vprašanje preizkusi dejansko trenutno
   izpostavljenost tveganju zaklenjenosti onkraj tega, kar pogodbeni pogoji
   ponudnika nominalno obljubljajo.

## Pogled po sektorjih

**Startup.** V tem obsegu privzeto kupite blagovna orodja; gradnja lastne
infrastrukture za metrike je redko dobra raba redke zgodnje inženirske
zmogljivosti, ko za metrike DORA in pregledov obstajajo zrele, poceni
komercialne možnosti. Trud za gradnjo prihranite za edino metriko izida (tema
5.3), ki najneposredneje odraža osrednjo vrednost produkta.

**Malo podjetje.** Večina komercialnih orodij se razumno prilega manjšemu obsegu
in je cenovno dostopna manjšim organizacijam; nakup blagovne plasti je skoraj
vedno prava izbira, lastna gradnja pa redko upravičena, dokler organizacija
precej ne zraste in razvije res posebnih potreb.

**Veliko podjetje.** Hibridni pristop te teme si tu zasluži svojo zapletenost:
kupite blagovno plast v obsegu (pogosto s pomembnim pogajalskim vzvodom za
ugodne pogoje) in namerno vlagajte v gradnjo organizaciji lastne plasti
telemetrije izidov, ker zapletenost vaše poslovne logike in podatkovnega modela
v tem obsegu navadno presega, kar splošna komercialna orodja zajamejo brez
obsežnega, dragega prilagajanja.

**Javna uprava.** Postopki naročanja, zahteve po varnostnem certificiranju in
omejitve suverenosti podatkov tu pogosto prevladajo nad čisto primerjavo funkcij
ali stroškov. Deležnike naročanja in varnosti vključite zgodaj v vrednotenje in
bodite pripravljeni, da je lastna gradnja tu res privlačnejša kot v primerljivem
zasebnem sektorju, prav zaradi teh omejitev, ne ker bi bila gradnja sama po sebi
boljša.

## Primeri

**Veliko podjetje.** Programsko podjetje je sprva poskušalo zgraditi povsem
lastno platformo za metrike, ki bi pokrivala vsako družino metrik od dela 2 do
dela 6, večletni trud, ki je porabil veliko inženirske zmogljivosti in pri
standardiziranih metrikah DORA in pregledov še vedno zaostajal za zrelimi
komercialnimi ponudbami. Popravljena strategija je za te blagovne metrike sprejela
komercialno platformo in s tem interni ekipi platforme omogočila, da se
osredotoči izključno na gradnjo povezovanja s poslovnimi izidi in telemetrije
ekonomike na enoto (temi 5.3 in 5.4), res lastnih poslovnemu modelu podjetja, ki
jih nobeno komercialno orodje ne bi ponudilo takoj. Ta hibridni pristop je v
enem letu dal popolnejši, resnično koristnejši program metrik, kot ga je
strategija vse zgraditi sami dosegla po dveh.

**Javna uprava.** Začetno vrednotenje komercialnih platform za inženirsko
analitiko v zvezni agenciji je ugotovilo, da noben ponudnik ne izpolnjuje
zahtev agencije po suverenosti podatkov, ki so zahtevale, da vsi podatki o
inženirskih metrikah ostanejo v določenih, certificiranih vladnih podatkovnih
središčih. Namesto popolne opustitve nakupa je agencija prepoznala manjši
podnabor ponudnikov z vladno certificiranimi možnostmi uvajanja v suvereni oblak
ob skromni cenovni premiji nad standardno komercialno ceno in uspešno uvedla
hibridni program: kupljena orodja za blagovno plast metrik znotraj zahtevane meje
suverenosti in lastno zgrajena orodja za posebne potrebe agencije po telemetriji
izidov za državljane, ki jih noben komercialni ponudnik ni pokrival ne glede na
vprašanja suverenosti.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos namerne, hibridne strategije graditi ali kupiti je izogib obema načinoma
odpovedi, ki ju kažeta primera: zapravljeni, večletni inženirski naložbi v
gradnjo blagovne zmogljivosti, ki na trgu že poceni obstaja, in frustraciji ter
končnemu strošku prilagajanja, ko se res organizaciji lastna potreba tlači v
slabo prilegajoče se komercialno orodje. Zgornji primer velikega podjetja to
kaže konkretno: hibridni pristop je v enem letu dal več prave vrednosti kot
strategija vse zgraditi sami v dveh.

Skupni stroški lastništva za obe poti zajemajo strošek integracije, pogosto
podcenjen, pri kupljenih orodjih pa še tekoči strošek tveganja možne
zaklenjenosti pri ponudniku, razen če je prenosljivost podatkov vnaprej
potrjena in pogodbeno zaščitena. Realno proračunanje obojega, namesto ozke
osredotočenosti na licenčnine ali ure razvoja, da veliko točnejšo sliko skupnih
stroškov katerekoli možnosti.

## Protivzorci in pasti

- **Gradnja lastnih orodij za dobro standardizirane, blagovne metrike:** podvaja
  inženirski trud, v katerega so mnogi ponudniki že veliko vložili.
- **Nakup komercialnih orodij za res organizaciji lastno telemetrijo izidov brez
  predhodnega preverjanja ujemanja:** tvega drago, slabo prilegajoče se
  prilagajanje ali neizpolnjeno potrebo.
- **Brez ocene izvoza in prenosljivosti podatkov pred zavezo ponudniku:** tvega
  trajno, drago zaklenjenost, odkrito šele ob poskusu odhoda.
- **Podcenjevanje stroška integracije na katerikoli strani odločitve:** ustvari
  netočno primerjavo skupnih stroškov in nerealne časovnice.
- **Prezrtje omejitev naročanja, varnosti ali suverenosti do poznega v
  vrednotenju:** zapravi trud na možnosti, ki se iz razlogov, nepovezanih z
  zmogljivostjo, izkažejo za neizvedljive.
- **Obravnavanje kot enotne odločitve vse ali nič:** spregleda hibridni pristop,
  ki se najbolje ujema z dejanskimi, mešanimi potrebami večine organizacij.

## Model zrelosti

- **Raven 1, Začetek:** Odločitve o orodjih so priložnostne brez namerne analize
  graditi ali kupiti ali upoštevanja prenosljivosti podatkov.
- **Raven 2, Razvoj:** Nekaj analize poteka, a je strošek integracije redno
  podcenjen, hibridni pristop pa ni namerno upoštevan.
- **Raven 3, Standardizacija:** Namerna, hibridna strategija graditi ali kupiti
  dosledno ujema blagovne metrike s kupljenimi orodji, organizaciji lastno
  telemetrijo izidov pa z lastnimi.
- **Raven 4, Upravljanje:** Prenosljivost podatkov je za vsa kupljena orodja
  potrjena in pogodbeno zaščitena, omejitve naročanja, varnosti in suverenosti pa
  upoštevane izrecno in zgodaj.
- **Raven 5, Orkestracija:** Pokrajina orodij odraža zrelo, namerno hibridno
  strategijo, redno pregledano z razvojem komercialnih ponudb in potreb
  organizacije, z dokazano vrednostjo kupljenih in zgrajenih komponent.

## Ideje za razpravo

1. Katera trenutna metrika bi imela največ koristi od prilagoditve, ki je zdaj ne dobivamo?
2. Smo potrdili, da bi ob zamenjavi ponudnika lahko izvozili vse zgodovinske podatke o metrikah?
3. Je naša zadnja odločitev o orodju realno upoštevala strošek integracije?
4. Katero omejitev naročanja, varnosti ali suverenosti morda podcenjujemo?
5. Kako bi bila videti namerna hibridna strategija za naš nabor metrik?

## Ključne ugotovitve

- To je redko vse ali nič; večina zrelih programov **združuje kupljena orodja za
  blagovne metrike z lastnimi orodji za organizaciji lastno telemetrijo
  izidov**.
- **Kupite za standardizirane metrike** (DORA, analitika pregledov,
  infrastruktura anket); **gradite za res organizaciji lastno** merjenje izidov.
- Pred zavezo ponudniku ocenite **lastništvo in prenosljivost podatkov**;
  zaklenjenost je trajno tveganje, ne le nevšečnost.
- **Realno proračunajte strošek integracije** na obeh straneh odločitve; pogosto
  je podcenjen.
- **Omejitve naročanja, varnosti in suverenosti** lahko povozijo čisti izračun
  stroškov in koristi, zlasti pri javnih organizacijah.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (družine metrik, na katere se uporablja analiza
  graditi ali kupiti te teme).
- *Cloud FinOps*, by J.R. Storment and Mike Fuller (načela analize stroškov,
  uporabna pri odločitvah o naložbah v orodja).
- Okvir FinOps fundacije FinOps Foundation, [finops.org](https://www.finops.org/) (napotki
  praktikov za vrednotenje in upravljanje stroškov oblaka in orodij SaaS).
- Dokumentacija ameriškega programa Federal Risk and Authorization Management
  Program (FedRAMP): verodostojni napotki za varnost in suverenost vladnih
  oblačnih orodij.
