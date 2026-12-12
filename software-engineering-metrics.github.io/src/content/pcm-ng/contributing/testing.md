# Testing: di validation suite

## How to run am

```sh
just test
# or
python3 tests/validate.py
```

E dey run from anywhere and need only Python 3 (no third-party package, no
network). E print one line per check and e exit non-zero if any check fail, so
e work for CI and as pre-commit hook.

## Wetin e dey check

- **Di expected topik count** (di constant for di top of di script).
- **Continuous numbering** inside each part, wey start at N.0.
- **H1 match di file name** decimal for every topik.
- **H1 title match `spec/structure.md`** character for character, no be only
  di first decimal.
- **Required section** dey inside every content topik (Part 1 through 8,
  topik N.1 and up), **for exactly di template order**.
- **Minimum word count** for every content topik (1,500 word), wit
  allowlist inside di script for exception wey dem make on purpose.
- **No em-dash** inside any Markdown file.
- **En-dash only between digit**, so "2.1–2.8" pass and everytin else
  fail.
- **No forbidden phrase** ("not only", "but also", "load-bearing").
- **All internal `.md` link resolve.**
- **Prose cross-reference point to real topik**: reference to topik
  number wit no matching file for disk fail, using di same reference
  pattern wey di published site topik-link auto-linking dey use.
- **Wikipedia link well-formed** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` match di file for disk**, for both direction.
- **README, di home page, and di contents page link every topik.**

## Wen check fail

Di failing line name di file and di problem. Common fix:

- Em-dash found: rewrite di sentence to commot di em-dash (U+2014). No just delete am.
- Missing section: add di missing `##` section from di topik template.
- Structure mismatch: you add or rename topik without update
  `spec/structure.md`, or di oda way. Bring dem back into line.
- Broken link: fix di path, or update am after rename.
- Numbering gap: renumber so di part continuous from N.0.

## Pass di validation suite

- `just spell` run [codespell](https://github.com/codespell-project/codespell)
  over di repository. Di configuration, including di false-positive ignore
  list, na di `[tool.codespell]` section inside `pyproject.toml`.
- `just stats` print Markdown report (per-topik word count, thin
  topik, Wikipedia link, reference entry) from `tools/stats.py`.

## Continuous integration

- `.github/workflows/test.yml` run on every pull request and on push to
  non-main branch: di validation suite and codespell. Dis repository no
  build or deploy site; rendering dey happen for di separate
  `software-engineering-metrics.github.io` repository.
- `.github/workflows/links.yml` check external link every week wit
  [lychee](https://github.com/lycheeverse/lychee) (ignore pattern for
  `.lycheeignore`) and keep di result inside one single "Link checker report"
  issue. External link dey out of di PR path on purpose.

## Wetin di test no cover

Di suite check structure and style, no be truth. E no fit tell whether one
reference real or whether prose correct. Check citation and fact by
hand or wit research pass. Wikipedia link existence (different from link form)
also need network check, wey di suite deliberately leave out so e fit run
offline.
