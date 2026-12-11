# Testimine: valideerimiskomplekt

## Käivitamine

```sh
just test
# or
python3 tests/validate.py
```

See töötab igalt poolt ja vajab ainult Python 3 (ei kolmanda osapoole pakette, ei võrku). See prindib iga kontrolli kohta ühe rea ja lõpetab nullist erineva koodiga, kui mõni kontroll ebaõnnestub, seega töötab see CI-s ja eel-commit'i haagina.

## Mida see kontrollib

- **Oodatud teemade arv** (konstant skripti alguses).
- **Järjestikune numeratsioon** igas osas, alates N.0-st.
- **H1 vastab failinime** kümnendnumbrile igal teemal.
- **H1 pealkirjad vastavad failile `spec/structure.md`** märk-märgilt, mitte ainult algava kümnendnumbri osas.
- **Nõutud jaotised** on olemas igas sisuteemas (1. kuni 8. osa, teema N.1 ja edasi), **täpselt malli järjekorras**.
- **Minimaalne sõnade arv** igale sisuteemale (1500 sõna), skriptis lubatud erandite loendiga.
- **Mitte ühtegi em-kriipsu** üheski Markdown failis.
- **En-kriipsud ainult numbrite vahel**, nii et „2.1–2.8" läbib ja kõik muu ebaõnnestub.
- **Mitte ühtegi keelatud fraasi** („not only", „but also", „load-bearing").
- **Kõik sisemised `.md` lingid lahenevad.**
- **Jooksva teksti ristviited osutavad päris teemadele**: viide teemanumbrile, millele pole kettal vastavat faili, ebaõnnestub, kasutades sama viitemustrit, mida avaldatud sait kasutab teemalinkide automaatseks loomiseks.
- **Wikipedia lingid on korrektse kujuga** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` vastab kettal olevatele failidele**, mõlemas suunas.
- **README, avaleht ja sisukorra leht lingivad iga teemat.**

## Kui kontroll ebaõnnestub

Ebaõnnestuv rida nimetab faili ja probleemi. Levinud parandused:

- Leiti em-kriips: sõnastage lause ümber, et märk U+2014 eemaldada. Ärge lihtsalt kustutage seda.
- Puuduv jaotis: lisage teema mallist puuduv `##` jaotis.
- Struktuuri lahknevus: lisasite või nimetasite teema ümber ilma `spec/structure.md` uuendamata või vastupidi. Viige need taas kooskõlla.
- Katkine link: parandage rada või uuendage seda pärast ümbernimetamist.
- Numeratsiooni lünk: nummerdage ümber, nii et osa oleks N.0-st järjestikune.

## Valideerimiskomplektist edasi

- `just spell` käivitab hoidlal tööriista [codespell](https://github.com/codespell-project/codespell). Seadistus, sealhulgas valepositiivsete ignoreerimisloend, on failis `pyproject.toml` jaotises `[tool.codespell]`.
- `just stats` prindib Markdown aruande (teemade sõnade arv, õhukesed teemad, Wikipedia lingid, viidete kirjed) skriptist `tools/stats.py`.

## Pidev integratsioon

- `.github/workflows/test.yml` käivitub iga pull requesti ja tõugete puhul mitte-main harudesse: valideerimiskomplekt ja codespell. See hoidla ei ehita ega juuruta saiti; renderdamine toimub eraldi hoidlas `software-engineering-metrics.github.io`.
- `.github/workflows/links.yml` kontrollib välislinke kord nädalas tööriistaga [lychee](https://github.com/lycheeverse/lychee) (ignoreerimismustrid failis `.lycheeignore`) ja hoiab tulemused ühes piletis „Link checker report". Välislingid on pull requesti teelt tahtlikult väljas.

## Mida testid ei kata

Komplekt kontrollib struktuuri ja stiili, mitte tõde. See ei oska öelda, kas viide on päris või jooksev tekst täpne. Kontrollige viiteid ja fakte käsitsi või uurimiskäiguga. Wikipedia linkide olemasolu (erinevalt lingi kujust) vajab samuti võrgukontrolli, mille komplekt jätab teadlikult välja, et see töötaks võrguühenduseta.
