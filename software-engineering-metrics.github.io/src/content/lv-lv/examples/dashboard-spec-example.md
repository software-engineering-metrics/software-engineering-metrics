# Piemērs: informācijas paneļa specifikācija piegādes metriku informācijas panelim

Izstrādāta informācijas paneļa specifikācija, sekojot [tēmai 8.1, Inženierijas metriku informācijas paneļa dizains](../chapters/08-01-inzenierijas-metriku-informacijas-panela-dizains.md). Svarīga ir forma: nosaukta auditorija, neliels flīžu skaits, godīgs vizualizācijas standarts un norādīts atsvaidzināšanas ritms.

## Auditorija

Inženierijas vadība un platformas komanda, pārskatīts divnedēļu piegādes pārskatā. Nav paredzēts individuālai snieguma novērtēšanai.

## Flīzes (attēlošanas secībā)

1. **Izvietošanas biežums**, pēdējās 4 nedēļas, pa komandām. Līniju diagramma, nedēļas grozi, ass sākas no nulles.
2. **Izmaiņu izpildes laiks**, mediāna un 90. procentile, pēdējās 4 nedēļas. Joslu diagramma ar abām sērijām, ne tikai mediānu.
3. **Izmaiņu kļūmju īpatsvars**, pēdējās 4 nedēļas, ar komandas saskaņoto „kļūmes“ definīciju, uz kuru ved saite no flīzes.
4. **Neveiksmīgas izvietošanas atkopšanas laiks**, mediāna, pēdējās 4 nedēļas.
5. **Atlikušais kļūdu budžets**, pašreizējais ceturksnis, pa pakalpojumiem, procentos.

## Vizualizācijas noteikumi

- Katra tendences diagramma rāda vismaz astoņus datu punktus, nekad nevis vienu momentuzņēmumu.
- Asis sākas no nulles, ja vien uz flīzes nav dokumentēts norādīts izņēmums.
- Izvietošanas, incidenti un brīvdienas ir anotētas laika skalā, lai lasītājs varētu atšķirt patiesu nobīdi no trokšņa.
- Bez dubultām asīm, bez 3D efektiem, bez atlasītiem datumu diapazoniem.

## Atsvaidzināšanas ritms

No cauruļvada iegūtās flīzes (izvietošanas biežums, izpildes laiks) atsvaidzinās katru stundu. No incidentiem iegūtās flīzes (izmaiņu kļūmju īpatsvars, atkopšanas laiks) atsvaidzinās pēcanalīzes slēgšanas brīdī. Informācijas panelis norāda savu pēdējās atsvaidzināšanas laiku.

## Ko šis informācijas panelis apzināti izslēdz

Individuālos iesūtījumu skaitus, individuālos izmaiņu pieprasījumu skaitus un koda rindu skaitu. Tās ir aktivitātes metrikas ar labi dokumentētu manipulācijas vēsturi un tādas, kas mēra piepūli, nevis rezultātu (tēma 3.4).
