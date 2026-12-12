# 9.2 Referenca definicij in formul metrik

Vse formule iz knjige, zbrane na enem mestu. Vsak vnos navaja temo s celotno
razpravo, vključno s tveganjem izigravanja in varovalom. Uporabljajte jo za
hiter pregled, ne kot nadomestek za temo samo.

## Metrike toka (del 2)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Hitrost toka | Število elementov toka, dokončanih na časovno enoto | 2.3 |
| Porazdelitev toka | (Dokončani elementi ene vrste) / (Vsi dokončani elementi) x 100 % | 2.3 |
| Čas toka | Čas od vstopa elementa toka v tok vrednosti do dostave | 2.4 |
| Obremenitev toka | Število elementov toka, ki so trenutno aktivni ali čakajo v toku vrednosti | 2.4 |
| Littlov zakon | Obremenitev toka (delo v teku) = stopnja prihodov x čas toka (cycle time) | 2.4, 2.7 |
| Učinkovitost toka | Aktivni delovni čas / skupni pretečeni čas x 100 % | 2.5 |
| Cycle time | Vsota trajanj faz: kodiranje + prevzem + pregled + test + uvajanje | 2.6 |
| Zasedenost | Stopnja prihodov / stopnja strežbe | 2.7 |
| Odstotek popolnega in točnega (%C/A) | (Enote, uporabne v nadaljevanju brez predelav) / (Vse enote) x 100 % | 2.8 |
| Kumulativni donos | %C/A faze 1 x %C/A faze 2 x ... x %C/A faze N | 2.8 |
| Takt time | Razpoložljivi delovni čas / povpraševanje strank v tem obdobju | 2.8 |
| Čas do prvega pregleda | Čas od odprtja pull requesta do prvega vsebinskega odziva pregledovalca | 2.9 |
| Pogostost uvajanja | Število uspešnih uvajanj v produkcijo na časovno enoto | 2.10 |
| Lead time za spremembe | Čas od prvega commita do uspešnega uvajanja v produkcijo (poročajte mediano in 90. percentil) | 2.10 |
| Stopnja neuspešnih sprememb | (Uvajanja, ki povzročijo odpoved) / (Vsa uvajanja) x 100 % | 2.10 |
| Čas okrevanja po neuspelem uvajanju | Čas od zaznave odpovedi do prave obnovitve storitve | 2.10 |

## Izkušnja razvijalcev (del 3)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Čas zbranega dela | Število in trajanje neprekinjenih vsaj dveurnih blokov na teden iz koledarskih podatkov | 3.6 |
| Stopnja odziva | (Prejeti odgovori na anketo) / (Poslana vabila) x 100 % | 3.7 |

## Koda in kakovost (del 4)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Ciklomatska zapletenost | Neodvisne poti skozi nadzorni tok (povezave − vozlišča + 2, po McCabu) | 4.1 |
| Pokritost s testi | (Vrstice/veje, izvedene s testi) / (Vse vrstice/veje) x 100 % | 4.2 |
| Stopnja uničenja mutantov | (Mutanti, ki jih uniči testni nabor) / (Vsi vneseni mutanti) x 100 % | 4.2 |
| Spreminjanje kode | Vrstice, dodane + spremenjene + izbrisane na datoteko v časovnem oknu | 4.3 |
| Ocena vroče točke | Spreminjanje x zapletenost, razvrščeno po datotekah | 4.3 |
| Strošek nošenja dolga | Ocenjeni tekoči strošek, če postavke ne popravimo (počasnejše povezano delo, povišano tveganje napak) | 4.5 |

## Produkt in poslovanje (del 5)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Stopnja ubežnih napak | (Po resnosti obtežene ubežne napake) / (Enota dostave ali časa) | 5.1 |
| Začetni prevzem | (Uporabniki, ki so funkcijo preizkusili vsaj enkrat) / (Ciljno občinstvo) x 100 % | 5.2 |
| Ohranjeni prevzem | (Uporabniki, ki funkcijo po N tednih še uporabljajo) / (Uporabniki, ki so jo sprva preizkusili) x 100 % | 5.2 |
| Strošek na enoto | Skupni strošek (ljudje + infrastruktura + orodja) / smiselna enota (stranka, transakcija) | 5.4 |
| ROI | (Skupna korist − skupni stroški lastništva) / skupni stroški lastništva, predstavljeno kot razpon | 5.5 |

## Zanesljivost, delovanje in varnost (del 6)

| Metrika | Formula | Tema |
| --- | --- | --- |
| Proračun napak | (1 − cilj SLO) x časovno okno (npr. 0,1 % od 30 dni ≈ 43 minut) | 6.1 |
| Hitrost porabe proračuna napak | Porabljeni proračun napak / dodeljeni proračun napak v danem oknu | 6.1 |
| MTTD | Čas od začetka incidenta do zaznave | 6.2 |
| MTTA | Čas od obvestila o incidentu do potrditve | 6.2 |
| MTTR (incident) | Čas od potrditve do prave obnovitve storitve | 6.2 |
| Porazdelitev dežurnih pozivov | Pozivi na posameznika v drsečem oknu (ne povprečje ekipe) | 6.3 |
| Čas do odprave ranljivosti | Čas od odkritja do prave odprave, spremljan po resnosti | 6.4 |

## Opombe k uporabi formul

- **Formulo za hitrost ali izložek vedno parite z varovalom** (tema 1.2):
  stopnjo neuspešnih sprememb s pogostostjo uvajanja in lead time; stopnjo
  ubežnih napak s hitrostjo dostave; porabo proračuna napak z dejavnostjo
  uvajanj.
- **Pri časovnih formulah uporabljajte mediane in percentile, ne povprečij**
  (tema 1.6), razen če formula izrecno zahteva povprečje.
- **Vsaka formula potrebuje dokumentiran izvorni sistem in način zbiranja**
  (tema 1.5) poleg matematične definicije; dve ekipi, ki isto formulo računata iz
  različnih virov, ne bosta dali primerljivih številk.
- **Obtežitev po resnosti v vsaki zgornji formuli ni izrecno prikazana,** a
  velja, kjer piše »po resnosti obtežene«; celotno shemo razvrščanja glejte v
  ustrezni temi.
