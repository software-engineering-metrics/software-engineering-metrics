# Ittestjar: is-sett ta' validazzjoni

## Ħaddmu

```sh
just test
# or
python3 tests/validate.py
```

Jaħdem minn kullimkien u jeħtieġ biss Python 3 (l-ebda pakketti ta' partijiet terzi, l-ebda network). Jistampa linja waħda għal kull kontroll u joħroġ b'kodiċi mhux żero jekk xi kontroll ifalli, għalhekk jaħdem f'CI u bħala pre-commit hook.

## X'jiċċekkja

- **L-għadd mistenni ta' suġġetti** (il-kostanti fil-quċċata tal-iskript).
- **Numerazzjoni kontinwa** fi ħdan kull parti, li tibda minn N.0.
- **L-H1 jaqbel mad-deċimali tal-isem tal-fajl** għal kull suġġett.
- **It-titoli H1 jaqblu ma' `spec/structure.md`** karattru b'karattru, mhux biss id-deċimali ewlenin.
- **Is-sezzjonijiet meħtieġa** huma preżenti f'kull suġġett ta' kontenut (Partijiet 1 sa 8, suġġett N.1 'il fuq), **eżattament fl-ordni tal-mudell**.
- **Għadd minimu ta' kliem** għal kull suġġett ta' kontenut (1,500 kelma), b'lista ta' eċċezzjonijiet fl-iskript għal eċċezzjonijiet intenzjonali.
- **L-ebda em-dashes** f'xi fajl Markdown.
- **En-dashes biss bejn ċifri**, sabiex "2.1–2.8" jgħaddi u kollox l-ieħor ifalli.
- **L-ebda frażijiet projbiti** ("not only", "but also", "load-bearing").
- **Il-links interni kollha għal `.md` jissolvew.**
- **Il-kross-referenzi fil-proża jindikaw suġġetti reali**: referenza għal numru ta' suġġett bl-ebda fajl korrispondenti fuq id-diska tfalli, bl-użu tal-istess mudell ta' referenza li juża l-linking awtomatiku tas-suġġetti tas-sit ippubblikat.
- **Il-links tal-Wikipedia huma ffurmati tajjeb** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` jaqbel mal-fajls fuq id-diska**, fiż-żewġ direzzjonijiet.
- **Il-README, il-paġna ewlenija, u l-paġna tal-kontenut jorbtu kull suġġett.**

## Meta kontroll ifalli

Il-linja li tfalli ssemmi l-fajl u l-problema. Soluzzjonijiet komuni:

- Instab em-dash: ifformula s-sentenza mill-ġdid biex tneħħi l-em-dash (U+2014). Tħassarhiex sempliċement.
- Sezzjoni nieqsa: żid is-sezzjoni `##` nieqsa mill-mudell ta' suġġett.
- Nuqqas ta' qbil fl-istruttura: żidt jew semmejt mill-ġdid suġġett mingħajr ma aġġornajt `spec/structure.md`, jew bil-kontra. Ġibhom lura f'qbil.
- Link miksur: irranġa l-mogħdija, jew aġġornaha wara bidla fl-isem.
- Vojt fin-numerazzjoni: innumera mill-ġdid sabiex il-parti tkun kontinwa minn N.0.

## Lil hinn mis-sett ta' validazzjoni

- `just spell` iħaddem [codespell](https://github.com/codespell-project/codespell) fuq ir-repożitorju. Il-konfigurazzjoni, inkluża l-lista ta' pożittivi foloz li jiġu injorati, hija s-sezzjoni `[tool.codespell]` f'`pyproject.toml`.
- `just stats` jistampa rapport Markdown (għadd ta' kliem għal kull suġġett, suġġetti rqaq, links tal-Wikipedia, daħliet ta' referenza) minn `tools/stats.py`.

## Integrazzjoni kontinwa

- `.github/workflows/test.yml` jaħdem fuq kull pull request u fuq pushes għal fergħat mhux main: is-sett ta' validazzjoni u codespell. Dan ir-repożitorju ma jibnix u ma jiskjerax sit; ir-rendering isseħħ fir-repożitorju separat `software-engineering-metrics.github.io`.
- `.github/workflows/links.yml` jiċċekkja l-links esterni kull ġimgħa b'[lychee](https://github.com/lycheeverse/lychee) (mudelli li jiġu injorati f'`.lycheeignore`) u jżomm ir-riżultati f'issue waħda "Link checker report". Il-links esterni jinżammu apposta barra l-mogħdija tal-PR.

## Mhux kopert mit-testijiet

Is-sett jiċċekkja l-istruttura u l-istil, mhux il-verità. Ma jistax jgħid jekk referenza hijiex reali jew jekk il-proża hijiex preċiża. Ivverifika ċ-ċitazzjonijiet u l-fatti bl-idejn jew b'passaġġ ta' riċerka. L-eżistenza tal-links tal-Wikipedia (kuntrarju għall-forma tal-link) teħtieġ ukoll kontroll fuq in-network, li s-sett iħalli barra deliberatament sabiex ikun jista' jaħdem offline.
