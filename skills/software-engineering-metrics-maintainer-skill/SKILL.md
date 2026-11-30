---
name: software-engineering-metrics-maintainer-skill
description: Use when adding, editing, renumbering, or reviewing topics or the spec in this software-engineering-metrics book repository -- enforces the topic template, house style (no em-dash, no stock LLM phrasing, Oxford spelling, Wikipedia links, gaming vector), keeps spec/structure.md in sync with locales/en-gb-oxendict/topics, regenerates navigation, and runs the test/spell workflow before calling a change done. Not for answering a reader's own metrics questions; use software-engineering-metrics-skill for that.
---

# Software engineering metrics: maintaining this repository

Use this skill for any change to the book's own content or structure: adding,
editing, or renumbering a topic, changing anything under `spec/`, or
reviewing a diff against house style. Read `AGENTS.md` at the repository root
first if it isn't already in context; this skill summarizes it into a
checklist but AGENTS.md and the files it links are the source of truth.

## Golden rules (never break these)

1. **No em-dashes** (Unicode U+2014) anywhere. Use a comma, colon,
   parentheses, or two sentences. The narrower dash (U+2013) is allowed only
   in numeric ranges, for example between the two ends of "topics 2.1 to
   2.8."
2. **No stock LLM phrasing**: the paired-correlative-conjunction construction
   the tests forbid (see `FORBIDDEN` in `tests/validate.py`), the figurative
   structural-metaphor adjective it also forbids, "It's important to note,"
   "In today's fast-paced world," and similar filler.
3. **Content topics follow the fixed section order** in
   `locales/en-gb-oxendict/contributing/chapter-template.md`, exactly, with nothing missing.
4. **Define terms on first use** and **link key concepts to Wikipedia** on
   first mention, in prose only, once per topic. Real references only,
   never a fabricated work or URL.
5. **`spec/` is the source of truth for structure and style.** Change
   `spec/structure.md` (topics) or `spec/conventions.md` (style) and the
   topic files together, never one without the other.
6. **Oxford spelling**: `-ize`/`-ization` for Greek-root verbs, British forms
   elsewhere (see `spec/oxford-spelling.md`).
7. **Name the gaming vector.** A topic describing a metric without also
   describing how it gets gamed and what guardrail catches that is not
   finished (topic 1.2 sets this expectation).
8. **`just test` must pass** before a change is done.

## Task guides (load the one you need, not all of them)

- Writing or editing a topic: `locales/en-gb-oxendict/contributing/authoring.md`
- Regenerating navigation: `locales/en-gb-oxendict/contributing/navigation.md`
- Running and understanding the tests: `locales/en-gb-oxendict/contributing/testing.md`
- Full enforceable style rules: `locales/en-gb-oxendict/contributing/style-rules.md` and
  `spec/conventions.md`
- Blank topic template: `locales/en-gb-oxendict/contributing/chapter-template.md`
- Canonical topic manifest: `spec/structure.md`

## Workflow for any change

1. Read the relevant task guide above.
2. Make the smallest change that satisfies the request.
3. If you added, removed, renamed, or renumbered a topic: update
   `spec/structure.md` (and the part's N.0 introduction's topic list, if it
   enumerates one) to match, then run `just nav`. That regenerates
   `README.md`, `locales/en-gb-oxendict/index.md`, `locales/en-gb-oxendict/front-matter/table-of-contents.md`,
   and `locales/en-gb-oxendict/topics/09-07-index.md`. **Never hand-edit those four files**;
   the next `just nav` run overwrites hand edits silently.
4. Run `just test`. Fix everything it reports. Run `just spell` too
   (codespell; CI runs it, `just test` does not).
5. Add a one-line entry to `locales/en-gb-oxendict/project/changelog.md` under **Unreleased**.

## New topic checklist

- File `locales/en-gb-oxendict/topics/PP-CC-slug.md` (a flat file, not a directory, with a sibling `PP-CC-slug.locale-peer-id`): zero-padded part/topic, dash-joined,
  lowercase-dash slug, next contiguous decimal number within its part.
