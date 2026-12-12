# Helep out

Thank you say you dey help improve dis book. Contribution of all size dey
welcome, from to fix typo to to write new topik.

## Ground rule

Di book follow strict house style. Di main ones:

- No em-dash. Use comma, colon, bracket, or two sentence.
- No stock phrase ("not only ... but also", "load-bearing", and di like).
- Warm, plain, direct writing. Talk to di reader as "you." Short sentence.
- Define term di first time you use am. Link main idea go Wikipedia di first time you mention am.
- Real reference only.
- Every metric-family topik name im gaming vector and im guardrail.

Di full rule dey inside `spec/conventions.md` for di repository root, and di short
version na di [style rules](style-rules.md). Di
test enforce di mechanical part.

## Setup

You need Python 3 and [just](https://github.com/casey/just). Dis repository
hold di book content and specification, plus di SvelteKit site
(`software-engineering-metrics.github.io/`) wey render am into di
published website.

```sh
just         # list tasks
just test    # run the validation suite
just nav     # regenerate the generated navigation files
just stats   # topic and word counts
```

## How to make change

1. Read di guide wey concern: [authoring](authoring.md) for
   topik, [navigation](navigation.md) for di generated
   file, [testing](testing.md) for di test.
2. Make di smallest change wey do di work.
3. If you add, remove, rename, or renumber topik, update
   `spec/structure.md` for di repository root and run `just nav`.
4. Run `just test`. E must pass.
5. Add one-line entry to di [changelog](../project/changelog.md) under **Unreleased**.

## Wetin to work on

- Fix error, part wey no clear, or old reference.
- Improve eksampol, especially solid enterprise and gofament ones.
- Check citation against real source.
- Fill gap for topik coverage without break di template.

## Wetin to avoid

- No edit di generated file by hand (`README.md`, each locale
  `index.md`, `front-matter/table-of-contents.md`, and
  `topics/09-07-index.md`). Change di topik and run `just nav` instead.
- No edit `en-001`, `en-gb`, or `en-us` direct; dem come from
  `en-gb-oxendict` through `tools/localize.py`.
- No add topik without also update `spec/structure.md`.
- No put em-dash or di forbidden phrase; di test go fail.

## How to report problem

Open issue wey describe di problem, di file and topik, and, where e apply,
di correct source or reference. Small, specific report na di easiest to act
on.
