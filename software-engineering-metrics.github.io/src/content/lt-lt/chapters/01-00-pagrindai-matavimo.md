# 1.0 1 dalies įvadas: matavimo pagrindai

Prieš šioje knygoje įvardijant bent vieną metriką, reikia atsakyti į sunkesnį klausimą: kam skirtas matavimas? Kiekviena komanda, kuri kada nors sukūrė skydelį (angl. dashboard), galiausiai matė, kaip skaičius gerėja, o tai, ką jis turėjo atspindėti, blogėja. Tai ne įrankių nesėkmė. Tai nuspėjamas rezultatas, kai praleidžiami šios dalies pagrindai: kodėl apskritai matuojate, kas nutinka metrikai, kai žmonės sužino, kad ji stebima, kaip svarbiau vertinti rezultatus nei veiklą, kam priklauso skaičius ir jo apibrėžtis, iš kur iš tikrųjų gaunami duomenys ir kaip skaityti triukšmingą signalą neapsigaunant.

Didelėms komandoms šie pagrindai nustoja būti pasirenkami. Viena komanda gali apsieiti su atsitiktiniu skaičiumi, į kurį vadovas kartą per savaitę mestelėja akį. Organizacija, turinti šimtus inžinierių, dešimtis skydelių ir vadovybę, kuri atsiskaito aukštesniam lygiui, to padaryti negali. Tokiu mastu be šeimininko likusi arba prastai apibrėžta metrika klaidina ne tik vieną komandą: ji klaidina visus toliau, kurie pasitiki skaičiumi nepatikrinę, kaip jis buvo sudarytas, o kai elgesys jau prisitaikė jį apeiti, atsukti viską atgal brangu.

Įmonės ir valdžios institucijos tai jaučia aštriausiai, nes jų metrikos dažnai turi pasekmių, išeinančių už jas kuriančios komandos ribų: biudžeto sprendimų, viešų veiklos ataskaitų, audito išvadų ir tiekėjų sutarčių. Metrika, kuri atrodo kaip vidinis inžinerinis patogumas, gali tyliai tapti kritiniu, neginčijamu sprendimų, kuriuos priima žmonės, niekada nematę ją sukūrusio konvejerio, įvestimi. Teisingi pagrindai leidžia tą svorį pakelti.

## Šios dalies temos

- **1.1 Kodėl matuoti programinės įrangos inžineriją:** Argumentai už matavimą apskritai, ką jis turi pasiekti ir kuo skiriasi matavimas mokymuisi nuo matavimo vertinimui.
- **1.2 Goodharto dėsnis ir metrikų psichologija:** Viena idėja, valdanti kiekvieną kitą šios knygos temą: matas, tapęs tikslu, nustoja būti geru matu, ir psichologiniai mechanizmai, dėl kurių manipuliavimas tampa beveik neišvengiamas, kai žmonės žino esantys stebimi.
- **1.3 Rezultatai svarbiau už išvestį: ką rinktis matuoti:** Kaip metrikų rinkinį palenkti link rezultatų, o ne veiklos, naudojant klasikinį įvesties, išvesties ir rezultato skirtumą bei šiaurės žvaigždės šabloną.
- **1.4 Metrikų valdymas ir atsakomybė:** Kas sprendžia, ką matuoti, kam priklauso apibrėžtis ir kaip metrikų chartija neleidžia augančiam skydeliui virsti nieko neatskaitingu chaosu.
- **1.5 Duomenų šaltiniai ir instrumentavimas:** Iš kur iš tikrųjų atsiranda inžinerinės metrikos, instrumentavimas ir savianalizė, ir duomenų kokybės problemos, kurios tyliai paverčia skydelį negaliojančiu, kol niekas nepastebi.
- **1.6 Statistinis raštingumas inžinerinėms metrikoms:** Minimalus statistinis sprendimo gebėjimas, reikalingas komandai sąžiningai skaityti metriką: procentiliai ir vidurkiai, imties dydis, regresija į vidurkį ir painiojantys kintamieji.

## Kaip šios temos susijusios

Šešios temos kuriamos griežta tvarka. 1.1 tema klausia, kodėl apskritai matuoti, o tai svarbu, nes komanda, kuri į tai neatsakė, rinks skaičius, su kuriais niekas nieko nedaro. 1.2 tema yra ašis, apie kurią sukasi visa likusi knyga: kai pripažįstate, kad bet kuris matas gali tapti tikslu ir būti apeitas, kiekvienos vėlesnės temos rekomendacijos kyla iš projektavimo prieš šią riziką. 1.3 tema paverčia tą atsargumą teigiama taisykle: sverkite link rezultatų, nes jie yra sunkiausiai pigiai apeinama kategorija. 1.4 tema padaro valdymą konkretų, 1.5 tema padaro konkrečius duomenis, o 1.6 tema suteikia statistinį sprendimo gebėjimą, kad netaptumėte triukšmo auka net tada, kai valdymas ir instrumentavimas yra tvarkingi.

Viskas toliau priklauso nuo šios dalies. 2 dalies srauto metrikos ir DORA metrikos, o taip pat SPACE sistema 3 dalyje yra iš esmės pavyzdžiai, kaip taikyti rezultatų svertinimo ir apsauginių tvorų poravimo principus, išdėstytus 1.2 ir 1.3 temose. 8.1 temos skydelio projektavimo patarimai remiasi 1.4 temos valdymo modeliu. O brandos modelis, kuriuo baigiasi kiekviena šios knygos tema, po savo penkiais lygiais yra būtent šios dalies pristatomos disciplinos brandos modelis: matuoti taip, tarsi tikrai taip galvotumėte, ir tikrinti savo paties darbą.
