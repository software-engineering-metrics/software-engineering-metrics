# 9.4 Veidnes

Kopējamas un ielīmējamas veidnes atkārtotiem dokumentiem. Izstrādāti, aizpildīti pirmo divu piemēri atrodas [`docs/examples/`](../piemeri/parskats.md).

## Metriku hartas veidne

```markdown
# Metriku harta: [komandas vai metriku kopas nosaukums]

- **Komanda:** [atbildīgā komanda]
- **Īpašnieks:** [nosaukta persona vai loma]
- **Pārskatīta:** [ritms, piem. reizi ceturksnī]

## Mērķis

[Viens vai divi teikumi: ko šī harta regulē un kāpēc.]

## Ko mēs izsekojam

| Metrika | Patiesības avots | Īpašnieks |
| --- | --- | --- |
| [metrika] | [sistēma] | [nosaukts īpašnieks] |

## Ne-mērķi

[Skaidrs apgalvojums par to, kam šīs metrikas netiek izmantotas, piem.
individuālā snieguma novērtēšanai, komandu rangēšanai bez konteksta.]

## Aizsargbarjeras

[Katrai stimulētai metrikai nosauciet tās savienoto aizsargbarjeru un to, kādu
manipulācijas modeli tā pieķer.]

## Pārskata ritms

[Kad un kā šī harta tiek pārskatīta; kas izraisa metrikas
atcelšanu.]
```

## Informācijas paneļa specifikācijas veidne

```markdown
# Informācijas paneļa specifikācija: [informācijas paneļa nosaukums]

## Auditorija

[Kam šis informācijas panelis paredzēts un kādu lēmumu tas informē. Skaidri norādiet,
ja tas nav paredzēts individuālai novērtēšanai.]

## Flīzes (attēlošanas secībā)

1. **[Metrikas nosaukums]**, [laika logs], [diagrammas veids]. [Jebkādas konkrētas
   vizualizācijas piezīmes: asu noteikumi, anotācijas.]
2. ...

## Vizualizācijas noteikumi

- Asis sākas no nulles, ja vien nav norādīts citādi, ar izņēmumu,
  dokumentētu uz flīzes.
- [Jebkādi citi projektam specifiski godīguma noteikumi.]

## Atsvaidzināšanas ritms

[Cik bieži katra flīze atjaunojas un no kāda avota.]

## Ko šis informācijas panelis apzināti izslēdz

[Nosauciet visu, kas apzināti atstāts ārpus, un kāpēc, piem. individuālās aktivitātes
skaitļus.]
```

## Metriku pārskata sapulces darba kārtības veidne

```markdown
# Metriku pārskats: [datums]

## Dalībnieki

[Vārdi un lomas]

## Pārskatītās metrikas

Katrai metrikai:
- Pašreizējais rādījums un tendence
- Jebkāda kustība ārpus parastās variācijas (tēma 1.6)
- Savienotās aizsargbarjeras statuss, ja piemērojams
- Lēmums, ko šis rādījums informē, ja tāds ir

## Piedāvātās jaunās metrikas

[Izvadiet katru cauri jaunas metrikas pārskata kontrolsarakstam, tēma 9.3.]

## Atcelšanai apsvērtās metrikas

[Kuras metrikas pēdējos divos ciklos nav informējušas nevienu lēmumu?]

## Darbības punkti

| Punkts | Īpašnieks | Termiņš |
| --- | --- | --- |
| | | |
```

## Nevainojošas pēcanalīzes veidne

```markdown
# Pēcanalīze: [incidenta nosaukums], [datums]

## Kopsavilkums

[Viens rindkopa: kas notika, ietekme uz lietotājiem, ilgums.]

## Laika skala

- Atklāšana: [laiks, kā atklāts]
- Apstiprināšana: [laiks, kas reaģēja]
- Atrisināšana: [laiks, kas to novērsa]

## Smagums

[Klasifikācija pēc dokumentētiem kritērijiem, tēma 6.2.]

## Pirmcēlonis

[Kas ļāva tam notikt, formulēts kā sistēmas jautājums, nevis
individuāls.]

## Kas noritēja labi

[Konkrētas lietas, kas darbojās reaģēšanā.]

## Darbības punkti

| Punkts | Īpašnieks | Termiņš |
| --- | --- | --- |
| | | |

## Pēcpārbaude

[Apstiprinājums, ka darbības punkti tika izsekoti līdz pabeigšanai, nākamajā
pārskata ciklā.]
```

## ROI pamatojuma veidne

```markdown
# ROI pamatojums: [iniciatīvas nosaukums]

## Izmaksas (kopējās īpašumtiesību izmaksas, tēma 5.5)

- Sākotnējās: [izstrādes izmaksas]
- Pastāvīgās: [uzturēšana, infrastruktūra, atbalsts, gadā]
- Iespēju izmaksas: [ko citu šī kapacitāte būtu varējusi paveikt]

## Ieguvums (dokumentēti pierādījumi, tēmas 5.1-5.3)

- [1. ieguvums], pierādīts ar [datu avots]
- [2. ieguvums], pierādīts ar [datu avots]

## Diapazons un pieņēmumi

- Konservatīvs scenārijs: [skaitlis]
- Optimistisks scenārijs: [skaitlis]
- Galvenais pieņēmums, kas nosaka diapazonu: [nosauciet to]

## Apsvērtie un izslēgtie sajaukuma faktori

[Kas vēl varētu izskaidrot paredzēto ieguvumu un kāpēc tas tika izslēgts
vai ņemts vērā.]

## Pārbaude pēc pabeigšanas (aizpildiet pēc iniciatīvas pabeigšanas)

- Faktiskais rezultāts: [skaitlis]
- Salīdzinājumā ar paredzēto diapazonu: [virs / robežās / zem]
- Ko tas mums māca nākamajai aplēsei: [piezīme]
```
