# Iwwer dëse Projet

Projetsdokumentatioun fir d'Buch: wéi et zesummegesat ass, wéi een et baut a kontrolléiert, a wou d'Quell vun der Wourecht läit. Fir d'Buch selwer, kuckt d'[Inhaltsverzeechnes](../index.md).

## Kaart vum Projet

- **D'Buch:** an e puer Locales ënner `locales/` publizéiert; kuckt [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Dës Locale, `en-gb-oxendict/topics/` (63 Dateien), `en-gb-oxendict/front-matter/` an d'Annexen am Deel 9 sinn déi vun Hand geschriwwe Quell; `en-001`, `en-gb` an `en-us` sinn doraus ofgeleet.
- **Quell vun der Wourecht:** `spec/` an der Wuerzel vum Repository (net op der Websäit publizéiert). D'Struktur ass an `spec/structure.md` deklaréiert, d'Schreifreegele sinn an `spec/conventions.md`, an d'Schreifweis ass an `spec/oxford-spelling.md`. Alles anert ass dorop ofgestëmmt gebaut.
- **Tooling:** `tools/localize.py` leet déi aner Locales of; `tools/gen_nav.py` generéiert d'Navigatioun; `tests/validate.py` setzt d'Spezifikatioun duerch; de `justfile` verbënnt se.
- **Orientéierung fir Matwierkender:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) an der Wuerzel vum Repository, an d'Leitfiede vun der [Matwierk-Sektioun](../matwierken/iwwerbléck.md).

## Bauen a kontrolléieren

D'Validatiounssuite leeft op Python 3 ouni aner Ofhängegkeeten a ouni Netzwierkzougang. D'Aufgabe lafen iwwer [just](https://github.com/casey/just).

```sh
just test    # Struktur, Stil, Linken a Spezifikatioun-géint-Plack validéieren
just nav     # déi generéiert Navigatiounsdateie nei generéieren
just check   # nav, dann test
just stats   # Thema- a Wuertzuelen
```

Dës Repository hält dem Buch säin Inhalt a seng Spezifikatioun. Si gëtt duerch déi separat [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io)-Repository an eng Websäit ëmgesat.

## Wéi spezifikatiounsgedriwwen Entwécklung hei funktionéiert

D'Spezifikatioun kënnt als éischt. `spec/structure.md` seet, wéi eng Themen et gëtt a wéi se nummeréiert sinn. `spec/conventions.md` seet, wéi se musse geschriwwe ginn. D'Themen ginn esou geschriwwen, datt se béid erfëllen. `tools/gen_nav.py` leet d'Navigatioun aus den Themen of, an `tests/validate.py` kontrolléiert d'Resultat géint d'Spezifikatioun zeréck. Wann d'Themen an d'Spezifikatioun sech jeemools widdersprieche, feelen d'Tester, wat de Signal ass, se erëm an d'Linn ze bréngen.

Dat hält Drift eraus: eng Ännerung ass nëmme "fäerdeg", wann d'Spezifikatioun, d'Themen, déi generéiert Navigatioun an d'Tester alleguer iwwereneestëmmen.

## Designentscheedungen, déi et wäert si ze kennen

- **Flaach, dezimalnummeréiert Themen.** Dateie sinn `locales/<locale>/topics/PP-CC-slug.md`, deeselwechte Slug a jiddereger Locale. Den Deel ass eng ganz Zuel; d'Thema ass eng Dezimalzuel; N.0 ass d'Deelaféierung. Dat hält stabil Identifikatoren a léisst Tools sortéieren a gruppéieren ouni Verzeechnesbam.
- **Eng vun Hand geschriwwe Locale, dräi ofgeleet.** `en-gb-oxendict` ass Oxford-Schreifweis, de Haus-Stil vun de meeschten internationale Normungsorganer (kuckt `spec/oxford-spelling.md`); `en-001`, `en-gb` an `en-us` ginn mechanesch doraus ofgeleet, sou datt d'Iwwersetzung ni vun der Quell ofdriwwt.
- **Generéiert Navigatioun.** D'Inhaltsverzeechnes, d'Inhaltssäit an de Sujetsindex ginn generéiert, sou datt se ni vun den Themen ofdriften.
- **Offline, ofhängegkeetsfräi Tester.** D'Suite benotzt nëmmen d'Standardbibliothéik, sou datt se iwwerall leeft, inklusiv CI an Pre-Commit-Hooks.
- **Kräizreferenzen bleiwen einfachen Text.** D'Prosa verweist op Themen duerch Dezimalnummer ("kuckt Thema 2.1"), wéi d'Spezifikatioun et verlaangt; d'Rendering-Site ass verantwortlech, dës Referenze an Linken ëmzewandelen.
- **Keng Geduechtsstrécher, duerch Reegel an duerch Test.** Eng bewosst Stilentscheedung, duerchgesat, sou datt se wouer bleift, wéi d'Buch wiisst.
- **All Metrikfamill nennt säi Manipulatiounsvektor.** Dat ass déi eng Reegel an der Template, déi kee Pendant am Schwësterprojet `software-engineering-guide` huet: si existéiert, well dem Buch säi ganze Sujet d'Moossung ass, sou datt de Risiko vun der Moossung selwer éischtrangeg muss sinn, net implizit.

## Weiderféierend Lektür

- [Schreiwen](../matwierken/schreiwen.md) : Themen schreiwen an editéieren.
- [Navigatioun](../matwierken/navigatioun.md) : wéi déi generéiert Dateien funktionéieren.
- [Testen](../matwierken/testen.md) : wat d'Tester kontrolléieren a wéi een Feeler fixéiert.
- [Beispiller](../beispiller/iwwerbléck.md) : kleng, konkret Beispiller.
- [Ännerungsprotokoll](ännerungsprotokoll.md) : Geschicht vun de bemierkenswäerten Ännerungen.
