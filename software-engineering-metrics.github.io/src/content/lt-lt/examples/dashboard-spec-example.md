# Pavyzdys: pristatymo metrikų skydelio specifikacija

Išplėtota skydelio specifikacija pagal [8.1 temą, Inžinerijos metrikų skydelio kūrimas](../chapters/08-01-inzinerijos-metriku-skydelio-kurimas.md). Esmė yra forma: vardinė auditorija, nedaug plytelių, sąžiningas vizualizacijos standartas ir nurodytas atnaujinimo ritmas.

## Auditorija

Inžinerijos vadovybė ir platformos komanda, peržiūrima kas dvi savaites pristatymo peržiūroje. Nėra skirta individualiam veiklos vertinimui.

## Plytelės (rodymo tvarka)

1. **Diegimų dažnis**, paskutinės 4 savaitės, pagal komandą. Linijinė diagrama, savaitiniai intervalai, ašis prasideda nuo nulio.
2. **Pakeitimų pristatymo laikas**, mediana ir 90-asis procentilis, paskutinės 4 savaitės. Stulpelinė diagrama su abiem eilutėmis, ne vien mediana.
3. **Pakeitimų nesėkmių dažnis**, paskutinės 4 savaitės, su komandos sutartu „nesėkmės“ apibrėžimu, susietu iš plytelės.
4. **Nepavykusio diegimo atkūrimo laikas**, mediana, paskutinės 4 savaitės.
5. **Likęs klaidų biudžetas**, dabartinis ketvirtis, pagal paslaugą, procentais.

## Vizualizacijos taisyklės

- Kiekviena tendencijų diagrama rodo bent aštuonis duomenų taškus, niekada ne vieną momentinį vaizdą.
- Ašys prasideda nuo nulio, nebent plytelėje dokumentuota nurodyta išimtis.
- Diegimai, incidentai ir šventės pažymėti laiko juostoje, kad skaitytojas galėtų atskirti tikrą poslinkį nuo triukšmo.
- Jokių dvigubų ašių, jokių 3D efektų, jokių atrinktų datų intervalų.

## Atnaujinimo ritmas

Iš grandinės gaunamos plytelės (diegimų dažnis, pristatymo laikas) atnaujinamos kas valandą. Iš incidentų gaunamos plytelės (pakeitimų nesėkmių dažnis, atkūrimo laikas) atnaujinamos uždarius pomirtinę analizę. Skydelis nurodo savo paskutinio atnaujinimo laiką.

## Ką šis skydelis sąmoningai neįtraukia

Individualių įkėlimų skaičių, individualių sujungimo užklausų skaičių ir kodo eilučių skaičių. Tai aktyvumo metrikos, kurių manipuliavimo istorija gerai dokumentuota ir kurios matuoja pastangas, o ne rezultatą (3.4 tema).
