# 9.2 Metriku definīciju un formulu atsauce

Katra grāmatas formula, savākta vienuviet. Katrs ieraksts norāda tēmu ar pilnu aplūkojumu, ieskaitot tās manipulācijas risku un aizsargbarjeru. Izmantojiet to kā ātro uzmeklēšanu, nevis kā pašas tēmas aizstājēju.

## Plūsmas metrikas (2. daļa)

| Metrika | Formula | Tēma |
| --- | --- | --- |
| Plūsmas ātrums | Pabeigto plūsmas elementu skaits uz laika vienību | 2.3 |
| Plūsmas sadalījums | (Viena plūsmas elementu veida pabeigtie elementi) / (Kopā pabeigtie elementi) x 100% | 2.3 |
| Plūsmas laiks | Laiks no plūsmas elementa ienākšanas vērtības plūsmā līdz tā piegādei | 2.4 |
| Plūsmas slodze | Plūsmas elementu skaits, kas pašlaik ir aktīvi vai gaida vērtības plūsmā | 2.4 |
| Litla likums | Plūsmas slodze (nepabeigtais darbs) = Ienākšanas ātrums x Plūsmas laiks (cikla laiks) | 2.4, 2.7 |
| Plūsmas efektivitāte | Aktīvā darba laiks / Kopējais pagājušais laiks x 100% | 2.5 |
| Cikla laiks | Posmu ilgumu summa: kodēšana + paņemšana + pārskatīšana + testēšana + izvietošana | 2.6 |
| Noslodze | Ienākšanas ātrums / Apkalpošanas ātrums | 2.7 |
| Pabeigtu un precīzu vienību procents (%C/A) | (Vienības, kas lietojamas turpmāk bez pārstrādes) / (Kopā vienības) x 100% | 2.8 |
| Saritinātā caurlaidības ražība | 1. posma %C/A x 2. posma %C/A x ... x N. posma %C/A | 2.8 |
| Takta laiks | Pieejamais darba laiks / Klientu pieprasījums šajā periodā | 2.8 |
| Laiks līdz pirmajam pārskatam | Laiks no izmaiņu pieprasījuma atvēršanas līdz pārskatītāja pirmajai būtiskajai atbildei | 2.9 |
| Izvietošanas biežums | Sekmīgu produkcijas izvietošanu skaits uz laika vienību | 2.10 |
| Izmaiņu izpildes laiks | Laiks no pirmā iesūtījuma līdz sekmīgai izvietošanai produkcijā (ziņojiet mediānu un 90. procentili) | 2.10 |
| Izmaiņu kļūmju īpatsvars | (Izvietošanas, kas izraisa kļūmi) / (Kopā izvietošanas) x 100% | 2.10 |
| Neveiksmīgas izvietošanas atkopšanas laiks | Laiks no kļūmes atklāšanas līdz patiesai pakalpojuma atjaunošanai | 2.10 |

## Izstrādātāju pieredze (3. daļa)

| Metrika | Formula | Tēma |
| --- | --- | --- |
| Koncentrēšanās laiks | Nepārtrauktu divu stundu un garāku bloku skaits un ilgums nedēļā, no kalendāra datiem | 3.6 |
| Atbilžu īpatsvars | (Saņemtās aptaujas atbildes) / (Nosūtītie aptaujas uzaicinājumi) x 100% | 3.7 |

## Kods un kvalitāte (4. daļa)

| Metrika | Formula | Tēma |
| --- | --- | --- |
| Ciklomatiskā sarežģītība | Neatkarīgie ceļi caur vadības plūsmu (šķautnes − mezgli + 2, pēc McCabe) | 4.1 |
| Testu pārklājums | (Testu izpildītās rindas/zari) / (Kopā rindas/zari) x 100% | 4.2 |
| Mutāciju iznīcināšanas līmenis | (Testu kopas iznīcinātie mutanti) / (Kopā ieviestie mutanti) x 100% | 4.2 |
| Koda izmaiņu apjoms | Pievienotās + mainītās + dzēstās rindas uz failu laika logā | 4.3 |
| Karstpunkta vērtējums | Izmaiņu apjoms x Sarežģītība, sarindots pa failiem | 4.3 |
| Parāda uzturēšanas izmaksas | Aplēstās pastāvīgās izmaksas par elementa nelabošanu (lēnāks saistītais darbs, paaugstināts defektu risks) | 4.5 |

## Produkts un bizness (5. daļa)

| Metrika | Formula | Tēma |
| --- | --- | --- |
| Izlaisto defektu līmenis | (Smaguma svērtie izlaistie defekti) / (Piegādes vai laika vienība) | 5.1 |
| Sākotnējā pieņemšana | (Lietotāji, kas funkciju izmēģināja vismaz vienreiz) / (Mērķauditorija) x 100% | 5.2 |
| Noturēta pieņemšana | (Lietotāji, kas funkciju joprojām lieto pēc N nedēļām) / (Lietotāji, kas to sākotnēji izmēģināja) x 100% | 5.2 |
| Vienības izmaksas | Kopējās izmaksas (cilvēki + infrastruktūra + rīki) / Nozīmīga vienība (klients, darījums) | 5.4 |
| ROI | (Kopējais ieguvums − Kopējās īpašumtiesību izmaksas) / Kopējās īpašumtiesību izmaksas, pasniegts kā diapazons | 5.5 |

## Uzticamība, operācijas un drošība (6. daļa)

| Metrika | Formula | Tēma |
| --- | --- | --- |
| Kļūdu budžets | (1 − SLO mērķis) x Laika logs (piem., 0,1% no 30 dienām ≈ 43 minūtes) | 6.1 |
| Kļūdu budžeta izdegšanas ātrums | Patērētais kļūdu budžets / Piešķirtais kļūdu budžets noteiktā logā | 6.1 |
| MTTD | Laiks no incidenta sākuma līdz atklāšanai | 6.2 |
| MTTA | Laiks no incidenta paziņojuma līdz apstiprināšanai | 6.2 |
| MTTR (incidents) | Laiks no apstiprināšanas līdz patiesai pakalpojuma atjaunošanai | 6.2 |
| Dežūru izsaukumu sadalījums | Izsaukumi uz katru indivīdu ritošā logā (nevis komandas vidējais) | 6.3 |
| Ievainojamības novēršanas laiks | Laiks no atklāšanas līdz patiesai novēršanai, izsekots pēc smaguma | 6.4 |

## Piezīmes par šo formulu izmantošanu

- **Vienmēr savienojiet ātruma vai izvades formulu ar tās aizsargbarjeru** (tēma 1.2): izmaiņu kļūmju īpatsvaru ar izvietošanas biežumu un izpildes laiku; izlaisto defektu līmeni ar piegādes ātrumu; kļūdu budžeta izdegšanu ar izvietošanas aktivitāti.
- **Laika formulām izmantojiet mediānas un procentiles, nevis vidējos** (tēma 1.6), ja vien formula skaidri neprasa vidējo.
- **Katrai formulai vajag dokumentētu avota sistēmu un vākšanas metodi** (tēma 1.5) līdzās tās matemātiskajai definīcijai; divas komandas, kas aprēķina to pašu formulu no dažādiem avotiem, neradīs salīdzināmus skaitļus.
- **Smaguma svēršana nav skaidri parādīta katrā formulā iepriekš**, bet piemērojama visur, kur parādās „smaguma svērts“; pilno klasifikācijas shēmu skatiet attiecīgajā tēmā.
