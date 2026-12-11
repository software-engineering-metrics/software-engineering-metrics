# 9.4 Mallid

Kopeeri-ja-kleebi mallid korduvate dokumentide jaoks. Kahe esimese läbitöötatud täidetud näited on kaustas [`docs/examples/`](../näited/ülevaade.md).

## Mõõdikute harta mall

```markdown
# Mõõdikute harta: [meeskonna või mõõdikute kogumi nimi]

- **Meeskond:** [omav meeskond]
- **Omanik:** [nimeline isik või roll]
- **Ülevaatus:** [rütm, nt kord kvartalis]

## Eesmärk

[Üks või kaks lauset: mida see harta reguleerib ja miks.]

## Mida me jälgime

| Mõõdik | Tõe allikas | Omanik |
| --- | --- | --- |
| [mõõdik] | [süsteem] | [nimeline omanik] |

## Mitte-eesmärgid

[Selge avaldus, milleks neid mõõdikuid ei kasutata, nt individuaalne tulemuslikkuse hindamine, meeskondade järjestamine ilma kontekstita.]

## Kaitsemõõdikud

[Iga stiimuliga mõõdiku puhul nimetage selle paaris olev kaitsemõõdik ja millist mängimismustrit see tabab.]

## Ülevaatuse rütm

[Millal ja kuidas harta uuesti üle vaadatakse; mis käivitab mõõdiku kõrvaldamise.]
```

## Armatuurlaua spetsifikatsiooni mall

```markdown
# Armatuurlaua spetsifikatsioon: [armatuurlaua nimi]

## Sihtrühm

[Kellele see armatuurlaud on ja millist otsust see informeerib. Märkige selgelt, kui see pole individuaalseks hindamiseks.]

## Paanid (kuvamise järjekorras)

1. **[Mõõdiku nimi]**, [ajaaken], [graafiku tüüp]. [Konkreetsed visualiseerimise märkused: telgede reeglid, annotatsioonid.]
2. ...

## Visualiseerimise reeglid

- Teljed algavad nullist, kui pole öeldud teisiti, ja erand on paanil dokumenteeritud.
- [Muud projektipõhised aususe reeglid.]

## Värskendamise rütm

[Kui sageli iga paan uueneb ja millisest allikast.]

## Mida see armatuurlaud teadlikult välja jätab

[Nimetage kõik, mis on tahtlikult välja jäetud, ja miks, nt individuaalsed tegevusloendused.]
```

## Mõõdikute ülevaatuse koosoleku päevakorra mall

```markdown
# Mõõdikute ülevaatus: [kuupäev]

## Osalejad

[Nimed ja rollid]

## Üle vaadatud mõõdikud

Iga mõõdiku kohta:
- Praegune näit ja trend
- Mis tahes liikumine väljaspool normaalset kõikumist (teema 1.6)
- Paaris oleva kaitsemõõdiku seis, kui kohaldub
- Otsus, mida see näit informeerib, kui on

## Kavandatud uued mõõdikud

[Käige igaüks läbi uue mõõdiku ülevaatuse kontroll-loendiga, teema 9.3.]

## Kõrvaldamiseks kaalutavad mõõdikud

[Millised mõõdikud pole viimase kahe tsükli jooksul ühtegi otsust informeerinud?]

## Tegevuspunktid

| Punkt | Omanik | Tähtaeg |
| --- | --- | --- |
| | | |
```

## Süüdistamisvaba järelanalüüsi mall

```markdown
# Järelanalüüs: [intsidendi nimi], [kuupäev]

## Kokkuvõte

[Üks lõik: mis juhtus, mõju kasutajatele, kestus.]

## Ajajoon

- Tuvastamine: [aeg, kuidas tuvastati]
- Kinnitamine: [aeg, kes reageeris]
- Lahendamine: [aeg, mis selle parandas]

## Tõsidus

[Liigitus dokumenteeritud kriteeriumide järgi, teema 6.2.]

## Algpõhjus

[Mis võimaldas sel juhtuda, raamituna süsteemi, mitte üksikisiku küsimusena.]

## Mis läks hästi

[Konkreetsed asjad, mis reageerimises toimisid.]

## Tegevuspunktid

| Punkt | Omanik | Tähtaeg |
| --- | --- | --- |
| | | |

## Järelkontroll

[Kinnitus, et tegevuspunktid jälgiti lõpetamiseni, järgmise ülevaatustsükli järgi.]
```

## ROI juhtumi mall

```markdown
# ROI juhtum: [algatuse nimi]

## Kulu (omamise kogukulu, teema 5.5)

- Ettemakstav: [arenduskulu]
- Jätkuv: [hooldus, taristu, tugi, aastas]
- Alternatiivkulu: [mida muud see võimekus oleks võinud teha]

## Tulu (dokumenteeritud tõendid, teemad 5.1-5.3)

- [Tulu 1], tõendatud [andmeallikas]
- [Tulu 2], tõendatud [andmeallikas]

## Vahemik ja eeldused

- Konservatiivne stsenaarium: [arv]
- Optimistlik stsenaarium: [arv]
- Vahemikku vedav põhieeldus: [nimetage see]

## Kaalutud ja välistatud segavad tegurid

[Mis muu võiks seletada prognoositud tulu ja miks see välistati või arvesse võeti.]

## Lõpetamisjärgne kontroll (täitke pärast algatuse lõpetamist)

- Tegelik tulemus: [arv]
- Võrreldes prognoositud vahemikuga: [üle / sees / alla]
- Mida see järgmise hinnangu jaoks õpetab: [märkus]
```
