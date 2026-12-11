# 9.2 Ma'anonin ma'auni da tarin dabaru

Kowace dabara daga littafin, an tattara ta wuri guda. Kowace shigarwa tana ambaton batun da cikakken bayani, har da haɗarin yaudararta da shingen kariya. Yi amfani da wannan a matsayin bincike mai sauri, ba maye gurbin batun kansa ba.

## Ma'aunan gudana (Sashe na 2)

| Ma'auni | Dabara | Batu |
| --- | --- | --- |
| Flow velocity | Ƙidayar abubuwan gudana da aka kammala kowace naúrar lokaci | 2.3 |
| Flow distribution | (Abubuwan da aka kammala na nau'in abin gudana ɗaya) / (Jimlar abubuwan da aka kammala) x 100% | 2.3 |
| Flow time | Lokaci daga abin gudana ya shiga value stream zuwa isar da shi | 2.4 |
| Flow load | Ƙidayar abubuwan gudana da suke aiki ko suke jira a yanzu a cikin value stream | 2.4 |
| Dokar Little | Flow load (aiki a cikin tsari) = Ƙimar isowa x Flow time (cycle time) | 2.4, 2.7 |
| Flow efficiency | Lokacin aiki mai aiki / Jimlar lokacin da ya wuce x 100% | 2.5 |
| Cycle time | Jimlar tsawon matakai: rubuta lamba + ɗauka + bita + gwaji + tura aiki | 2.6 |
| Utilization | Ƙimar isowa / Ƙimar hidima | 2.7 |
| Percent complete and accurate (%C/A) | (Naúrori da za a iya amfani da su a ƙasa ba tare da sake aiki ba) / (Jimlar naúrori) x 100% | 2.8 |
| Rolled throughput yield | %C/A na mataki na 1 x %C/A na mataki na 2 x ... x %C/A na mataki na N | 2.8 |
| Takt time | Lokacin aiki da ake da shi / Buƙatar abokin ciniki a wannan lokaci | 2.8 |
| Time to first review | Lokaci daga buɗe pull request zuwa amsar mai bita ta farko mai ma'ana | 2.9 |
| Deployment frequency | Ƙidayar tura aiki masu nasara zuwa production kowace naúrar lokaci | 2.10 |
| Lead time for changes | Lokaci daga commit na farko zuwa tura aiki mai nasara zuwa production (ba da rahoton matsakaici da kaso na 90) | 2.10 |
| Change failure rate | (Tura aiki da suka haddasa gazawa) / (Jimlar tura aiki) x 100% | 2.10 |
| Failed deployment recovery time | Lokaci daga gano gazawa zuwa ainihin dawo da hidima | 2.10 |

## Ƙwarewar mai haɓakawa (Sashe na 3)

| Ma'auni | Dabara | Batu |
| --- | --- | --- |
| Focus time | Ƙidayar da tsawon tubalan sa'o'i biyu-da-fiye ba tare da katsewa ba kowane mako, daga bayanan kalanda | 3.6 |
| Response rate | (Amsoshin bincike da aka karɓa) / (Gayyatar bincike da aka aika) x 100% | 3.7 |

## Lamba da inganci (Sashe na 4)

| Ma'auni | Dabara | Batu |
| --- | --- | --- |
| Cyclomatic complexity | Hanyoyin masu zaman kansu ta cikin kwararar sarrafawa (gefuna − nodes + 2, bisa McCabe) | 4.1 |
| Test coverage | (Layuka/rassan da gwaje-gwaje suka aiwatar) / (Jimlar layuka/rassa) x 100% | 4.2 |
| Mutation kill rate | (Mutants da tsarin gwaji ya kashe) / (Jimlar mutants da aka gabatar) x 100% | 4.2 |
| Code churn | Layuka da aka ƙara + aka gyara + aka share kowane fayil a tsawon lokaci | 4.3 |
| Hotspot score | Churn x Sarƙaƙiya, an jera kowane fayil | 4.3 |
| Debt carrying cost | Ƙiyasin farashin mai ci gaba na rashin gyara wani abu (aiki mai alaƙa a hankali, haɗarin lahani mafi girma) | 4.5 |

## Samfuri da kasuwanci (Sashe na 5)

| Ma'auni | Dabara | Batu |
| --- | --- | --- |
| Escaped defect rate | (Lahani da suka tsere da aka auna ta tsanani) / (Naúrar isarwa ko lokaci) | 5.1 |
| Initial adoption | (Masu amfani da suka gwada fasalin aƙalla sau ɗaya) / (Masu sauraron da aka nufa) x 100% | 5.2 |
| Retained adoption | (Masu amfani da har yanzu suke amfani da fasalin bayan makonni N) / (Masu amfani da suka gwada shi da farko) x 100% | 5.2 |
| Unit cost | Jimlar farashi (mutane + kayayyakin more rayuwa + kayan aiki) / Naúra mai ma'ana (abokin ciniki, ma'amala) | 5.4 |
| ROI | (Jimlar fa'ida − Jimlar farashin mallaka) / Jimlar farashin mallaka, an gabatar da shi a matsayin kewayo | 5.5 |

## Dogaro, ayyuka, da tsaro (Sashe na 6)

| Ma'auni | Dabara | Batu |
| --- | --- | --- |
| Error budget | (1 − maƙasudin SLO) x Tagar lokaci (misali, 0.1% na kwanaki 30 ≈ mintuna 43) | 6.1 |
| Error budget burn rate | Kasafin kuskure da aka cinye / Kasafin kuskure da aka ware, a wata taga da aka ba | 6.1 |
| MTTD | Lokaci daga farkon matsala zuwa ganowa | 6.2 |
| MTTA | Lokaci daga sanarwar matsala zuwa amincewa | 6.2 |
| MTTR (matsala) | Lokaci daga amincewa zuwa ainihin dawo da hidima | 6.2 |
| On-call page distribution | Pages da kowane mutum ya karɓa, a tagar da take juyawa (ba matsakaicin tawaga ba) | 6.3 |
| Vulnerability time-to-remediate | Lokaci daga gano zuwa ainihin gyara, ana bin diddigi dangane da tsanani | 6.4 |

## Bayanan kula kan amfani da waɗannan dabaru

- **Koyaushe haɗa dabarar sauri ko fitarwa da shingen kariyarta** (batu 1.2): ƙimar gazawar canji da mitar tura aiki da lead time; ƙimar lahani da suka tsere da saurin isarwa; ƙona kasafin kuskure da ayyukan tura aiki.
- **Yi amfani da matsakaici da kaso, ba matsakaicin lissafi ba, ga dabarun da suka dogara da lokaci** (batu 1.6) sai dai idan dabara ta nemi matsakaicin lissafi a fili.
- **Kowace dabara tana buƙatar tsarin tushe da hanyar tattara bayanai da aka rubuta** (batu 1.5) tare da ma'anarta ta lissafi; tawagogi biyu da suke lissafa dabara iri ɗaya daga tushe daban ba za su samar da lambobi masu kwatantuwa ba.
- **Ba a nuna auna ta tsanani a fili a kowace dabara ta sama ba** amma tana aiki duk inda "da aka auna ta tsanani" ya bayyana; duba batun da ya dace don cikakken tsarin rarrabawa.
