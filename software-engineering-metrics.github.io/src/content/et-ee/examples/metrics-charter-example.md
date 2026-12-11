# Näide: maksete platvormi meeskonna mõõdikute harta

Läbitöötatud näide mõõdikute hartast, ühelehelisest dokumendist, mida kirjeldab [teema 1.4, Mõõdikute juhtimine ja omandus](../chapters/01-04-mõõdikute-juhtimine-ja-omandus.md). Oluline on kuju: väljaöeldud eesmärk, selge mitte-eesmärk, nimelised omanikud ja ülevaatuse rütm. Nii lühike harta on mõeldud lugemiseks, mitte arhiveerimiseks.

- **Meeskond:** maksete platvorm
- **Omanik:** platvormiinseneeria juht
- **Ülevaatus:** kord kvartalis platvormi ülevaatusel

## Eesmärk

See harta reguleerib mõõdikuid, mida maksete platvormi meeskond jälgib oma tarne ja töökindluse kohta. See on olemas selleks, et igaüks meeskonnas ja väljaspool seda näeks, mida mõõdetakse, miks ja milleks see ei ole.

## Mida me jälgime

| Mõõdik | Tõe allikas | Omanik |
| --- | --- | --- |
| Juurutussagedus | CI/CD torujuhe | Platvormi juht |
| Muudatuste täitmisaeg | Git ja juurutustorujuhe | Platvormi juht |
| Muudatuste ebaõnnestumise määr | Intsidentide jälgija, märgistatud juurutuse järgi | Valve juht |
| Ebaõnnestunud juurutusest taastumise aeg | Intsidentide jälgija | Valve juht |
| P99 API latentsus (SLI) | Jälgitavusplatvorm | SRE juht |
| Veaeelarve põlemine | Jälgitavusplatvorm | SRE juht |

## Mitte-eesmärgid

Neid mõõdikuid ei kasutata kunagi, eraldi ega kombineerituna, inseneride järjestamiseks, tulemuslikkuse hindamiseks ega selle meeskonna võrdlemiseks teise meeskonna tegevuskavaga ilma ka ulatust, koosseisu ja süsteemi küpsust võrdlemata. Igasugune kasutus väljaspool ülal nimetatud eesmärki nõuab inseneeriadirektori ja meeskonna enda heakskiitu.

## Kaitsemõõdikud

Iga ülaltoodud mõõdik, millega on seotud stiimul, on paaris kaitsemõõdikuga. Muudatuste täitmisaega jälgitakse koos muudatuste ebaõnnestumise määraga, et meeskond ei saaks parandada oma kiirusnumbrit riskantsemate muudatuste tarnimisega. Juurutussagedust jälgitakse samal põhjusel koos veaeelarve põlemisega.

## Ülevaatuse rütm

Meeskond vaatab selle harta üle igas kvartalis. Mõõdik, mis pole kahes järjestikuses kvartalis ühtegi otsust muutnud, on kõrvaldamise kandidaat.
