# Style rule (shared, enforceable)

Di house style for one place. Item wey dem mark "(test)" na
`tests/validate.py` dey enforce dem; violation make di build fail. Di full story version na
`spec/conventions.md` for di repository root.

## Hard rule

- **No em-dash.** Never use di em-dash character (U+2014). Use comma, colon, bracket, or
  two sentence. En-dash (U+2013) dem allow only for number range like
  `1–9` or `2.1–2.8`. (test)
- **No stock phrase.** No use "not only ... but also", "but also", or
  "load-bearing". Avoid "It's important to note", "In today's fast-paced world",
  "It's crucial to consider", "It appears that", "One could argue", and di
  "it's not just X, it's Y" formula. (test, for di first three)
- **Define term di first time you use am.** Write acronym in full and define jargon di first
  time each topik use dem, for eksampol "mean time to recovery (MTTR)."
- **Link main idea go Wikipedia** di first time you mention am, once per topik, for
  prose only. Form: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Never
  inside heading, table, code, or di references section. (link form na test)
- **Real reference only.** Author and title of real work. No invented
  title, author, or URL.
- **Name di gaming vector.** Metric-family topik talk how di metric
  dey get gamed and which guardrail catch am (topik 1.2).

## Voice

- Warm, direct, encouraging. Talk to di reader as "you." Short sentence, plain
  word. Start wit di point.
- Get opinion and dey practical. No favour any vendor. Name product only as real
  eksampol.

## Structure (test)

- Content topik use di exact section order for
  [`chapter-template.md`](chapter-template.md).
- Di first heading na `# N.M Title` (dotted topik number), and e match di file zero-padded `PP-CC` prefix.
- Numbering inside each part dey continuous and start at N.0.

## After you edit

- If you change di set of topik, update `spec/structure.md` and run
  `just nav`.
- Always run `just test`.