- First heading `# N.M Title` (dotted, unpadded), matching the file's `PP-CC`
  prefix and matching `spec/structure.md`'s title character for character.
- All 13 template sections present, in order: Overview and motivation, Key
  principles, Recommendations, Trade-offs (with a table), six Questions to
  discuss (each with a full supporting paragraph), Sector lens (Startup,
  Small business, Enterprise, Government), Examples (at least one enterprise
  and one government), Business case, Anti-patterns and pitfalls, Maturity
  model (five levels), Ideas for discussion, Key takeaways, References.
- Gaming vector and guardrail stated explicitly for the metric family.
- Roughly 2,000-2,800 words (1,500 minimum, enforced); real references only.
- `spec/structure.md` updated, and the part's N.0 topic list if it has one.
- `just nav` then `just test` both run and clean.

## Locales and generated files

- Hand-edit only `locales/en-gb-oxendict/`; run `python3 tools/localize.py`
  to re-derive `en-001`, `en-gb`, and `en-us`. The translated locales are
  hand-translated and are never touched by that tool.
- Section directory names are per locale and live in
  `spec/section-names.json` (`topics/` in the English locales, `temas/` in
  `es-es`, and so on); read them through `tools/section_names.py`, never
  hardcode `topics`.
- After adding or renaming a topic or locale, also run
  `python3 tools/gen_locale_peer_ids.py` and `just llms` (regenerates
  `llms.txt` and `llms.json` in the site's `static/`; never hand-edit them).

## Common test failures and fixes

| Failure | Fix |
| --- | --- |
| Em-dash found | Reword the sentence; don't just delete the dash. |
| Missing section | Add the missing `##` section from the topic template, in the right position. |
| Structure mismatch | `spec/structure.md` and the files on disk disagree; bring them back in line in both directions. |
| Broken link | Fix the path, or update it after a rename. |
| Numbering gap | Renumber so the part is contiguous starting at N.0. |
| Forbidden phrase | Reword; see the phrase list in the golden rules above. |

## What never to hand-edit

`README.md`, `locales/en-gb-oxendict/index.md`, `locales/en-gb-oxendict/front-matter/table-of-contents.md`, and
`locales/en-gb-oxendict/topics/09-07-index.md` are generated by `tools/gen_nav.py` via
`just nav`. Change the topics and regenerate instead.

## Scale, tooling, and guardrails (verified 2026-11)

- Size: 63 topic files (47 content topics in Parts 1-8, their N.0 introductions, and the 9.x appendices) in 9 parts; `tests/validate.py` asserts exactly 63 per English locale, so adding or removing a topic also means updating that constant and `spec/structure.md`. 77 locale directories exist (4 English variants plus translated locales); see `AGENTS/locales.md` and `spec/locales.md`.
- Canonical guidance: `AGENTS.md`, `AGENTS/{layout,style,locales,translating,tooling,workflow,release,site}.md`, `spec/` (including `section-names.json`, `roadmap.md`, `oxford-spelling.md`).
- Commands: `just test`, `just nav`, `just llms`, `just sitemap` (`tools/gen_sitemap.py`), `just check` (nav, llms, test), `just spell`, `just emdash`, `just stats`; other tools: `tools/localize.py`, `tools/gen_locale_peer_ids.py`, `tools/gen_translated_nav.py`, `tools/section_names.py`.
- **Skills mirror:** `tests/validate.py` fails if `skills/<name>/SKILL.md` differs from `.claude/skills/<name>/SKILL.md`. After editing a skill here, copy it over the `.claude/skills/` twin.
- Site: `software-engineering-metrics.github.io/` is a SvelteKit project with its own `AGENTS.md`; `pnpm content` copies locales into `src/content/` (generated, never hand-edit), `pnpm run check` (svelte-check), `pnpm run build`. The test suite skips the site folder.
- Release: commit, push, and deploy only when asked; a push to main triggers `.github/workflows/deploy.yml` (build, then a redeploy request to the site repo); confirm with `gh run list --limit 3` (see `AGENTS/release.md`). `test.yml` and `links.yml` run PR checks and link checks.
- The checkout may be on a non-main branch from another session; check `git branch` first.
