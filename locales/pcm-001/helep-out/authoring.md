# Authoring: how to write and edit topik

## Before you write

- Read di [style rules](style-rules.md) and `spec/conventions.md` for di
  repository root.
- Check `spec/structure.md` for di repository root to see where di topik fit
  and which number e suppose get.

## How to write new topik

1. Pick di part and di next free decimal number for dat part. Di numbering dey
   continuous, so new topik usually take di next number after di last one
   for im part.
2. Create `locales/en-gb-oxendict/topics/PP-CC-slug.md` (zero-padded,
   dash-separated prefix, for eksampol `02-01-...`) from di
   [topik template](chapter-template.md). Write am for Oxford spelling (see
   `spec/oxford-spelling.md`); never edit di oda three locale direct.
3. Write to di template. Every content topik need all im section:
   overview, key principles, recommendations, trade-offs (wit table),
   discussion questions, sector lens (startup, small business, enterprise,
   government), examples (one enterprise and one government), business case,
   anti-patterns, five-level maturity model, discussion ideas, key
   takeaways, and references.
4. Name di gaming vector. Every metric family need clear ansa to
   "how team dey make dis number look good without improve di tin wey e
   measure, and which guardrail catch dat" (see topik 1.2).
5. Define term di first time you use am. Add Wikipedia link to main idea di first
   time you mention am, for prose only.
6. Cross-reference related topik by decimal, for eksampol "(topic 2.1)."
7. Add di topik to `spec/structure.md`.
8. If di part introdukshon (N.0) list im topik, add bullet dia.
9. Run `python3 tools/localize.py` to derive di topik into `en-001`,
   `en-gb`, and `en-us`.
10. Run `just nav`, den `just test`.

## How to edit topik wey dey already

- Keep di section order and heading as dem be. Di test check say content
  topik still get every section wey dem require.
- Keep inline definition, Wikipedia link, table, and di reference list
  unless di edit specifically concern dem.
- No put em-dash or di forbidden phrase. If you dey rephrase,
  change di word instead of to drop dash.
- Run `python3 tools/localize.py` after to re-derive `en-001`, `en-gb`,
  and `en-us` from di edited `en-gb-oxendict` source.

## How to rename or renumber

- Rename di file for `locales/en-gb-oxendict/`, update im `# N.M Title`
  heading, update `spec/structure.md`, and update every cross-reference wey
  point to di old number.
- Run `python3 tools/localize.py` to rename di file for di oda three
  locale too (e derive all four from di same relative path).
- Run `just nav` and `just test`. Di test go flag mismatch between di H1
  and di file name, numbering gap, locale wey drift from di source, or
  broken link.

## Reminder about tone

Write like experienced colleague wey want di reader to succeed. Warm, plain,
direct, and useful. Short sentence. No filler.
