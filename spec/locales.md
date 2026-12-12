# Locales

The book is published in four English spelling-variant locales, each a
complete copy of every topic, front-matter file, example, contributing guide,
and project file, differing only in spelling, plus 122 hand-translated locales
(see "Translated locales" below). All four keep identical structure, section order, word
counts, and file names; see [structure.md](structure.md) and
[conventions.md](conventions.md), which govern all four equally.

These four are English spelling variants of one authored text, mechanically
derived by `tools/localize.py`. They are not the same thing as a genuinely
*translated* locale (a different language, with its own slugs, that a person
translates by hand): see
[locales-for-global-sharing-with-svelte/index.md](locales-for-global-sharing-with-svelte/index.md)
for that mechanism, and "Planned translated locales" below for the languages
this book intends to add.

| Locale | Name | Spelling |
| --- | --- | --- |
| `en-gb-oxendict` | British English, Oxford spelling | The authoring locale; see [oxford-spelling.md](oxford-spelling.md). |
| `en-001` | International English | Mirrors `en-gb-oxendict`. Oxford spelling is itself the style standard of the UN System and most international standards bodies (ISO, IEC, WHO; see oxford-spelling.md), so there is no separate international spelling to derive. The locale exists in its own right for discoverability in the site's locale picker, and as a hook for any future divergence, rather than as a spelling variant. |
| `en-gb` | British English | `en-gb-oxendict` with `-ize`/`-ization` converted to `-ise`/`-isation`, the one axis that separates Oxford spelling from mainstream British spelling. Every other British feature (colour-family spellings, `-re`, the licence/license and practice/practise noun/verb split, doubled `-ll-`, `-ogue`, `programme`, `artefact`, `judgement`) is identical to `en-gb-oxendict`. |
| `en-us` | American English | A full Americanization of `en-gb-oxendict`: `-our` to `-or`, `-re` to `-er`, `-ce` to `-se`, doubled `-ll-` to single `-l` (and the reverse for `fulfil`/`fulfilment`), `-ogue` to `-og`, `programme` to `program` (American does not distinguish the software sense from the scheme/initiative sense), `artefact` to `artifact`, `judgement`/`acknowledgement` to `judgment`/`acknowledgment`, `sceptical` to `skeptical`, and `analysed` to `analyzed`. |

## `locales/en-gb-oxendict/` is the source

Author and edit topics in `locales/en-gb-oxendict/`. It is the one locale a
person writes by hand; the other three are mechanically derived from it by
[`tools/localize.py`](../tools/localize.py) and are never hand-edited.

After changing anything under `locales/en-gb-oxendict/`, run:

```sh
python3 tools/localize.py
```

This re-derives `en-001`, `en-gb`, and `en-us` from the current
`en-gb-oxendict` content. Run it before `just test`; the test suite checks
all four locales and will fail if a derived locale has drifted from the
source (see [testing.md](../locales/en-gb-oxendict/contributing/testing.md)).

## What the derivation never touches

`tools/localize.py` applies word-level spelling substitutions only outside a
short list of protected regions, so that a locale conversion can never change
meaning, break a link, or corrupt a citation:

