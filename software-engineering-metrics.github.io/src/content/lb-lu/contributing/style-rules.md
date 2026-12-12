# Stilreegelen (gedeelt, duerchsetzbar)

De Haus-Stil op engem Plaz. Elementer mat "(test)" gi vun `tests/validate.py` duerchgesat; eng Verletzung léisst de Build feelen. Déi voll narrativ Versioun ass `spec/conventions.md` an der Wuerzel vum Repository.

## Haart Reegelen

- **Keng Geduechtsstrécher (em-dashes).** Benotzt ni de Geduechtsstréch (U+2014). Benotzt e Komma, en Doppelpunkt, Klammeren oder zwee Sätz. Halbgeviertstrécher "–" sinn nëmmen an Zuelebereicher wéi `1–9` oder `2.1–2.8` erlaabt. (test)
- **Keng Standardformuléierungen.** Benotzt net "not only ... but also", "but also" oder "load-bearing". Vermeit "It's important to note", "In today's fast-paced world", "It's crucial to consider", "It appears that", "One could argue" an d'Formel "it's not just X, it's Y". (test, fir déi éischt dräi)
- **Definéiert Begrëffer bei der éischter Notzung.** Erweidert Akronymer a definéiert Jargon, wann all Thema se fir d'éischt benotzt, zum Beispill "mean time to recovery (MTTR)."
- **Verlinkt Schlësselkonzepter op Wikipedia** bei der éischter Ernimmung, eemol pro Thema, nëmmen am Fléisstext. Form: `[Begrëff](https://en.wikipedia.org/wiki/Article_Title)`. Ni an Iwwerschrëften, Tabellen, Code oder der Referenzsektioun. (d'Linkform ass en Test)
- **Nëmmen real Referenzen.** Auteur an Titel vu richtege Wierker. Keng erfonne Titelen, Auteuren oder URLen.
- **Nennt de Manipulatiounsvektor.** En Thema iwwer eng Metrikfamill nennt, wéi d'Metrik manipuléiert gëtt a wéi e Guardrail dat fänkt (Thema 1.2).

## Stëmm

- Waarm, direkt, encouragéierend. Sprécht de Lieser mat "Dir" un. Kuerz Sätz, einfach Wierder. Fänkt mam Punkt un.
- Opinionéiert a praktesch. Verkeefer-neutral. Nennt Produkter nëmmen als faktesch Beispiller.

## Struktur (test)

- Inhaltsthemen benotzen déi exakt Sektiounsreiefolleg an der [`themetemplate.md`](chapter-template.md).
- Dat éischt Heading ass `# N.M Titel` (Dezimalnummer vum Thema), an et passt zum null-opgefëllte `PP-CC`-Präfix vun der Datei.
- D'Nummeréierung bannent all Deel ass kontinuéierlech a fänkt bei N.0 un.

## Nom Editéieren

- Wann Dir d'Set vun Themen geännert hutt, aktualiséiert `spec/structure.md` a lafft `just nav`.
- Lafft ëmmer `just test`.
