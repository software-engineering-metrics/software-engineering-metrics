# Navigazzjoni: kif jaħdmu l-fajls iġġenerati

Għal kull lokal, erba' artefatti ta' navigazzjoni jiġu ġġenerati mis-suġġetti ta' dak il-lokal, mhux miktuba bl-idejn (flimkien ma' `README.md`, iġġenerat darba għal-lokal ta' referenza, `en-gb-oxendict`):

- `README.md` (il-werrej fuq il-paġna ewlenija tar-repożitorju; lokal ta' referenza biss)
- `locales/<locale>/index.md` (il-paġna ewlenija tas-sit ippubblikat)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (l-indiċi tas-suġġetti, bil-links)

Jiġu prodotti minn [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Teditjahomx bl-idejn, għax il-ġenerazzjoni li jmiss se tikteb fuq il-bidla tiegħek.

## Meta terġa' tiġġenera

Ħaddem `just nav` (jew `python3 tools/gen_nav.py`) kull meta:

- iżżid, tneħħi, tibdel l-isem, jew tinnumera mill-ġdid suġġett, jew
- tibdel l-intestatura `# N.M Title` ta' suġġett (il-werrej jużaha).

L-ewwel ħaddem `python3 tools/localize.py` jekk bdilt xi ħaġa taħt `locales/en-gb-oxendict/`, sabiex is-suġġetti tat-tliet lokali l-oħra (u t-titoli ġġenerati tagħhom) ikunu aġġornati qabel ma `gen_nav.py` jaqrahom; ara [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kif jaħdem

Għal kull lokal, `gen_nav.py` jaqra kull fajl `locales/<locale>/topics/*.md`, jirranġahom skont in-numru deċimali, jiġborhom skont il-parti, u:

- jibni l-werrej parti b'parti mit-titlu H1 ta' kull suġġett,
- jiktbu f'`locales/<locale>/index.md` u `locales/<locale>/front-matter/table-of-contents.md` (u, għal-lokal ta' referenza biss, `README.md`),
- jiskennja s-suġġetti sostantivi (Partijiet 1 sa 8) għal lista fissa ta' termini ewlenin u jikteb l-indiċi tas-suġġetti f'`locales/<locale>/topics/09-07-index.md`.

It-test komuni standard (il-paragrafu tal-introduzzjoni, "Kif taqra dan il-ktieb", "Temi trasversali", u t-titoli tal-partijiet) jiġi lokalizzat bl-istess mod bħall-proża tas-suġġetti, permezz tal-funzjonijiet tal-lokal ta' `tools/localize.py`, sabiex il-paġni ġġenerati jinqraw b'mod naturali f'kull lokal.

It-titoli tal-partijiet jinsabu fid-dizzjunarju `PART_TITLES` qrib il-quċċata tal-iskript. Il-ġeneratur juża intestaturi tal-partijiet bi stil ta' żewġ tikek ("Part 2: Delivery and Flow Metrics"), qatt em-dashes.

## X'ma jmissx

L-ispeċifikazzjoni fil-għerq tar-repożitorju (`spec/index.md`, `spec/structure.md`, u l-kumpanni tagħha) hija s-sors tal-verità miktub bl-idejn. Il-ġeneratur ma jikteb xejn fiha, u mhix parti mis-sit ippubblikat. Jekk tibdel l-istruttura, aġġorna `spec/structure.md` int stess, imbagħad ħaddem `just nav` għall-fajls derivati u `just test` biex tikkonferma li kollox jaqbel.
