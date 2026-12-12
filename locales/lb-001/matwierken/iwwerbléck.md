# Matwierken

Merci, dass Dir hëlleft, dëst Buch ze verbesseren. Bäiträg vun all Gréisst si wëllkomm, vun enger Tippfeelerkorrektur bis zum Schreiwe vun engem neien Thema.

## Grondreegelen

D'Buch follegt engem strenge Haus-Stil. D'Essentiell:

- Keng Geduechtsstrécher (em-dashes). Benotzt e Komma, en Doppelpunkt, Klammeren oder zwee Sätz.
- Keng Standardformuléierungen ("not only ... but also", "load-bearing" an ähnlech).
- Waarm, einfach, direkt Schreiwen. Sprécht de Lieser mat "Dir" un. Kuerz Sätz.
- Definéiert Begrëffer bei der éischter Notzung. Verlinkt Schlësselkonzepter bei der éischter Ernimmung op Wikipedia.
- Nëmmen real Referenzen.
- All Thema iwwer eng Metrikfamill nennt säi Manipulatiounsvektor a säi Guardrail.

Déi voll Reegele sinn am `spec/conventions.md` an der Wuerzel vum Repository, an déi kuerz Versioun sinn d'[Stilreegelen](stilreegelen.md). D'Tester setzen déi mechanesch Deeler duerch.

## Opsetzen

Dir braucht Python 3 a [just](https://github.com/casey/just). Dëst Repository hält dem Buch säin Inhalt a seng Spezifikatioun, plus de SvelteKit-Site (`software-engineering-metrics.github.io/`), deen se an déi publizéiert Websäit ëmsetzt.

```sh
just         # Aufgaben opléisten
just test    # d'Validatiounssuite lafen
just nav     # déi generéiert Navigatiounsdateie nei generéieren
just stats   # Thema- a Wuertzuelen
```

## Eng Ännerung maachen

1. Liest de relevante Leitfuedem: [Schreiwen](schreiwen.md) fir Themen, [Navigatioun](navigatioun.md) fir déi generéiert Dateien, [Testen](testen.md) fir d'Tester.
2. Maacht déi klengst Ännerung, déi d'Aarbecht mécht.
3. Wann Dir en Thema derbäigesat, ewechgeholl, ëmbenannt oder ëmnummeréiert hutt, aktualiséiert `spec/structure.md` an der Wuerzel vum Repository a lafft `just nav`.
4. Lafft `just test`. Et muss duerchgoen.
5. Setzt eng Eenzeilen-Entrée an dat [Ännerungsprotokoll](../projet/ännerungsprotokoll.md) ënner **Unreleased**.

## Un wat een schaffe kann

- Feeler, onkloer Passagen oder verale Referenzen fixéieren.
- Beispiller verbesseren, besonnesch konkret Entreprisen- a Regierungsbeispiller.
- Zitater géint real Quelle verifizéieren.
- Lücken an der Ofdeckung vun engem Thema zoumaachen, ouni d'Template ze briechen.

## Wat een vermeide soll

- Editéiert déi generéiert Dateien net vun Hand (`README.md`, den `index.md` vun all Locale, `front-matter/table-of-contents.md` an `topics/09-07-index.md`). Ännert amplaz d'Themen a lafft `just nav`.
- Editéiert `en-001`, `en-gb` oder `en-us` net direkt; si ginn duerch `tools/localize.py` aus `en-gb-oxendict` ofgeleet.
- Setzt keen Thema derbäi, ouni och `spec/structure.md` ze aktualiséieren.
- Féiert keng Geduechtsstrécher oder déi verbuede Formuléierunge a; d'Tester feelen dann.

## Problemer mellen

Mecht en Issue op, deen de Problem, d'Datei an d'Thema beschreift an, wou relevant, déi korrekt Quell oder Referenz. Kleng, spezifesch Meldunge si fir ze beaarbechte am einfachsten.
