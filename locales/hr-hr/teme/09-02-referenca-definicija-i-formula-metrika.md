# 9.2 Referenca definicija i formula metrika

Svaka formula iz knjige, okupljena na jednom mjestu. Svaki unos navodi temu s potpunom raspravom, uključujući njezin rizik igranja i zaštitnu ogradu. Koristite ovo kao brzi pregled, a ne kao zamjenu za samu temu.

## Metrike toka (2. dio)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Brzina toka | Broj stavki toka dovršenih po jedinici vremena | 2.3 |
| Raspodjela toka | (Dovršene stavke jedne vrste stavke toka) / (Ukupno dovršenih stavki) x 100% | 2.3 |
| Vrijeme toka | Vrijeme od ulaska stavke toka u tok vrijednosti do njezine isporuke | 2.4 |
| Opterećenje toka | Broj stavki toka koje su trenutno aktivne ili čekaju u toku vrijednosti | 2.4 |
| Littleov zakon | Opterećenje toka (posao u tijeku) = Stopa dolaska x Vrijeme toka (cycle time) | 2.4, 2.7 |
| Učinkovitost toka | Vrijeme aktivnog rada / Ukupno proteklo vrijeme x 100% | 2.5 |
| Cycle time | Zbroj trajanja faza: kodiranje + preuzimanje + pregled + testiranje + postavljanje | 2.6 |
| Iskorištenost | Stopa dolaska / Stopa usluživanja | 2.7 |
| Postotak potpunog i točnog (%C/A) | (Jedinice upotrebljive nizvodno bez prepravka) / (Ukupno jedinica) x 100% | 2.8 |
| Rolled throughput yield | %C/A faze 1 x %C/A faze 2 x ... x %C/A faze N | 2.8 |
| Takt time | Raspoloživo radno vrijeme / Potražnja kupaca u tom razdoblju | 2.8 |
| Vrijeme do prvog pregleda | Vrijeme od otvaranja pull requesta do prvog suštinskog odgovora recenzenta | 2.9 |
| Učestalost postavljanja | Broj uspješnih postavljanja u produkciju po jedinici vremena | 2.10 |
| Lead time za promjene | Vrijeme od prvog commita do uspješnog postavljanja u produkciju (izvijestite medijan i 90. percentil) | 2.10 |
| Stopa neuspjeha promjena | (Postavljanja koja uzrokuju neuspjeh) / (Ukupno postavljanja) x 100% | 2.10 |
| Vrijeme oporavka od neuspjelog postavljanja | Vrijeme od otkrivanja neuspjeha do istinske obnove usluge | 2.10 |

## Iskustvo programera (3. dio)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Vrijeme fokusa | Broj i trajanje neprekinutih blokova od dva sata i više tjedno, iz podataka kalendara | 3.6 |
| Stopa odgovora | (Primljeni odgovori na anketu) / (Poslani pozivi na anketu) x 100% | 3.7 |

## Kod i kvaliteta (4. dio)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Ciklomatska složenost | Neovisni putovi kroz tok upravljanja (bridovi − čvorovi + 2, prema McCabeu) | 4.1 |
| Pokrivenost testovima | (Linije/grane izvršene testovima) / (Ukupno linija/grana) x 100% | 4.2 |
| Stopa ubijanja mutanata | (Mutanti ubijeni skupom testova) / (Ukupno uvedenih mutanata) x 100% | 4.2 |
| Churn koda | Dodane + izmijenjene + obrisane linije po datoteci u vremenskom prozoru | 4.3 |
| Ocjena žarišta | Churn x Složenost, rangirano po datoteci | 4.3 |
| Trošak nošenja duga | Procijenjeni trajni trošak neotklanjanja stavke (sporiji povezani rad, povišen rizik grešaka) | 4.5 |

## Proizvod i poslovanje (5. dio)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Stopa pobjeglih grešaka | (Pobjegle greške ponderirane ozbiljnošću) / (Jedinica isporuke ili vremena) | 5.1 |
| Početno usvajanje | (Korisnici koji su značajku isprobali barem jednom) / (Ciljana publika) x 100% | 5.2 |
| Zadržano usvajanje | (Korisnici koji još koriste značajku nakon N tjedana) / (Korisnici koji su je isprva isprobali) x 100% | 5.2 |
| Jedinični trošak | Ukupni trošak (ljudi + infrastruktura + alati) / Smislena jedinica (kupac, transakcija) | 5.4 |
| ROI | (Ukupna korist − Ukupni trošak vlasništva) / Ukupni trošak vlasništva, predstavljeno kao raspon | 5.5 |

## Pouzdanost, operacije i sigurnost (6. dio)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Proračun pogrešaka | (1 − SLO cilj) x Vremenski prozor (npr. 0,1% od 30 dana ≈ 43 minute) | 6.1 |
| Brzina trošenja proračuna pogrešaka | Potrošeni proračun pogrešaka / Dodijeljeni proračun pogrešaka, u danom prozoru | 6.1 |
| MTTD | Vrijeme od početka incidenta do otkrivanja | 6.2 |
| MTTA | Vrijeme od obavijesti o incidentu do potvrde | 6.2 |
| MTTR (incident) | Vrijeme od potvrde do istinske obnove usluge | 6.2 |
| Raspodjela stranica dežurstva | Primljene stranice po pojedincu, u pomičnom prozoru (ne prosjek tima) | 6.3 |
| Vrijeme do otklanjanja ranjivosti | Vrijeme od otkrivanja do istinskog otklanjanja, praćeno po ozbiljnosti | 6.4 |

## Napomene o korištenju ovih formula

- **Uvijek uparite formulu brzine ili izlaza s njezinom zaštitnom ogradom** (tema 1.2): stopu neuspjeha promjena s učestalošću postavljanja i lead timeom; stopu pobjeglih grešaka s brzinom isporuke; trošenje proračuna pogrešaka s aktivnošću postavljanja.
- **Koristite medijane i percentile, a ne prosjeke, za formule temeljene na vremenu** (tema 1.6) osim ako formula izričito ne traži aritmetičku sredinu.
- **Svaka formula traži dokumentiran izvorni sustav i metodu prikupljanja** (tema 1.5) uz svoju matematičku definiciju; dva tima koji računaju istu formulu iz različitih izvora neće proizvesti usporedive brojeve.
- **Ponderiranje ozbiljnošću nije izričito prikazano u svakoj gornjoj formuli** ali vrijedi gdje god se pojavi "ponderirano ozbiljnošću"; vidi odgovarajuću temu za punu shemu klasifikacije.
