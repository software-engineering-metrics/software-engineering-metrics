# Testen: d'Validatiounssuite

## Lafen

```sh
just test
# oder
python3 tests/validate.py
```

Se leeft vun iwwerall an brauch nëmmen Python 3 (keng Drëttpakéiten, kee Netzwierk). Se dréckt eng Zeil pro Kontroll aus a bleift mat engem Net-Null-Exitcode stoen, wann eng Kontroll feelt, sou datt se an CI an als Pre-Commit-Hook funktionéiert.

## Wat se kontrolléiert

- **Déi erwaart Themezuel** (d'Konstant uewen am Skript).
- **Kontinuéierlech Nummeréierung** bannent all Deel, ugefaangen bei N.0.
- **H1 passt zum Dateinumm**-Dezimal fir all Thema.
- **H1-Titele passen zu `spec/structure.md`** Zeechen fir Zeechen, net nëmmen déi féierend Dezimal.
- **Erfuerdert Sektiounen** sinn an all Inhaltsthema präsent (Deeler 1 bis 8, Thema N.1 an méi), **an exakt der Templatereiefolleg**.
- **E Minimum vu Wierder** fir all Inhaltsthema (1.500 Wierder), mat enger Allowlist am Skript fir bewosst Ausnamen.
- **Keng Geduechtsstrécher** an all Markdown-Datei.
- **Halbgeviertstrécher nëmmen tëscht Zifferen**, sou datt "2.1–2.8" duerchgeet an alles anert feelt.
- **Keng verbuede Formuléierungen** ("not only", "but also", "load-bearing").
- **All intern `.md`-Linke léisen op.**
- **Prosa-Kräizreferenze weisen op real Themen**: eng Referenz op eng Themenummer ouni passend Datei op der Plack feelt, mat deemselwechte Referenzmuster, dat d'Auto-Verlinkung vun de Themen op der publizéierter Websäit benotzt.
- **Wikipedia-Linke si korrekt geformt** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` passt zu den Dateien op der Plack**, a béid Richtungen.
- **README, d'Haaptsäit an d'Inhaltssäit verlinken all Thema.**

## Wann eng Kontroll feelt

D'Zeil, déi feelt, nennt d'Datei an de Problem. Heefeg Fixer:

- Geduechtsstréch fonnt: formuléiert de Saz ëm, fir de Geduechtsstréch (U+2014) ewechzehuelen. Läscht en net einfach.
- Sektioun feelt: setzt déi feelend `##`-Sektioun aus dem Themetemplate derbäi.
- Strukturmëssverhältnes: Dir hutt en Thema derbäigesat oder ëmbenannt, ouni `spec/structure.md` ze aktualiséieren, oder ëmgekéiert. Bréngt se erëm an d'Linn.
- Futtise Link: fixéiert de Wee, oder aktualiséiert en no engem Ëmbenennen.
- Nummeréierungslück: nummeréiert ëm, bis den Deel vun N.0 un kontinuéierlech ass.

## Iwwer d'Validatiounssuite eraus

- `just spell` lafft [codespell](https://github.com/codespell-project/codespell) iwwer d'Repository. D'Konfiguratioun, inklusiv d'Ignoréierlëscht fir Falschpositiver, ass d'`[tool.codespell]`-Sektioun an `pyproject.toml`.
- `just stats` dréckt e Markdown-Rapport aus (Wuertzuelen pro Thema, dënn Themen, Wikipedia-Linken, Referenzentréeën) aus `tools/stats.py`.

## Kontinuéierlech Integratioun

- `.github/workflows/test.yml` leeft bei all Pull Request a bei Pushen op Net-Main-Branchen: d'Validatiounssuite an codespell. Dës Repository baut oder deployt keng Websäit; d'Rendering geschitt an der separater `software-engineering-metrics.github.io`-Repository.
- `.github/workflows/links.yml` kontrolléiert extern Linken wöchentlech mat [lychee](https://github.com/lycheeverse/lychee) (Ignoréiermuster an `.lycheeignore`) a hält d'Resultater an engem eenzegen "Link checker report"-Issue. Extern Linke bleiwe bewosst aus dem PR-Wee eraus.

## Net vun den Tester ofgedeckt

D'Suite kontrolléiert Struktur a Stil, net Wourecht. Si kann net soen, ob eng Referenz real ass oder ob d'Prosa korrekt ass. Verifizéiert Zitater a Fakten vun Hand oder mat engem Recherche-Duerchgang. D'Existenz vu Wikipedia-Linken (am Géigesaz zur Linkform) brauch och eng Netzwierkkontroll, déi d'Suite bewosst auslooss, sou datt se offline leeft.
