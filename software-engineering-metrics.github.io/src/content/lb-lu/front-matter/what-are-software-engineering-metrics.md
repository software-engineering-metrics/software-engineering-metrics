# Wat sinn Software-Engineering-Metriken?

[Software-Engineering-Metriken](https://en.wikipedia.org/wiki/Software_metric) sinn quantitativ Moossnamen, déi benotzt ginn, fir d'Qualitéit, d'Effizienz an den Impakt vu Softwareentwécklungsprozesser, Produkter an Equipen ze bewäerten, ze verfollegen a ze verbesseren. Gutt gemaach handelen se als systemesch Diagnosewierkzäicher: si decken operationell Flaschenhäls op, justifizéieren d'Behiewung vun technesche Scholden a riichten d'Engineering-Aktivitéit un konkrete Geschäftsresultater aus. Schlecht gemaach verzerren se d'Verhalen, beschiedege Vertrauen a belounen genee dat Falscht.

Dëst Buch existéiert, well déi meescht Equipë no Metriken gräifen, ier se entscheet hunn, wofir eng Metrik *ass*. E Dashboard fëllt sech mat allem, wat einfach ze zielen ass, eng Direktioun fänkt un ze froen "ass dës Zuel erop oder erof", a bannent engem Quartal optiméiert d'Equipe d'Zuel amplaz dat Resultat, dat se duerstelle soll. Dëse Versoen huet en Numm, [Goodhart-Gesetz](https://en.wikipedia.org/wiki/Goodhart%27s_law): wann eng Moossung zum Zil gëtt, ass se keng gutt Moossung méi. All Thema vun dësem Buch ass mat deem Gesetz am Réck geschriwwen.

## Déi zwee grondleeënd Kaderen

D'Industrie ass gréisstendeels op zwee fuerschungsbaséiert Kadere fir d'Moossung vun Engineering-Delivery an Equipe-Gesondheet konvergéiert.

**[DORA-Metriken](https://dora.dev/guides/dora-metrics/)** (aus dem DevOps Research and Assessment-Programm) moossen Systemduerchsatz a -stabilitéit: Deployment-Frequenz, Lead Time for Changes, Change Failure Rate a Failed Deployment Recovery Time. Deel 2 vun dësem Buch deckt all véier an engem dedizéierten Referenzthema of, niewent dem Flow Framework, deen et benotzt, fir Delivery- a Flow-Metriken méi breet ze organiséieren, well DORA d'Pipeline-Mechanik gutt moosst, awer näischt doriwwer seet, wéi eng Aart vu Wäert duerch d'Pipeline geet.

**De [SPACE-Kader](https://queue.acm.org/detail.cfm?id=3454124)**, vu Fuerscher bei Microsoft, GitHub an der University of Victoria erstallt, balanceiert rau Duerchsatz mat Entwéckler-Erfahrung iwwer fënnef Dimensiounen: Zefriddenheet a Wuelbefannen, Leeschtung, Aktivitéit, Kommunikatioun a Zesummenaarbecht an Effizienz a Flow. Deel 3 deckt en an der Déift of.

Iwwer dës zwee Kaderen eraus verfollegen Equipë lokal Metriken, no Domän gruppéiert: Code- a Qualitéitsmetriken (Deel 4), Produkt- a Geschäftsmetriken (Deel 5) an Zouverlässegkeets-, Operatiouns- a Sécherheetsmetriken (Deel 6). Deel 7 adresséiert eng Verréckelung, déi schonn am Gaang ass: generativ KI-Tools hunn rauen Code-Output bal gratis gemaach, wat bedeit, datt e puer Metriken, op déi d'Industrie sech zënter engem Joerzéngt verlooss huet, net méi dat bedeiten, wat se fréier bedeit hunn.

## Fir wien dat ass

D'Haaptzilgrupp sinn d'Leit, déi wielen, wat eng Equipe moosst a firwat: Engineering-Leader, Staff- a Principal-Ingenieuren, Plattform- an DevOps-Equipën a Programm- a Produktmanager, déi fir d'éischte Kéier en Metrik-Dashboard oder eng Scorekaart opbauen, oder een reparéieren, dat ugefaang huet, d'Verhalen ze verzerren. Déi sekundär Zilgrupp ass all Ingenieur, deen verstoe wëll, firwat seng Organisatioun verfollegt, wat se verfollegt, a wéi een zeréckdréckt, wann eng Metrik mëssbraucht gëtt.

## Wéi een et liest

Fänkt hei un, liest dann d'[Aféierung](introduction.md), fir ze gesinn, wéi d'Buch organiséiert ass, oder spréngt direkt an d'[Inhaltsverzeechnes](table-of-contents.md). All Thema steet fir sech: et hält seng Prinzipien als éischt fest, gëtt konkret Recommandatiounen, nennt, wéi d'Metrik, déi et ofdeckt, manipuléiert gëtt, an endet mat engem Reifegradmodell, Diskussiounsfroen a Referenzen. Dir musst d'Buch net vun Ufank bis Enn liesen, fir et ze benotzen.
