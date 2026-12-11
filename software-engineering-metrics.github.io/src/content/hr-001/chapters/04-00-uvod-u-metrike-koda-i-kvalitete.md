# 4.0 Uvod u 4. dio: Metrike koda i kvalitete

Dijelovi 2 i 3 mjerili su kako se rad kreće i kako stoje ljudi koji ga proizvode. Ovaj dio okreće se samom artefaktu: kodu i onome što metrika može i ne može reći o njegovoj kvaliteti. Metrike kvalitete koda imaju najdužu povijest od svih obitelji metrika u ovoj knjizi, ciklomatska složenost datira iz 1976., i najdužu povijest zlouporabe koja joj odgovara. Ovaj dio tu povijest shvaća ozbiljno: svaka tema imenuje istinski koristan signal uz specifičan, dobro dokumentiran način na koji se taj signal igra čim postane cilj.

Zajednička nit koja povezuje ovih šest tema jest da nijedna pojedinačna metrika koda sama ne hvata kvalitetu, a nekoliko najpopularnijih aktivno zavodi kad se slijedi izolirano. Visok postotak pokrivenosti testovima može koegzistirati s testovima koji ne provjeravaju ništa smisleno. Niska ocjena složenosti može koegzistirati s kodom koji je tehnički jednostavan ali konceptualno nekoherentan. Teme ovog dijela svaka uparuju svoju naslovnu metriku s komplementarnom provjerom koja hvata njezinu specifičnu slijepu točku: složenost s kontekstom održivosti, pokrivenost s mutacijskim testiranjem, promjene (churn) s analizom žarišta, statičku analizu s ljudskom prosudbom i tehnički dug s prioritiziranim otklanjanjem umjesto sve većeg, nevoljenog backloga.

Za velike timove metrike koda i kvalitete su ono što omogućuje upravljanje kodnom bazom prevelikom da bi je ijedna osoba držala u glavi. Tim od pet ljudi može se osloniti na zajedničko prešutno znanje o tome koji su dijelovi sustava krhki; organizacija od petsto inženjera koja obuhvaća desetke usluga treba instrumentirane signale da tu krhkost pronađe sustavno. Poduzeća i vladine organizacije, koje često nose kodne baze mjerene desetljećima, a ne godinama, oslanjaju se na metrike ovog dijela da prioritiziraju gdje će ograničeno ulaganje u održavanje najviše koristiti.

## Teme u ovom dijelu

- **4.1 Metrike složenosti koda:** Ciklomatska složenost i njezini srodnici, što zaista predviđaju i njihov dobro dokumentiran rizik igranja.
- **4.2 Pokrivenost testovima i učinkovitost testova:** Zašto sam postotak pokrivenosti govori manje nego što se čini i kako mutacijsko testiranje zatvara jaz.
- **4.3 Promjene koda (churn) i analiza žarišta:** Pronalaženje specifičnog, malog dijela kodne baze odgovornog za nesrazmjeran udio grešaka i troška održavanja.
- **4.4 Statička analiza i metrike mirisa koda:** Automatizirani signali kvalitete koda, njihova stvarna vrijednost i ograničenja naspram ljudske prosudbe.
- **4.5 Mjerenje tehničkog duga:** Pretvaranje nevidljive, neformalno raspravljane obveze u vidljiv, prioritiziran, upravljiv portfelj.
- **4.6 Metrike dokumentacije i znanja:** Mjerenje pomaže li dokumentacija zaista, a ne samo postoji li.

## Kako su ove teme povezane

Ovih šest tema gradi se od najmanje jedinice koda prema van. Tema 4.1 počinje na razini jedne funkcije ili metode; tema 4.2 pita provjeravaju li testovi zaista ponašanje te jedinice; tema 4.3 zumira van da nađe koje datoteke i moduli kroz cijelu kodnu bazu zaslužuju pažnju prvi; tema 4.4 dodaje sloj automatiziranih alata koji kontinuirano skenira sve to; tema 4.5 pretvara nakupljene nalaze svih četiriju u upravljan, prioritiziran backlog umjesto raspršene, nerješavane brige; a tema 4.6 zatvara dio mjerenjem je li znanje potrebno za sigurno održavanje svega ovoga zaista dokumentirano i pronalazljivo.

Ovaj dio izravno se vraća na metrike stabilnosti iz 2. dijela: stopa neuspjeha promjena (tema 2.10) je, većim dijelom, nizvodna posljedica kvalitete koda koju ovaj dio mjeri uzvodno. Povezuje se i naprijed na metrike proizvoda iz 5. dijela, jer se pobjegle greške (tema 5.1) često mogu pratiti do upravo onih žarišta složenosti i jazova pokrivenosti koje je ovaj dio izgrađen izvući prije nego uopće stignu u produkciju.
