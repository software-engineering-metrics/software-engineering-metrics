# Pavyzdys: mokėjimų platformos komandos metrikų chartija

Išplėtotas metrikų chartijos pavyzdys, vieno puslapio dokumento, aprašyto [1.4 temoje, Metrikų valdymas ir atsakomybė](../chapters/01-04-metriku-valdymas-ir-atsakomybe.md). Esmė yra forma: nurodytas tikslas, aiškus ne tikslas, vardiniai savininkai ir peržiūros ritmas. Tokia trumpa chartija skirta skaityti, o ne archyvuoti.

- **Komanda:** Mokėjimų platforma
- **Savininkas:** Platformos inžinerijos vadovas
- **Peržiūrima:** Kas ketvirtį, platformos peržiūroje

## Tikslas

Ši chartija valdo metrikas, kurias mokėjimų platformos komanda seka apie savo pristatymą ir patikimumą. Ji egzistuoja tam, kad visi, komandos viduje ir už jos ribų, galėtų matyti, kas matuojama, kodėl ir kam tai nenaudojama.

## Ką sekame

| Metrika | Tiesos šaltinis | Savininkas |
| --- | --- | --- |
| Diegimų dažnis | CI/CD grandinė | Platformos vadovas |
| Pakeitimų pristatymo laikas | Git ir diegimo grandinė | Platformos vadovas |
| Pakeitimų nesėkmių dažnis | Incidentų sekimo sistema, pažymėta pagal diegimą | Budėjimo vadovas |
| Nepavykusio diegimo atkūrimo laikas | Incidentų sekimo sistema | Budėjimo vadovas |
| P99 API vėlavimas (SLI) | Stebimumo platforma | SRE vadovas |
| Klaidų biudžeto deginimas | Stebimumo platforma | SRE vadovas |

## Ne tikslai

Šios metrikos niekada, atskirai ar kartu, nenaudojamos inžinieriams reitinguoti, veiklos peržiūroms vertinti ar šios komandos palyginti su kitos komandos planu nepalyginus apimties, personalo ir sistemos brandos. Bet koks naudojimas už aukščiau nurodyto tikslo ribų reikalauja inžinerijos direktoriaus ir pačios komandos pritarimo.

## Apsauginės tvoros

Kiekviena aukščiau esanti metrika, turinti paskatą, suporuota su apsaugine tvora. Pakeitimų pristatymo laikas stebimas kartu su pakeitimų nesėkmių dažniu, kad komanda negalėtų pagerinti greičio skaičiaus diegdama rizikingesnius pakeitimus. Diegimų dažnis stebimas kartu su klaidų biudžeto deginimu dėl tos pačios priežasties.

## Peržiūros ritmas

Komanda peržiūri šią chartiją kas ketvirtį. Metrika, kuri dvejus ketvirčius iš eilės nepakeitė jokio sprendimo, yra kandidatė atsisakyti.
