# Piemērs: metriku harta maksājumu platformas komandai

Metriku hartas piemērs, tāda viena lapa dokumenta, kādu apraksta [tēma 1.4, Metriku pārvaldība un īpašumtiesības](../chapters/01-04-metriku-parvaldiba-un-ipasumtiesibas.md). Svarīga ir forma: norādīts mērķis, skaidrs ne-mērķis, nosaukti īpašnieki un pārskata ritms. Tik īsa harta ir paredzēta lasīšanai, nevis arhivēšanai.

- **Komanda:** Maksājumu platforma
- **Īpašnieks:** Platformas inženierijas vadītājs
- **Pārskatīta:** Reizi ceturksnī, platformas pārskatā

## Mērķis

Šī harta regulē metrikas, ko maksājumu platformas komanda izseko par savu piegādi un uzticamību. Tā pastāv, lai ikviens, komandas iekšienē un ārpus tās, varētu redzēt, kas tiek mērīts, kāpēc un kam tas nav paredzēts.

## Ko mēs izsekojam

| Metrika | Patiesības avots | Īpašnieks |
| --- | --- | --- |
| Izvietošanas biežums | CI/CD cauruļvads | Platformas vadītājs |
| Izmaiņu izpildes laiks | Git plus izvietošanas cauruļvads | Platformas vadītājs |
| Izmaiņu kļūmju īpatsvars | Incidentu izsekotājs, atzīmēts pa izvietošanām | Dežūru vadītājs |
| Neveiksmīgas izvietošanas atkopšanas laiks | Incidentu izsekotājs | Dežūru vadītājs |
| P99 API latentums (SLI) | Novērojamības platforma | SRE vadītājs |
| Kļūdu budžeta izdegšana | Novērojamības platforma | SRE vadītājs |

## Ne-mērķi

Šīs metrikas nekad netiek izmantotas, ne atsevišķi, ne kombinācijā, lai rangētu inženierus, vērtētu snieguma pārskatus vai salīdzinātu šo komandu ar citas komandas ceļa karti, nesalīdzinot arī apjomu, personālu un sistēmas briedumu. Jebkuram lietojumam ārpus iepriekš norādītā mērķa vajag inženierijas direktora un pašas komandas piekrišanu.

## Aizsargbarjeras

Katra iepriekš minētā metrika, kas nes stimulu, ir savienota ar aizsargbarjeru. Izmaiņu izpildes laiks tiek vērots līdzās izmaiņu kļūmju īpatsvaram, lai komanda nevarētu uzlabot savu ātruma skaitli, izlaižot riskantākas izmaiņas. Izvietošanas biežums tiek vērots līdzās kļūdu budžeta izdegšanai tā paša iemesla dēļ.

## Pārskata ritms

Komanda pārskata šo hartu katru ceturksni. Metrika, kas divos secīgos ceturkšņos nav mainījusi nevienu lēmumu, ir kandidāte atcelšanai.
