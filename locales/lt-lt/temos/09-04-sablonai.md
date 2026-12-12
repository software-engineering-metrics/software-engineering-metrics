# 9.4 Šablonai

Kopijuojami šablonai pasikartojantiems dokumentams. Išplėtoti, užpildyti pirmųjų dviejų pavyzdžiai yra [`docs/examples/`](../pavyzdziai/apzvalga.md).

## Metrikų chartijos šablonas

```markdown
# Metrikų chartija: [komandos ar metrikų rinkinio pavadinimas]

- **Komanda:** [atsakinga komanda]
- **Savininkas:** [vardinis asmuo ar vaidmuo]
- **Peržiūrima:** [ritmas, pvz., kas ketvirtį]

## Tikslas

[Vienas ar du sakiniai: ką ši chartija valdo ir kodėl.]

## Ką sekame

| Metrika | Tiesos šaltinis | Savininkas |
| --- | --- | --- |
| [metrika] | [sistema] | [vardinis savininkas] |

## Ne tikslai

[Aiškus pareiškimas, kam šios metrikos nenaudojamos, pvz.,
individualiam veiklos vertinimui, komandų reitingavimui be konteksto.]

## Apsauginės tvoros

[Kiekvienai skatinamai metrikai nurodykite jos suporuotą apsauginę tvorą
ir kokį manipuliavimo modelį ji pagauna.]

## Peržiūros ritmas

[Kada ir kaip ši chartija peržiūrima iš naujo; kas sukelia metrikos
atsisakymą.]
```

## Skydelio specifikacijos šablonas

```markdown
# Skydelio specifikacija: [skydelio pavadinimas]

## Auditorija

[Kam skirtas šis skydelis ir kokį sprendimą jis informuoja. Nurodykite
aiškiai, jei jis nėra skirtas individualiam vertinimui.]

## Plytelės (rodymo tvarka)

1. **[Metrikos pavadinimas]**, [laiko langas], [grafiko tipas]. [Bet kokios
   konkrečios vizualizacijos pastabos: ašių taisyklės, anotacijos.]
2. ...

## Vizualizacijos taisyklės

- Ašys prasideda nuo nulio, nebent nurodyta kitaip, su išimtimi,
  dokumentuota plytelėje.
- [Bet kokios kitos projektui specifinės sąžiningumo taisyklės.]

## Atnaujinimo ritmas

[Kaip dažnai atnaujinama kiekviena plytelė ir iš kokio šaltinio.]

## Ką šis skydelis sąmoningai neįtraukia

[Įvardykite viską, kas sąmoningai paliekama, ir kodėl, pvz., individualūs
aktyvumo skaičiai.]
```

## Metrikų peržiūros susitikimo darbotvarkės šablonas

```markdown
# Metrikų peržiūra: [data]

## Dalyviai

[Vardai ir vaidmenys]

## Peržiūrėtos metrikos

Kiekvienai metrikai:
- Dabartinis rodmuo ir tendencija
- Bet koks judėjimas už normalaus svyravimo ribų (1.6 tema)
- Suporuotos apsauginės tvoros būklė, jei taikoma
- Sprendimas, kurį šis rodmuo informuoja, jei toks yra

## Pasiūlytos naujos metrikos

[Kiekvieną peržiūrėkite pagal naujos metrikos peržiūros kontrolinį sąrašą, 9.3 tema.]

## Atsisakyti svarstomos metrikos

[Kurios metrikos neinformavo sprendimo per pastaruosius du ciklus?]

## Veiksmų punktai

| Punktas | Savininkas | Terminas |
| --- | --- | --- |
| | | |
```

## Nekaltinančios pomirtinės analizės šablonas

```markdown
# Pomirtinė analizė: [incidento pavadinimas], [data]

## Santrauka

[Viena pastraipa: kas nutiko, poveikis vartotojams, trukmė.]

## Chronologija

- Aptikimas: [laikas, kaip aptikta]
- Patvirtinimas: [laikas, kas sureagavo]
- Išsprendimas: [laikas, kas ištaisė]

## Sunkumas

[Klasifikacija pagal dokumentuotus kriterijus, 6.2 tema.]

## Pagrindinė priežastis

[Kas leido tam įvykti, įrėminta kaip sistemos, o ne asmens klausimas.]

## Kas sekėsi gerai

[Konkrečios reagavimo dalys, kurios pasiteisino.]

## Veiksmų punktai

| Punktas | Savininkas | Terminas |
| --- | --- | --- |
| | | |

## Tolesni veiksmai

[Patvirtinimas, kad veiksmų punktai sekami iki užbaigimo, per kitą
peržiūros ciklą.]
```

## ROI atvejo šablonas

```markdown
# ROI atvejis: [iniciatyvos pavadinimas]

## Kaina (bendra nuosavybės kaina, 5.5 tema)

- Pradinė: [kūrimo kaina]
- Nuolatinė: [priežiūra, infrastruktūra, palaikymas, per metus]
- Alternatyvinė kaina: [ką kita šis pajėgumas galėjo nuveikti]

## Nauda (dokumentuoti įrodymai, 5.1–5.3 temos)

- [Nauda 1], paremta [duomenų šaltinis]
- [Nauda 2], paremta [duomenų šaltinis]

## Intervalas ir prielaidos

- Konservatyvus atvejis: [figūra]
- Optimistinis atvejis: [figūra]
- Pagrindinė prielaida, lemianti intervalą: [įvardykite]

## Svarstyti ir atmesti painiavos veiksniai

[Kas dar galėtų paaiškinti projektuojamą naudą ir kodėl tai atmesta ar
įskaityta.]

## Patikra po užbaigimo (užpildykite, kai iniciatyva baigiasi)

- Faktinis rezultatas: [figūra]
- Palyginimas su projektuotu intervalu: [aukščiau / viduje / žemiau]
- Ko tai mus moko kitam įverčiui: [pastaba]
```
