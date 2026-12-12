# Navigatioun: wéi déi generéiert Dateien funktionéieren

Pro Locale ginn véier Navigatiounsartefakte aus den Themen vun där Locale generéiert, net vun Hand geschriwwen (plus `README.md`, eemol fir d'Referenz-Locale `en-gb-oxendict` generéiert):

- `README.md` (d'Inhaltsverzeechnes op der Repository-Haaptsäit; nëmmen Referenz-Locale)
- `locales/<locale>/index.md` (d'Haaptsäit vun der publizéierter Websäit)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (de Sujetsindex, mat Linken)

Si ginn duerch [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py) produzéiert. Editéiert se net vun Hand, well déi nächst Generatioun Är Ännerung iwwerschreift.

## Wéini nei generéieren

Lafft `just nav` (oder `python3 tools/gen_nav.py`), wann Dir:

- en Thema derbäisetzt, ewechhëlt, ëmbenennt oder ëmnummeréiert, oder
- d'`# N.M Titel`-Iwwerschrëft vun engem Thema ännert (d'Inhaltsverzeechnes benotzt se).

Lafft fir d'éischt `python3 tools/localize.py`, wann Dir eppes ënner `locales/en-gb-oxendict/` geännert hutt, sou datt d'Themen vun deenen aneren dräi Locales (an hir generéiert Titelen) aktuell sinn, ier `gen_nav.py` se liest; kuckt [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Wéi et funktionéiert

Fir all Locale liest `gen_nav.py` all `locales/<locale>/topics/*.md`-Datei, sortéiert no Dezimalnummer, gruppéiert no Deel a:

- baut d'Deel-fir-Deel-Inhaltsverzeechnes aus dem H1-Titel vun all Thema,
- schreift se an `locales/<locale>/index.md` an `locales/<locale>/front-matter/table-of-contents.md` (a, nëmmen fir d'Referenz-Locale, `README.md`),
- scannt déi substantiell Themen (Deeler 1 bis 8) no enger fixer Lëscht vu Schlësselbegrëffer a schreift de Sujetsindex an `locales/<locale>/topics/09-07-index.md`.

Den gedeelten Boilerplate-Text (den Aféierungsparagraph, "Wéi een dëst Buch liest", "Duerchgräifend Themen" an d'Deeltitelen) gëtt op déiselwecht Manéier lokaliséiert wéi d'Thema-Prosa, iwwer d'Locale-Funktioune vum `tools/localize.py`, sou datt déi generéiert Säiten a jiddereger Locale natierlech liesen.

D'Deeltitele liewen am `PART_TITLES`-Dictionnaire no uewen am Skript. De Generator benotzt Deelkäpp mat Doppelpunkt ("Part 2: Delivery and Flow Metrics"), ni Geduechtsstrécher.

## Wat et net beréiert

D'Spezifikatioun an der Wuerzel vum Repository (`spec/index.md`, `spec/structure.md` a seng Begleeder) ass déi vun Hand geschriwwe Quell vun der Wourecht. De Generator schreift se net, a se ass net Deel vun der publizéierter Websäit. Wann Dir d'Struktur ännert, aktualiséiert `spec/structure.md` selwer, lafft dann `just nav` fir déi ofgeleet Dateien an `just test`, fir ze bestätegen, datt alles zesummepasst.