- Fenced code blocks, except ` ```markdown ` ones, which hold reader-facing
  template prose (topic 9.4) rather than literal code.
- Inline code spans and markdown link targets (the book's own hard rule from
  [oxford-spelling.md](oxford-spelling.md): never modify a URL).
- Italicized spans (`*...*`), this book's house style for citing a work's
  title in "References and further reading" sections. A real book keeps its
  real published spelling regardless of the surrounding locale, so titles are
  never respelled.
- A short list of literal proper-noun phrases with a fixed real-world
  spelling (for example the *GPRA Modernization Act*), for the same reason.

Every substitution list in `tools/localize.py` is restricted to word forms
verified present in the source text, not the full theoretical vocabulary of
each spelling variant, to keep the derivation auditable.

## Locale directory names

Every directory under `locales/` is named `<language>-<region>`, a lowercase
two-letter language code (or a three-letter ISO 639-3 code where a language has
no two-letter one, such as `bho`), a hyphen, and a region (`cy-gb`, `de-de`) or the
UN M49 "world" code `001` for an international variant (`en-001`, `fr-001`).
`en-gb-oxendict` adds one trailing variant subtag. A bare two-letter name
(`locales/en/`) is never a directory, and is never a site route either (`/en/` is a
404): a locale is served only at its own code. `tests/validate.py` fails if a
two-letter directory appears.

## Every content file carries a `.locale-peer-id`

Alongside its content, every topic, front-matter file, example, contributing
guide, and project file has a sibling `.locale-peer-id` file (same base name,
that extension instead of `.md`): 32 lowercase hex characters plus a trailing
newline, generated and kept in sync by
[`tools/gen_locale_peer_ids.py`](../tools/gen_locale_peer_ids.py). For a given
piece of content, this id is byte-identical across every locale that has that
content, whatever that locale's own slug for it is.

Today, across the four English spelling variants, the id is redundant with
the shared file name (all four use identical slugs). It exists ahead of need:
once a translated locale gives a topic its own native-script or accented slug
(see the sub-spec linked above), the slug can no longer be the join key across
locales, and the peer id is what resolves "this page, in locale X" instead.
`tests/validate.py` checks that every content file has a well-formed,
matching peer id in every locale; run `tools/gen_locale_peer_ids.py` after
adding a topic, before `just test`.

## Translated locales

122 hand-translated locales (a different language, with their own
slugs) are complete, eight of them new languages (Bulgarian, Czech, Polish,
Romanian, Ukrainian, Hebrew, Finnish and Hungarian, with country copies `bg-bg`,
`cs-cz`, `pl-pl`, `ro-ro`, `fi-fi` and `hu-hu`) and `fr-be`, `fr-lu` and `nl-be` copies of `fr-fr` and `nl-nl`. Each has all 63 topics plus the other four sections,
a translated home `index.md` and table of contents, and a section directory
named in its own language (see [Section directory names](#section-directory-names));
`tools/gen_translated_nav.py` refreshes the topic lists from the topic
titles. None is touched by `tools/localize.py`.

| Language | Locales | Relationship |
| --- | --- | --- |
| Arabic | `ar-001`, `ar-eg`, `ar-dz` | identical copies; `ar-eg` is the hand translation; `ar-dz` is a regional locale |
| Bengali | `bn-001`, `bn-bd`, `bn-in` | identical copies; `bn-bd` is the hand translation; `bn-in` is a regional locale |
| Welsh | `cy-001`, `cy-gb` | identical copies; `cy-001` is the hand translation |
| Danish | `da-001`, `da-dk` | identical copies; `da-001` is the hand translation |
| German | `de-001`, `de-de` | identical copies; `de-de` is the hand translation |
| Spanish | `es-001`, `es-es`, `es-mx` | `es-es` started as a copy of `es-001` plus a terminology pass (below); `es-mx` is a regional locale |
| French | `fr-001`, `fr-fr`, `fr-ca` | identical copies; `fr-fr` is the hand translation; `fr-ca` is a regional locale |
| Hindi | `hi-001`, `hi-in` | identical copies; `hi-001` is the hand translation. The directory `locales/hi-id` is a stale duplicate from before `hi-in` existed (`id` is Indonesia, not India); it is not served and should be deleted. |
| Indonesian | `id-001`, `id-id`, `id-my` | identical copies; `id-id` is the hand translation; `id-my` is a regional locale |
| Icelandic | `is-001`, `is-is` | identical copies; `is-is` is the hand translation |
| Italian | `it-001`, `it-it` | identical copies; `it-it` is the hand translation |
| Japanese | `ja-001`, `ja-jp` | identical copies; `ja-jp` is the hand translation |
| Korean | `ko-001`, `ko-kr` | identical copies; `ko-kr` is the hand translation |
| Dutch | `nl-001`, `nl-nl` | identical copies; `nl-nl` is the hand translation |
| Portuguese | `pt-001`, `pt-pt`, `pt-br` | identical copies; `pt-pt` is the hand translation; `pt-br` is a regional locale |
| Russian | `ru-001`, `ru-ru`, `ru-by` | identical copies; `ru-ru` is the hand translation; `ru-by` is a regional locale |
| Swedish | `sv-001`, `sv-se` | identical copies; `sv-se` is the hand translation |
| Vietnamese | `vi-001`, `vi-vn` | identical copies; `vi-vn` is the hand translation |
| Swahili | `sw-001`, `sw-tz` | identical copies; `sw-tz` is the hand translation |
| Bhojpuri | `bho-001`, `bho-in` | identical copies; `bho-in` is the translation |
| Greek | `el-001`, `el-cy`, `el-gr` | identical copies; `el-gr` is the translation |
| Estonian | `et-001`, `et-ee` | identical copies; `et-ee` is the translation |
| Persian | `fa-001`, `fa-ir` | identical copies; `fa-ir` is the translation (right-to-left) |
| Irish | `ga-001`, `ga-ie` | identical copies; `ga-ie` is the translation |
| Gujarati | `gu-001`, `gu-in` | identical copies; `gu-in` is the translation |
| Hausa | `ha-001`, `ha-ng` | identical copies; `ha-ng` is the translation |
| Croatian | `hr-001`, `hr-hr` | identical copies; `hr-hr` is the translation |
| Javanese | `jv-001` | a single locale; the hand translation |
| Kannada | `kn-in`, `kn-001` | identical copies; `kn-in` is the hand translation |
| Luxembourgish | `lb-lu`, `lb-001` | identical copies; `lb-lu` is the hand translation |
| Lithuanian | `lt-lt`, `lt-001` | identical copies; `lt-lt` is the hand translation |
| Latvian | `lv-lv`, `lv-001` | identical copies; `lv-lv` is the hand translation |
| Marathi | `mr-in`, `mr-001` | identical copies; `mr-in` is the hand translation |
| Maltese | `mt-mt`, `mt-001` | identical copies; `mt-mt` is the hand translation |
| Punjabi | `pa-001` | single copy, the hand translation, in Gurmukhi script |
| Nigerian Pidgin (Nigeria) | `pcm-ng` | the hand translation |
| Nigerian Pidgin | `pcm-001` | copy of `pcm-ng` |
| Slovak (Slovakia) | `sk-sk` | the hand translation |
| Slovak | `sk-001` | copy of `sk-sk` |
| Slovenian (Slovenia) | `sl-si` | the hand translation |
| Slovenian | `sl-001` | copy of `sl-si` |
| Tamil (India) | `ta-in` | the hand translation |
| Tamil | `ta-001` | copy of `ta-in` |
| Telugu (India) | `te-in` | the hand translation |
| Telugu | `te-001` | copy of `te-in` |
| Tagalog (Philippines) | `tl-ph` | the hand translation |
| Tagalog | `tl-001` | copy of `tl-ph` |
| Wu Chinese (China) | `wuu-cn` | translated |
| Wu Chinese | `wuu-001` | copy of `wuu-cn` |
| Cantonese - Hong Kong | `yue-hk` | translated |
| Cantonese | `yue-001` | copy of `yue-hk` |
| Urdu | `ur-001`, `ur-pk` | identical copies; `ur-001` is the hand translation (right-to-left) |
| Chinese | `zh-001`, `zh-cn` | identical copies; `zh-cn` is the hand translation |
| Turkish | `tr-001`, `tr-tr` | identical copies; `tr-tr` is the hand translation |
| Thai | `th-001`, `th-th` | identical copies; `th-th` is the hand translation |

A `-001` copy exists so the site can serve a language-wide international
locale; standard languages such as Hindi have no distinct country-specific
variant to translate separately. When you edit one half of a pair, copy
the result to the other so they stay identical.

`es-es` started from a copy of `es-001` (which turned out, on inspection,
to already be grammatically neutral: no `vosotros`/`ustedes` forms, and
vocabulary mostly already Spain-leaning, "fallo" over "falla",
"rendimiento" over "desempeño") and then received a targeted terminology
pass on the remaining minority usages, most notably "incidente" to
"incidencia" for this book's incident-metrics domain, with corresponding
gender-agreement fixes throughout. Every other language was translated
from the English source directly, since no prior locale existed to build
from. Welsh terminology follows the Welsh Government's TermCymru list.

### Served on the site

Every `-001` locale is wired into the site's `SERVED_LOCALE_CODES`
(`scripts/locales.mjs`), plus `cy-gb`, `zh-cn`, `ja-jp`, `ko-kr`, `is-is`,
`nl-nl`, `sv-se`, `sw-tz`, `id-id`, `it-it`, `hi-in`, `tr-tr`, `th-th`, `da-dk`, `ur-pk`, `bho-in`, `el-gr`, `el-cy`, `et-ee`, `fa-ir`, `ga-ie`, `gu-in`, `ha-ng`, `hr-hr`, `jv-001`, `kn-in`, `kn-001`, `lb-lu`, `lb-001`, `lt-lt`, `lt-001`, `lv-lv`, `lv-001`, `mr-in`, `mr-001`, `mt-mt`, `mt-001`, `pa-001`, `pcm-ng`, `pcm-001`, `sk-sk`, `sk-001`, `sl-si`, `sl-001`, `ta-in`, `ta-001`, `te-in`, `te-001`, `tl-ph`, `tl-001`, `wuu-cn`, `wuu-001`, `yue-hk` and `yue-001`. The other country-tagged locales
(`ar-eg`, `ar-dz`, `bn-bd`, `bn-in`, `de-de`, `es-es`, `es-mx`, `fr-fr`, `fr-ca`, `id-my`, `pt-pt`, `pt-br`, `ru-ru`, `ru-by`) exist
on disk but are not served. A missing
section degrades gracefully on the site (an empty list, or a fallback to
the default locale's intro copy), per
`software-engineering-metrics.github.io/AGENTS.md`.

### Routing

- Each served locale is reachable at its own prefix: `/en-001/`, `/cy-gb/`.
- There are no two-letter alias routes: `/en/` is a 404, and `/en-001/` is
  English (world). Nothing redirects between them.
- The root `/` redirects client-side by the browser's `navigator.languages`
  then `navigator.language`: an exact match (`cy_GB` to `/cy-gb/`), else the
  language's `-001` locale itself (`en-AU` to `/en-001/`, not `/en/`), else
  any served locale of that language, else `/en-us/`. See the site's
  `spec/locale-default/index.md`.

## Section directory names

The section directories inside each locale are named per locale, and the
names live in [`section-names.json`](section-names.json): a `default` map
plus per-locale overrides. Locale codes are identifiers and are never
translated, but the section names are. The `chapters` section is called
`topics/` in the English locales and is translated in every other locale
(`temas/` in `es-es`, `sujets/` in `fr-fr`, `themen/` in `de-de`, and so
on); `es-001` also translates `examples` to `ejemplos/`. The section keys
(`chapters`, `front-matter`, `examples`, `contributing`, `project`) are
canonical identifiers: the tools read the real directory through
`tools/section_names.py`, and the site keeps its canonical names and URLs by
mapping the directories (and relative links) back in
`scripts/sync-content.mjs`. Topic filenames and the book's prose are
unchanged.

## Planned translated locales

Not yet translated; each is a placeholder in the sense that no
`locales/<code>/` directory exists on disk for it yet. A locale starts here
and stops being "planned" only once someone begins translating it, per
[locales-for-global-sharing-with-svelte/index.md](locales-for-global-sharing-with-svelte/index.md)
(content structure, slugs, the site's i18n mechanism, and the bug watch-list
that mechanism exists to avoid repeating). The full list, with each
language's own endonym and its English exonym, is
[locales-for-global-sharing-with-svelte/locales.tsv](locales-for-global-sharing-with-svelte/locales.tsv):
None remain: every locale in that list is now translated.

## Adding a locale

Adding one of the four mechanically-derived English spelling variants:

1. Decide its spelling policy relative to `en-gb-oxendict` and document it in
   the table above.
2. Add the locale to `TARGET_LOCALES` (or `REFERENCE_LOCALE`, if it becomes
   the new source) in `tools/localize.py`, with a `to_<locale>` function.
3. Run `tools/localize.py`, then `tools/gen_locale_peer_ids.py`, `just nav`,
   and `just test`.
4. Wire it into the site's `LocalePicker` (see
   `software-engineering-metrics.github.io/`).

Adding a genuinely translated locale from the planned list above is a
different, larger process: see
[locales-for-global-sharing-with-svelte/index.md](locales-for-global-sharing-with-svelte/index.md)
for content structure, slugs, and the site's i18n mechanism.
