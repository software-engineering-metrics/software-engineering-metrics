# Schreiwen: Themen schreiwen an editéieren

## Ier Dir schreift

- Liest d'[Stilreegelen](style-rules.md) an `spec/conventions.md` an der Wuerzel vum Repository.
- Kuckt `spec/structure.md` an der Wuerzel vum Repository, fir ze gesinn, wou dat Thema dohinner passt a wéi eng Nummer et soll kréien.

## E neit Thema schreiwen

1. Wielt den Deel an déi nächst fräi Dezimalnummer an deem Deel. D'Nummeréierung ass kontinuéierlech, sou datt en neit Thema normalerweis déi nächst Nummer no dem leschten an sengem Deel kritt.
2. Erstellt `locales/en-gb-oxendict/topics/PP-CC-slug.md` (null-opgefëllt, mat Bindestrécher getrennte Präfix, zum Beispill `02-01-...`) aus dem [Themetemplate](chapter-template.md). Schreift et an Oxford-Schreifweis (kuckt `spec/oxford-spelling.md`); editéiert ni déi aner dräi Locales direkt.
3. Schreift no der Template. All Inhaltsthema brauch all seng Sektiounen: Iwwerbléck, Grondprinzipien, Recommandatiounen, Ofwäiungen (mat enger Tabell), Diskussiounsfroen, eng Sekteure-Perspektiv (Startup, Kleng Entreprise, Grouss Entreprise, Ëffentlech Verwaltung), Beispiller (ee fir Entreprise an ee fir ëffentlech Verwaltung), Businesscase, Anti-Musteren, e fënnefstufegt Reifegradmodell, Diskussiounsiddien, Wichtegst Erkenntnisser a Referenzen.
4. Nennt de Manipulatiounsvektor. All Metrikfamill brauch eng explizit Äntwert op "wéi mécht eng Equipe dës Zuel gutt ausgesinn, ouni dat ze verbesseren, wat se moosst, a wéi e Guardrail fänkt dat" (kuckt Thema 1.2).
5. Definéiert Begrëffer bei der éischter Notzung. Setzt Wikipedia-Linken op Schlësselkonzepter bei der éischter Ernimmung, nëmmen am Fléisstext.
6. Verweist op verwandt Themen duerch Dezimalnummer, zum Beispill "(Thema 2.1)."
7. Setzt d'Thema an `spec/structure.md` derbäi.
8. Wann d'Deelaféierung (N.0) hir Themen opléscht, setzt do e Punkt derbäi.
9. Lafft `python3 tools/localize.py`, fir d'Thema an `en-001`, `en-gb` an `en-us` ofzeleeden.
10. Lafft `just nav`, dann `just test`.

## E bestehend Thema editéieren

- Haalt d'Reiefolleg vun de Sektiounen an d'Iwwerschrëfte intakt. D'Tester kontrolléieren, datt Inhaltsthemen nach ëmmer all erfuerdert Sektioun hunn.
- Behält Inline-Definitiounen, Wikipedia-Linken, Tabellen an d'Referenzlëscht, ausser d'Ännerung geet spezifesch drëms.
- Féiert keng Geduechtsstrécher oder déi verbuede Formuléierunge a. Wann Dir ëmformuléiert, formuléiert nei, amplaz e Stréch anzesetzen.
- Lafft duerno `python3 tools/localize.py`, fir `en-001`, `en-gb` an `en-us` aus der editéierter `en-gb-oxendict`-Quell nei ofzeleeden.

## Ëmbenennen oder ëmnummeréieren

- Benennt d'Datei an `locales/en-gb-oxendict/` ëm, aktualiséiert hir `# N.M Titel`-Iwwerschrëft, aktualiséiert `spec/structure.md` an aktualiséiert all Kräizreferenz, déi op déi al Nummer weist.
- Lafft `python3 tools/localize.py`, fir d'Datei och an deenen aneren dräi Locales ëmzebenennen (et leet all véier aus deene selwechte relative Weeër of).
- Lafft `just nav` an `just test`. D'Tester weisen e Mëssverhältnes tëscht dem H1 an dem Dateinumm, eng Nummeréierungslück, eng Locale, déi vun der Quell ofgewäicht ass, oder e futtise Link un.

## Erënnerung zum Toun

Schreift wéi en erfuerene Kolleg, dee wëll, datt de Lieser Erfolleg huet. Waarm, einfach, direkt an nëtzlech. Kuerz Sätz. Kee Fëllmaterial.
