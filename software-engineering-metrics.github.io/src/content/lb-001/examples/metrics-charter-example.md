# Beispill: Metrik-Charter fir eng Payments-Plattform-Equipe

E ausgeschafft Beispill vun engem Metrik-Charter, vun där Aart Eeséiteg-Dokument, déi am [Thema 1.4, Metriken-Gouvernance a Besëtz](../chapters/01-04-metriken-gouvernance-a-besëtz.md) beschriwwe gëtt. De Punkt ass d'Form: e genannten Zweck, en explizit Net-Zil, benannte Besëtzer an e Review-Rhythmus. E Charter esou kuerz ass geduecht, fir gelies, net archivéiert ze ginn.

- **Equipe:** Payments-Plattform
- **Besëtzer:** Engineering-Manager vun der Plattform
- **Iwwerpréift:** Quartalsweis, bei der Plattform-Review

## Zweck

Dëse Charter regléiert d'Metriken, déi d'Payments-Plattform-Equipe iwwer hir eegen Delivery a Zouverlässegkeet verfollegt. En existéiert, sou datt jiddereen, bannent an ausserhalb vun der Equipe, ka gesinn, wat gemooss gëtt, firwat a wofir et net ass.

## Wat mir verfollegen

| Metrik | Quell vun der Wourecht | Besëtzer |
| --- | --- | --- |
| Deployment-Frequenz | CI/CD-Pipeline | Plattform-Lead |
| Lead Time for Changes | Git plus Deployment-Pipeline | Plattform-Lead |
| Change Failure Rate | Incident-Tracker, pro Deploy markéiert | On-Call-Lead |
| Failed Deployment Recovery Time | Incident-Tracker | On-Call-Lead |
| P99-API-Latenz (SLI) | Observabilitéits-Plattform | SRE-Lead |
| Error-Budget-Burn | Observabilitéits-Plattform | SRE-Lead |

## Net-Ziler

Dës Metriken ginn ni, individuell oder kombinéiert, benotzt, fir Ingenieuren ze ranken, Leeschtungsbewäertungen ze evaluéieren oder dës Equipe mat der Roadmap vun enger anerer Equipe ze vergläichen, ouni och Ëmfang, Besetzung a Systemreife ze vergläichen. All Notzung ausserhalb vum uewe genannten Zweck brauch d'Zoustëmmung vum Engineering-Direkter an der Equipe selwer.

## Guardrails

All Metrik hei driwwer, déi en Incentiv dréit, ass mat engem Guardrail gepaart. D'Lead Time for Changes gëtt niewent der Change Failure Rate beobachtet, sou datt eng Equipe hir Geschwindegkeetszuel net duerch risikoräich Ännerunge verbessere kann. D'Deployment-Frequenz gëtt aus dem selwechte Grond niewent dem Error-Budget-Burn beobachtet.

## Review-Rhythmus

D'Equipe iwwerpréift dëse Charter all Quartal. Eng Metrik, déi an zwee openeen folgende Quartaler keng Entscheedung geännert huet, ass e Kandidat fir d'Pensionéierung.
