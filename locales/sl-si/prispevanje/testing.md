# Testiranje: preveritveni nabor

## Zagon

```sh
just test
# ali
python3 tests/validate.py
```

Teče od koderkoli in potrebuje le Python 3 (brez paketov tretjih oseb, brez
omrežja). Za vsako preverjanje izpiše eno vrstico in se konča z neničelno kodo,
če katero ne uspe, zato deluje v CI in kot kljuka pred commitom.

## Kaj preverja

- **Pričakovano število tem** (konstanta na vrhu skripte).
- **Neprekinjeno oštevilčenje** znotraj vsakega dela, začenši z N.0.
- **H1 se ujema z imenom datoteke** (decimalka) pri vsaki temi.
- **Naslovi H1 se ujemajo s `spec/structure.md`** znak za znakom, ne le po
  vodilni decimalki.
- **Zahtevani razdelki** so v vsaki vsebinski temi (deli 1 do 8, tema N.1 in
  naprej), **v natanko vrstnem redu predloge**.
- **Najmanjše število besed** v vsaki vsebinski temi (1.500 besed), s seznamom
  dovoljenih izjem v skripti za namerne izjeme.
- **Brez dolgih pomišljajev** v nobeni datoteki Markdown.
- **Kratki pomišljaji le med števkami,** zato »2.1–2.8« uspe, vse drugo ne.
- **Brez prepovedanih fraz** (»not only«, »but also«, »load-bearing«).
- **Vse notranje povezave `.md` se razrešijo.**
- **Navzkrižni sklici v prozi kažejo na prave teme:** sklic na številko teme
  brez ustrezne datoteke na disku ne uspe, z istim vzorcem sklica, kot ga
  samodejno povezovanje tem na objavljenem spletišču uporablja.
- **Povezave na Wikipedijo so pravilno oblikovane** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` se ujema z datotekami na disku,** v obe smeri.
- **README, domača stran in stran z vsebino povezujejo vsako temo.**

## Ko preverjanje ne uspe

Neuspela vrstica imenuje datoteko in težavo. Pogosti popravki:

- Najden dolgi pomišljaj: poved preoblikujte in znak (U+2014) odstranite. Ne
  zbrišite ga le.
- Manjkajoči razdelek: dodajte manjkajoči razdelek `##` iz predloge teme.
- Neskladje zgradbe: dodali ali preimenovali ste temo brez posodobitve
  `spec/structure.md` ali obratno. Uskladite ju.
- Prekinjena povezava: popravite pot ali jo po preimenovanju posodobite.
- Vrzel v oštevilčenju: preštevilčite, da je del neprekinjen od N.0.

## Onkraj preveritvenega nabora

- `just spell` zažene [codespell](https://github.com/codespell-project/codespell)
  nad repozitorijem. Nastavitve s seznamom lažno pozitivnih so v razdelku
  `[tool.codespell]` v `pyproject.toml`.
- `just stats` iz `tools/stats.py` izpiše poročilo v Markdownu (število besed po
  temah, tanke teme, povezave na Wikipedijo, vnosi virov).

## Nenehna integracija

- `.github/workflows/test.yml` teče ob vsakem pull requestu in ob potiskih v
  veje, ki niso glavna: preveritveni nabor in codespell. Ta repozitorij ne gradi
  in ne uvaja spletišča; upodabljanje poteka v ločenem repozitoriju
  `software-engineering-metrics.github.io`.
- `.github/workflows/links.yml` tedensko preverja zunanje povezave z
  [lychee](https://github.com/lycheeverse/lychee) (vzorci za prezrtje v
  `.lycheeignore`) in rezultate hrani v eni zadevi »Link checker report«.
  Zunanje povezave so namerno zunaj poti PR.

## Česa testi ne pokrivajo

Nabor preverja zgradbo in slog, ne resnice. Ne more povedati, ali je vir
resničen ali proza točna. Navedbe in dejstva preverite ročno ali z
raziskovalnim prehodom. Obstoj povezave na Wikipedijo (v nasprotju z obliko
povezave) zahteva tudi preverjanje omrežja, ki ga nabor namerno izpušča, da
lahko teče brez povezave.
