# 3.3 Metrike učinka i zamjene za ishod

## Pregled i motivacija

**Učinak** (performance), slovo P u SPACE-u (tema 3.1), dimenzija je koja se najčešće brka s aktivnošću, a upravo je sprječavanje te zabune razlog zašto ova tema postoji. Učinak pita je li rad inženjera ili tima zaista proizveo dobar [ishod](https://en.wikipedia.org/wiki/Outcome_(probability)): značajku koja je isporučena i radi, sustav koji je ostao pouzdan, promjenu koja je pomaknula poslovnu ili korisničku metriku u pravom smjeru. Aktivnost (tema 3.4) pita samo koliko se kretanja dogodilo. Tim može biti vrlo aktivan a slabog učinka, isporučujući stalno male promjene koje nikad ne pomiču ishod, a obratno je jednako moguće: tim koji rijetko isporučuje ali čije promjene pouzdano sjednu točno kako treba.

Teškoća ove dimenzije je što se ishod često ne može pripisati jednoj osobi ili čak jednom timu; softverski ishodi nastaju iz suradnje, iz odluka donesenih mjesecima ranije od ljudi koji su u međuvremenu prešli na druge projekte, iz tržišnih uvjeta koje nijedan inženjer ne kontrolira. Istraživači SPACE-a bili su izričiti: učinak treba mjeriti na razini sustava ili tima koristeći više konvergentnih signala, a ne svoditi na jedan broj i svakako ne pripisivati pojedinačnom inženjeru izolirano. Ova tema uzima tu smjernicu ozbiljno i pripisivanje učinka pojedincu tretira kao zamku koje se treba aktivno klonuti, a ne prečac kojim se ide kad je zgodno.

Za velike timove ispravno mjerenje učinka je ono što razlikuje program metrika koji zaista poboljšava ishode od onog koji samo nagrađuje vidljivu zauzetost. Poduzeća koja uspoređuju učinak kroz mnoge timove trebaju signale koji se odupiru igranju kroz sirovi volumen izlaza; vladine organizacije koje opravdavaju ulaganje u tehnologiju nadzornim tijelima moraju pokazati da je inženjerski trud proizveo stvarne ishode, a ne samo isporučene artefakte, što je upravo načelo ishodi-ispred-izlaza iz teme 1.3 primijenjeno na ovu specifičnu dimenziju.

## Ključna načela

- **Učinak mjeri je li rad proizveo dobar ishod, a ne koliko se rada dogodilo.** To je temeljna razlika u odnosu na dimenziju aktivnosti.
- **Koristite više konvergentnih signala, nikad jedan broj učinka.** Nijedna pojedinačna zamjena nije dovoljno pouzdana da stoji sama.
- **Mjerite na razini tima ili sustava.** Pripisivanje ishoda pojedincu obično je nepouzdano i poziva upravo na igranje protiv kojeg ova knjiga upozorava kroz cijelo vrijeme.
- **Kvaliteta je dio učinka, a ne zasebna briga.** Rad koji je isporučen ali je nešto drugo pokvario nije zaista dobro djelovao.
- **Signal učinka bez pridružene odluke je dekoracija**, upravo prema općem načelu teme 1.1 primijenjenom na ovu dimenziju.

## Preporuke

### Kombinirajte nekoliko konvergentnih signala umjesto jedne ocjene učinka

Crpite dokaze o učinku iz više izvora: stopa neuspjeha promjena (tema 2.10) i stopa bijega grešaka (tema 5.1) za kvalitetu, ishodi postavljanja vezani uz stvarno usvajanje značajki (tema 5.2) za to je li rad bio važan i kvalitativna procjena kolega ili menadžera o doprinosu tima strateškim ciljevima za kontekst koji čista metrika ne može uhvatiti. Nijedan od ovih sam nije pouzdan; zajedno, kad konvergiraju na isti zaključak, daleko su pouzdaniji od bilo kojeg pojedinog broja.

### Mjerite na razini tima, oduprite se pripisivanju pojedincu

Softverski ishodi rijetko su proizvod rada jedne osobe; nastaju iz dizajnerskih odluka, povratnih informacija pregleda, prethodnog rada ljudi koji su možda u međuvremenu napustili tim i suradnje preko granica. Pripisivanje ishoda jednom inženjeru obično je lažna preciznost koja ignorira tu stvarnost i stvara snažan poticaj pojedincima da štite zasluge umjesto da slobodno surađuju, upravo vrsta izobličenja poticaja protiv koje upozorava tema 1.2.

### Ugradite kvalitetu izravno u definiciju učinka

Značajka koja je isporučena na vrijeme ali uzrokuje val produkcijskih incidenata nije dobro djelovala, iako bi je naivan pogled samo na izlaz brojio kao isporučenu. Ugradite stopu neuspjeha promjena, stopu bijega grešaka i podatke o incidentima nakon izdanja izravno u način na koji procjenjujete učinak, umjesto da kvalitetu tretirate kao zasebnu, nepovezanu brigu mjerenu samo u 4. i 6. dijelu ove knjige.

### Koristite podatke o učinku za informiranje odluka o ulaganju i procesu, a ne za rangiranje pojedinaca

Produktivna uporaba podataka o učinku je odlučivanje gdje dalje ulagati (tim koji dosljedno isporučuje snažne ishode zaslužuje više resursa i autonomije) i gdje istražiti (tim čiji rad dosljedno ne sjeda zaslužuje pomoć, a ne krivnju, prema dijagnostičkom okviru teme 1.1). Natjecateljsko rangiranje pojedinaca ili timova na podacima o učinku poziva upravo na igranje i štetu moralu protiv kojih ova knjiga upozorava i rijetko proizvodi bolje ishode od dijagnostičke uporabe.

### Budite iskreni o granicama pripisivanja, posebno za platformske i omogućavajuće timove

Timovi koji grade zajedničku infrastrukturu, interne alate ili platformske mogućnosti (tema o platformskom inženjerstvu u srodnoj knjizi `software-engineering-guide` to izravno pokriva) često imaju doprinos ishodima udaljen nekoliko koraka od bilo koje pojedinačne metrike okrenute kupcu. Mjerite učinak tih timova kroz njihov učinak na timove koje omogućuju, usvajanje njihove platforme, smanjenje trenja koje prijavljuju timovi korisnici, umjesto forsiranja neprikladne metrike izravnog ishoda na rad koji je po prirodi neizravan.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Jedna ocjena učinka po timu | Jednostavno za predstaviti i usporediti | Lažna preciznost; skriva koji je temeljni signal zaista pokrenuo ocjenu |
| Više konvergentnih signala | Pouzdanije, odupire se igranju jedne metrike | Teže sažeti u jedan broj; traži više konteksta za tumačenje |
| Mjerenje učinka na razini tima | Odgovara načinu na koji softverski ishodi zaista nastaju | Ne može izravno odgovoriti na pitanja o doprinosu pojedinca |
| Pripisivanje učinka na razini pojedinca | Izgleda izravnije djelotvorno za ocjenjivanje | Obično lažna preciznost; snažan rizik igranja i zaštite zasluga |

Središnja napetost je **preciznost naspram iskrenosti**. Jedan broj učinka po timu, ili još gore, po pojedincu, lako je usporediti i rangirati, ali ta je preciznost obično lažna, skrivajući stvarnu nesigurnost o pripisivanju i kvaliteti iza urednog izgleda brojke. Riješite napetost prihvaćanjem manje urednog, višesignalnog prikaza kao iskrenog i opiranjem pritisku vodstva ili procesa ocjenjivanja učinka da se sve ponovno sažme u jedan, lažno precizan rezultat.

## Pitanja za raspravu s timom

1. **Kombinira li naše trenutno mjerenje učinka više konvergentnih signala ili se oslanja na jedan broj koji izgleda preciznije nego što zaista jest?** Revidirajte sve što trenutno zovete "metrikom učinka" i provjerite koliko neovisnih, konvergentnih signala zaista ulazi u nju.

2. **Jesmo li ikad pripisali učinak tima ili pojedinca bez uzimanja u obzir suradničke, međutimske prirode načina na koji se ishod zaista dogodio?** Odaberite nedavnu priču o uspjehu i pratite koliko je ovisila o ljudima, odlukama ili prethodnom radu izvan timova ili pojedinca kojemu se pripisuje.

3. **Uključuje li naše mjerenje učinka kvalitetu ili samo brzinu isporuke i volumen izlaza?** Isporučena značajka koja je kasnije uzrokovala značajne produkcijske incidente ne bi trebala bodovati kao visok učinak; provjerite bi li vaše trenutno mjerenje zaista uhvatilo taj slučaj.

4. **Kako mjerimo učinak platformskih ili omogućavajućih timova čiji je doprinos ishodima neizravan?** Ako je iskren odgovor "ne mjerimo dobro", taj jaz vrijedi imenovati i izravno rješavati umjesto da se ti timovi ostave efektivno nemjerenima ili nepravedno mjerenima prema metrikama ishoda okrenutim kupcu koje ne odgovaraju njihovu radu.

5. **Jesu li se podaci o učinku ikad koristili za natjecateljsko rangiranje pojedinaca, formalno ili neformalno?** Taj zanos, sličan riziku podataka o zadovoljstvu u temi 3.2, šteti i iskrenosti podataka i spremnosti tima da surađuje otvoreno.

6. **Kad se naši konvergentni signali ne slažu, visoka brzina isporuke ali rastuća stopa grešaka, na primjer, što zaključujemo i obrađuje li naš proces to neslaganje dobro?** Neslaganje među signalima je samo po sebi vrijedna informacija; raspravite tretira li ga vaš tim trenutno kao šum koji treba ignorirati ili kao stvaran nalaz vrijedan istraživanja.

## Pogled po sektorima

**Startup.** Učinak je obično izravno vidljiv: je li značajka radila, jesu li je kupci usvojili, je li se metrika pomaknula. Formalno višesignalno mjerenje često je nepotrebno na ovoj razini; rizik je umjesto toga prebrzo pripisivanje uspjeha ili neuspjeha jednoj osobi u brzom, vrlo suradničkom malom timu gdje zasluge i krivnja rijetko pripadaju samo jednom pojedincu.

**Malo poduzeće.** Kombinirajte sve podatke o isporuci i kvaliteti koje već imate (tema 2.10, tema 5.1) s izravnim, iskrenim razgovorom o tome je li nedavni rad zaista pomogao poslovanju, umjesto izgradnje formalne višesignalne instrumentacije koju nemate kapaciteta održavati.

**Veliko poduzeće.** Ovdje disciplina mjerenja na razini tima i s više signala zarađuje svoje ulaganje, jer je pritisak da se učinak svede na jedan usporediv broj kroz desetke timova ovdje najjači, a šteta od lažne preciznosti ukrštava se kroz odluke o resursima cijele organizacije. Izričito se oduprite tom pritisku i izgradite višesignalni argument zašto je to važno.

**Vlada.** Pokazivanje da je inženjersko ulaganje proizvelo stvarne ishode, a ne samo isporučene artefakte, često je središnje pitanje koje nadzorno tijelo postavlja. Višesignalno mjerenje učinka, izričito vezano uz metrike ishoda (tema 5.3) umjesto zamjena samo za isporuku, daje mnogo snažniji, obranjiviji odgovor od samog broja aktivnosti ili isporuke.

## Primjeri

**Veliko poduzeće.** Vodstvo jedne maloprodajne tehnološke tvrtke neformalno je rangiralo inženjerske timove prema dovršenim story pointovima po sprintu, tretirajući to kao zamjenu za učinak. Nakon usvajanja višesignalnog pristupa, kombiniranjem podataka o isporuci, stope neuspjeha promjena i usvajanja značajki nakon izdanja, vodstvo je otkrilo da tim s najvišom stopom dovršenih story pointova ima najnižu stopu usvajanja značajki u tvrtki: isporučivali su brzo ali gradili stvari koje kupci nisu koristili. Preusmjeravanje prioriteta plana tog tima na temelju potpunije slike učinka, umjesto zavaravajućeg rangiranja jednim brojem, preusmjerilo je značajan inženjerski kapacitet prema radu većeg učinka unutar jednog kvartala.

**Vlada.** Inženjerski program nacionalne porezne agencije trebao je pokazati nadzornom odboru da je veliko ulaganje u sustave poboljšalo učinak, a ne samo isporučilo ugovoreni opseg. Umjesto izvještavanja samo o dovršetku story pointova ili prekretnica, program je predstavio konvergentan skup signala: smanjenu stopu pogrešaka obrade, smanjeno medijansko vrijeme obrade i povećanu stopu uspješno dovršene samoposluge, sve vezano uz specifične isporučene komponente sustava. Višesignalna prezentacija vezana uz ishode zadovoljila je provjeru odbora na način na koji jednostavno izvješće "isporučeno na vrijeme" prethodnog programa nije uspjelo godinu ranije.

## Poslovni argument: motivi, ROI i TCO

Povrat mjerenja učinka kroz konvergentne signale vezane uz ishode umjesto jednog broja lažne preciznosti su bolje odluke o resursima: organizacija koja može vidjeti čiji rad timova istinski pomiče ishode može dalje ulagati gdje je važno i istraživati gdje nije, umjesto nagrađivanja tima koji slučajno izgleda najzauzetije. Gornji maloprodajni primjer je tipičan: zavaravajuće rangiranje jednim brojem usmjeravalo je pažnju ulaganja od mjesta gdje bi zaista pomoglo.

Ukupni trošak vlasništva viši je od pristupa jednom metrikom, jer traži kombiniranje podataka iz više izvora (isporuka, kvaliteta, ishod) i opiranje organizacijskom pritisku da se slika ponovno sažme u jedan usporediv broj. Taj trošak vrijedi platiti jer alternativa, lažno precizna jedna ocjena, aktivno zavarava odluke o resursima koje podaci o učinku trebaju informirati.

## Anti-obrasci i zamke

- **Brkanje aktivnosti s učinkom:** najčešća pogreška koju je ova dimenzija specifično dizajnirana spriječiti.
- **Pripisivanje učinka pojedincu za suradničke, međutimske ishode:** obično lažna preciznost koja obeshrabruje suradnju.
- **Isključivanje kvalitete iz definicije učinka:** nagrađuje rad koji je isporučen ali je nešto drugo pokvario.
- **Forsiranje metrike izravnog ishoda na platformske ili omogućavajuće timove:** mjeri pogrešnu stvar za rad koji je po prirodi neizravan.
- **Ponovno sažimanje više konvergentnih signala u jedan lažno precizan broj pod organizacijskim pritiskom:** gubi iskrenost koju je višesignalni pristup izgrađen pružiti.
- **Korištenje podataka o učinku za natjecateljsko rangiranje pojedinaca:** šteti i iskrenosti podataka i suradnji tima.

## Model zrelosti

- **Razina 1, Pokretanje:** Učinak se brka s aktivnošću ili volumenom izlaza, mjeren jednim, neispitanim brojem.
- **Razina 2, Razvoj:** Neki signali kvalitete razmatraju se uz izlaz, ali nema dosljednog višesignalnog pristupa a pripisivanje pojedincu i dalje se događa neformalno.
- **Razina 3, Standardizacija:** Učinak se mjeri na razini tima koristeći više konvergentnih signala uključujući kvalitetu, dosljedno u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Neslaganje među konvergentnim signalima aktivno se istražuje; platformski i omogućavajući timovi imaju primjereno neizravne mjere učinka prilagođene njihovu stvarnom radu.
- **Razina 5, Orkestracija:** Podaci o učinku izravno informiraju odluke o resursima i ulaganju, a organizacija može pokazati specifične odluke o preraspodjeli koje je višesignalni pogled omogućio a pogled jednim brojem bi propustio.

## Ideje za raspravu

1. Koji pojedinačni broj trenutno koristimo kao zamjenu za učinak a trebali bismo ga umiroviti u korist konvergentnog skupa?
2. Jesmo li ikad pripisali ishod pogrešnom timu ili osobi jer je pripisivanje bilo nejasno?
3. Kako trenutno mjerimo učinak platformskog ili omogućavajućeg tima?
4. Kako bi izgledalo kad bi se naši konvergentni signali sljedeći kvartal međusobno ne slagali?
5. Gdje je rangiranje po story pointovima ili broju isporuka usmjerilo našu pažnju ulaganja na pogrešno mjesto?

## Ključni zaključci

- Učinak mjeri je li rad proizveo **dobar ishod**, a ne koliko se kretanja dogodilo; ne brkajte ga s aktivnošću (tema 3.4).
- Koristite **više konvergentnih signala**, nikad jedan broj učinka, i budite sumnjičavi prema lažnoj preciznosti.
- Mjerite na **razini tima ili sustava**; pripisivanje ishoda pojedincu obično je nepouzdano i šteti suradnji.
- **Kvaliteta je dio učinka**, a ne zasebna, nepovezana briga.
- Dajte platformskim i omogućavajućim timovima **primjereno neizravne** mjere učinka umjesto forsiranja neprikladne metrike izravnog ishoda na njihov rad.

## Reference i dodatna literatura

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck i Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (mjerenje učinka temeljeno na ishodima).
- *Team Topologies*, autori Matthew Skelton i Manuel Pais (strukture platformskih i omogućavajućih timova i kako mjeriti njihov doprinos).
- *Measuring and Managing Performance in Organizations*, autor Robert D. Austin (rizici metrika učinka lažne preciznosti).
