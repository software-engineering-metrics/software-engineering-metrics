# About dis projekt

Projekt documentation for di book: how dem put am together, how to build and
check am, and where di source of truth dey live. For di book imself, see di
[table of contents](../index.md).

## Map of di projekt

- **Di book:** dem publish am for four locale under `locales/`; see
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).
  Dis locale, `en-gb-oxendict/topics/` (63 files), `en-gb-oxendict/front-matter/`,
  and di appendix for Part 9 na di hand-written source; `en-001`,
  `en-gb`, and `en-us` come from am.
- **Source of truth:** `spec/` for di repository root (dem no publish am go di
  site). Di structure dem declare am inside `spec/structure.md`, di writing rule
  inside `spec/conventions.md`, and di spelling inside `spec/oxford-spelling.md`.
  Everytin else dem build to match.
- **Tooling:** `tools/localize.py` derive di oda three locale;
  `tools/gen_nav.py` generate navigation; `tests/validate.py` enforce di
  spec; di `justfile` join dem together.
- **Contributor guidance:**
  [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)
  for di repository root, and di guide dem for di
  [contributing section](../contributing/index.md).

## Build and check

Di validation suite dey run on Python 3 wit no oda dependency and no
network access. Task dey run through [just](https://github.com/casey/just).

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

Dis repository hold di book content and specification. Dem render am
into website through di separate
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io)
repository.

## How specification-driven development dey work here

Di specification come first. `spec/structure.md` talk which topik dey
and how dem number dem. `spec/conventions.md` talk how dem must dey
written. Dem write di topik to satisfy both. `tools/gen_nav.py`
derive di navigation from di topik, and `tests/validate.py` check di
result back against di spec. If di topik and di spec ever disagree, di
test go fail, wey be di signal to bring dem back into line.

Dis keep drift out: change only "done" wen di spec, di topik,
di generated navigation, and di test all gree.

## Design decision wey worth to sabi

- **Flat, decimal-numbered topik.** File dem be
  `locales/<locale>/topics/PP-CC-slug.md`, di same slug for every locale.
  Di part na whole number; di topik na decimal; N.0 na di part
  introdukshon. Dis keep stable identifier and let tool sort and group
  without directory tree.
- **One hand-written locale, three derived.** `en-gb-oxendict` na Oxford
  spelling, di house style of most international standards body (see
  `spec/oxford-spelling.md`); `en-001`, `en-gb`, and `en-us` dem derive from
  am by machine, so translation no ever drift from di source.
- **Generated navigation.** Di table of contents, contents page, and subject
  index dem generate, so dem no ever drift from di topik.
- **Offline test wit no dependency.** Di suite use only di standard
  library so e run anywhere, including CI and pre-commit hook.
- **Cross-reference stay as plain text.** Prose refer to topik by decimal
  number ("see topic 2.1"), as di spec require; di rendering site na im
  responsibility to turn dose reference into link.
- **No em-dash, by rule and by test.** Style choice wey dem make on purpose, enforce
  so e stay true as di book grow.
- **Every metric family name im own gaming vector.** Dis na di one rule
  for di template wey no get equivalent for di sibling
  `software-engineering-guide` projekt: e dey because dis book whole
  subject na measurement, so di risk of measurement imself gats be
  first-class, no be hidden.

## More tin to read

- [Authoring](../contributing/authoring.md) : how to write and edit topik.
- [Navigation](../contributing/navigation.md) : how di generated file dey work.
- [Testing](../contributing/testing.md) : wetin di test check and how to fix failure.
- [Examples](../examples/index.md) : small, solid eksampol.
- [Changelog](changelog.md) : history of notable change.
