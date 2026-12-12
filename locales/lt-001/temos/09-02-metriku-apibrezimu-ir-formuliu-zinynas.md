# 9.2 Metrikų apibrėžimų ir formulių žinynas

Kiekviena knygos formulė, surinkta vienoje vietoje. Kiekvienas įrašas nurodo temą su pilnu aptarimu, įskaitant jos manipuliavimo riziką ir apsauginę tvorą. Naudokite tai kaip greitą paieškos įrankį, o ne pačios temos pakaitalą.

## Srauto metrikos (2 dalis)

| Metrika | Formulė | Tema |
| --- | --- | --- |
| Srauto greitis | Per laiko vienetą užbaigtų srauto elementų skaičius | 2.3 |
| Srauto pasiskirstymas | (Vieno srauto elementų tipo užbaigti elementai) / (Visi užbaigti elementai) x 100 % | 2.3 |
| Srauto laikas | Laikas nuo srauto elemento patekimo į vertės srautą iki jo pristatymo | 2.4 |
| Srauto apkrova | Šiuo metu vertės sraute aktyvių ar laukiančių srauto elementų skaičius | 2.4 |
| Little dėsnis | Srauto apkrova (nebaigtas darbas) = Atvykimo dažnis x Srauto laikas (ciklo laikas) | 2.4, 2.7 |
| Srauto efektyvumas | Aktyvaus darbo laikas / Visas praėjęs laikas x 100 % | 2.5 |
| Ciklo laikas | Etapų trukmių suma: kodavimas + paėmimas + peržiūra + testavimas + diegimas | 2.6 |
| Panaudojimas | Atvykimo dažnis / Aptarnavimo dažnis | 2.7 |
| Pilnumo ir tikslumo procentas (%C/A) | (Vienetai, tinkami naudoti pasroviui be pakartotinio darbo) / (Visi vienetai) x 100 % | 2.8 |
| Susumuotas pralaidumo išeiga | 1 etapo %C/A x 2 etapo %C/A x ... x N etapo %C/A | 2.8 |
| Taktinis laikas | Turimas darbo laikas / Kliento paklausa per tą laikotarpį | 2.8 |
| Laikas iki pirmosios peržiūros | Laikas nuo sujungimo užklausos atidarymo iki pirmojo esminio peržiūrėtojo atsako | 2.9 |
| Diegimų dažnis | Per laiko vienetą sėkmingų diegimų į produkciją skaičius | 2.10 |
| Pakeitimų pristatymo laikas | Laikas nuo pirmojo įkėlimo iki sėkmingo diegimo į produkciją (pateikite medianą ir 90-ąjį procentilį) | 2.10 |
| Pakeitimų nesėkmių dažnis | (Gedimą sukėlę diegimai) / (Visi diegimai) x 100 % | 2.10 |
| Nepavykusio diegimo atkūrimo laikas | Laikas nuo gedimo aptikimo iki tikro paslaugos atkūrimo | 2.10 |

## Kūrėjų patirtis (3 dalis)

| Metrika | Formulė | Tema |
| --- | --- | --- |
| Susikaupimo laikas | Nepertraukiamų dviejų valandų ir ilgesnių blokų per savaitę skaičius ir trukmė, iš kalendoriaus duomenų | 3.6 |
| Atsakymų dalis | (Gauti apklausos atsakymai) / (Išsiųsti apklausos kvietimai) x 100 % | 3.7 |

## Kodas ir kokybė (4 dalis)

| Metrika | Formulė | Tema |
| --- | --- | --- |
| Ciklomatinis sudėtingumas | Nepriklausomi keliai per valdymo srautą (briaunos − mazgai + 2, pagal McCabe) | 4.1 |
| Testų padengimas | (Testų vykdomos eilutės/šakos) / (Visos eilutės/šakos) x 100 % | 4.2 |
| Mutantų pagavimo dažnis | (Testų rinkinio pagauti mutantai) / (Visi įnešti mutantai) x 100 % | 4.2 |
| Kodo kaita | Pridėtos + pakeistos + ištrintos eilutės viename faile per laiko langą | 4.3 |
| Karštojo taško įvertis | Kaita x Sudėtingumas, reitinguojama pagal failą | 4.3 |
| Skolos laikymo kaina | Numatoma nuolatinė elemento netaisymo kaina (lėtesnis susijęs darbas, padidėjusi defektų rizika) | 4.5 |

## Produktas ir verslas (5 dalis)

| Metrika | Formulė | Tema |
| --- | --- | --- |
| Ištrūkusių defektų dažnis | (Pagal sunkumą svertieji ištrūkę defektai) / (Pristatymo ar laiko vienetas) | 5.1 |
| Pradinis priėmimas | (Vartotojai, bent kartą išbandę funkciją) / (Tikslinė auditorija) x 100 % | 5.2 |
| Išlaikytas priėmimas | (Vartotojai, vis dar naudojantys funkciją po N savaičių) / (Vartotojai, kurie iš pradžių ją išbandė) x 100 % | 5.2 |
| Vieneto kaina | Visa kaina (žmonės + infrastruktūra + įrankiai) / Prasmingas vienetas (klientas, operacija) | 5.4 |
| ROI | (Visa nauda − Bendra nuosavybės kaina) / Bendra nuosavybės kaina, pateikiama kaip intervalas | 5.5 |

## Patikimumas, operacijos ir saugumas (6 dalis)

| Metrika | Formulė | Tema |
| --- | --- | --- |
| Klaidų biudžetas | (1 − SLO tikslas) x Laiko langas (pvz., 0,1 % iš 30 dienų ≈ 43 minutės) | 6.1 |
| Klaidų biudžeto deginimo greitis | Sunaudotas klaidų biudžetas / Skirtas klaidų biudžetas per tam tikrą langą | 6.1 |
| MTTD | Laikas nuo incidento pradžios iki aptikimo | 6.2 |
| MTTA | Laikas nuo incidento pranešimo iki patvirtinimo | 6.2 |
| MTTR (incidento) | Laikas nuo patvirtinimo iki tikro paslaugos atkūrimo | 6.2 |
| Budėjimo iškvietimų pasiskirstymas | Vieno asmens gauti iškvietimai per slenkantį langą (ne komandos vidurkis) | 6.3 |
| Pažeidžiamumo išsprendimo laikas | Laikas nuo atradimo iki tikro ištaisymo, sekamas pagal sunkumą | 6.4 |

## Pastabos apie šių formulių naudojimą

- **Visada suporuokite greičio ar išvesties formulę su jos apsaugine tvora** (1.2 tema): pakeitimų nesėkmių dažnį su diegimų dažniu ir pristatymo laiku; ištrūkusių defektų dažnį su pristatymo greičiu; klaidų biudžeto deginimą su diegimų aktyvumu.
- **Laiko pagrindo formulėms naudokite medianas ir procentilius, o ne vidurkius** (1.6 tema), nebent formulė aiškiai reikalauja vidurkio.
- **Kiekvienai formulei reikia dokumentuoto šaltinio sistemos ir rinkimo metodo** (1.5 tema) kartu su jos matematiniu apibrėžimu; dvi komandos, skaičiuojančios tą pačią formulę iš skirtingų šaltinių, negaus palyginamų skaičių.
- **Svarstymas pagal sunkumą nėra aiškiai rodomas kiekvienoje aukščiau pateiktoje formulėje**, bet taikomas visur, kur pasirodo „pagal sunkumą sverta“; visą klasifikavimo schemą žr. atitinkamoje temoje.
