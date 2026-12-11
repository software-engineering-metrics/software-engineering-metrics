# Näide: tarnemõõdikute armatuurlaua spetsifikatsioon

Läbitöötatud armatuurlaua spetsifikatsioon, mis järgib [teemat 8.1, Inseneeria mõõdikute armatuurlaua kujundamine](../chapters/08-01-inseneeria-mõõdikute-armatuurlaua-kujundamine.md). Oluline on kuju: nimetatud sihtrühm, väike arv paane, aus visualiseerimisstandard ja väljaöeldud värskendamise rütm.

## Sihtrühm

Inseneeria juhtkond ja platvormimeeskond, vaadatakse üle kahenädalasel tarne ülevaatusel. Pole mõeldud individuaalse tulemuslikkuse hindamiseks.

## Paanid (kuvamise järjekorras)

1. **Juurutussagedus**, viimased 4 nädalat, meeskonniti. Joongraafik, nädalased vahemikud, telg algab nullist.
2. **Muudatuste täitmisaeg**, mediaan ja 90. protsentiil, viimased 4 nädalat. Tulpgraafik, kus on näidatud mõlemad read, mitte ainult mediaan.
3. **Muudatuste ebaõnnestumise määr**, viimased 4 nädalat, paanilt lingitud meeskonna kokkulepitud „ebaõnnestumise" definitsiooniga.
4. **Ebaõnnestunud juurutusest taastumise aeg**, mediaan, viimased 4 nädalat.
5. **Järelejäänud veaeelarve**, jooksev kvartal, teenuste kaupa, protsendina.

## Visualiseerimise reeglid

- Iga trendigraafik näitab vähemalt kaheksat andmepunkti, mitte kunagi üksikut hetkepilti.
- Teljed algavad nullist, kui paanil pole dokumenteeritud väljaöeldud erandit.
- Juurutused, intsidendid ja pühad on ajajoonel annoteeritud, et lugeja saaks tõelise nihke mürast eristada.
- Ei mingeid kaksiktelgi, 3D-efekte ega valikuliselt valitud kuupäevavahemikke.

## Värskendamise rütm

Torujuhtmest pärit paanid (juurutussagedus, täitmisaeg) värskenevad iga tunni järel. Intsidentidest pärit paanid (muudatuste ebaõnnestumise määr, taastumisaeg) värskenevad järelanalüüsi sulgemisel. Armatuurlaud näitab oma viimase värskendamise aega.

## Mida see armatuurlaud teadlikult välja jätab

Üksikisikute commit'ide arvud, üksikisikute pull requestide arvud ja koodiread. Need on tegevusmõõdikud, mille mängimine ja pigem pingutuse kui tulemuse mõõtmine on hästi dokumenteeritud (teema 3.4).
