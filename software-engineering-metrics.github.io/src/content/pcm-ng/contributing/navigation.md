# Navigation: how di generated file dey work

Per locale, dem generate four navigation artefact from dat locale
topik, no be written by hand (plus `README.md`, wey dem generate once for di
reference locale, `en-gb-oxendict`):

- `README.md` (di table of contents for di repository home page; reference locale only)
- `locales/<locale>/index.md` (di home page of di published site)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (di subject index, wit link)

[`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py)
na im produce dem.
No edit dem by hand, because di next generation go overwrite your
change.

## Wen to regenerate

Run `just nav` (or `python3 tools/gen_nav.py`) anytime you:

- add, remove, rename, or renumber topik, or
- change topik `# N.M Title` heading (di TOC dey use am).

Run `python3 tools/localize.py` first if you change anytin under
`locales/en-gb-oxendict/`, so di oda three locale topik (and dia
generated title) dey up to date before `gen_nav.py` read dem; see
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## How e dey work

For each locale, `gen_nav.py` read every `locales/<locale>/topics/*.md`
file, sort by decimal number, group by part, and:

- build di part-by-part table of contents from each topik H1 title,
- write am into `locales/<locale>/index.md` and
  `locales/<locale>/front-matter/table-of-contents.md` (and, for di
  reference locale only, `README.md`),
- scan di main topik (Part 1 through 8) for fixed list of main
  term and write di subject index go `locales/<locale>/topics/09-07-index.md`.

Di shared standard text (di intro paragraph, "How to read this book",
"Cross-cutting themes", and di part title) dem localize di same way as
topik prose, through `tools/localize.py` locale function, so di generated
page read natural for each locale.

Part title dey live inside di `PART_TITLES` dictionary near di top of di script.
Di generator use colon-style part header ("Part 2: Delivery and Flow
Metrics"), never em-dash.

## Wetin e no dey touch

Di specification for di repository root (`spec/index.md`, `spec/structure.md`,
and dia companion) na di hand-written source of truth. Di generator no dey
write am, and e no be part of di published site. If you change di structure,
update `spec/structure.md` yourself, den run `just nav` for di derived file and
`just test` to confirm say everytin line up.
