# Locales

The book exists in 126 locales under `locales/`. The policy lives in
[`../spec/locales.md`](../spec/locales.md); this file is the short version.

## Two kinds of locale

- **Four English spelling variants**: `en-gb-oxendict` (Oxford spelling, the
  authoring source), `en-001`, `en-gb`, and `en-us`. Only `en-gb-oxendict` is
  hand-edited. Run `python3 tools/localize.py` to re-derive the other three.
- **122 hand-translated locales**: `ar-001`, `ar-eg`, `bho-001`, `bho-in`, `bn-001`, `bn-bd`,
  `cy-001`, `cy-gb`, `da-001`, `da-dk`, `de-001`, `de-de`, `el-001`, `el-cy`, `el-gr`, `es-001`, `es-es`, `et-001`, `et-ee`, `fa-001`, `fa-ir`, `lt-lt`, `lt-001`, `lv-lv`, `lv-001`, `mr-in`, `mr-001`, `mt-mt`, `mt-001`, `pa-001`, `pcm-ng`, `pcm-001`, `sk-sk`, `sk-001`, `sl-si`, `sl-001`, `ta-in`, `ta-001`, `te-in`, `te-001`, `tl-ph`, `tl-001`, `wuu-cn`, `wuu-001`, `yue-hk`, `yue-001`, `lb-lu`, `lb-001`, `kn-in`, `kn-001`, `jv-001`, `hr-001`, `hr-hr`, `ha-001`, `ha-ng`, `gu-001`, `gu-in`, `ga-001`, `ga-ie`, `fr-001`, `fr-fr`, `hi-001`,
  `hi-id`, `id-001`, `is-is`, `is-001`, `it-001`, `th-001`, `th-th`, `tr-001`, `tr-tr`, `ja-001`, `ja-jp`, `ko-001`, `ko-kr`, `nl-001`, `nl-nl`, `pt-001`, `pt-pt`, `ru-001`, `ru-ru`,
  `sv-001`, `sv-se`, `sw-001`, `sw-tz`, `ur-001`, `ur-pk`, `vi-001`, `vi-vn`, `zh-001`, `zh-cn`, and the regional adaptations `ar-dz`, `es-mx`, `fr-ca`, `ru-by`, `bn-in`, `id-my` and `pt-br` (own vocabulary and directory names, same peer ids; adapted from their `-001` sibling with a vocabulary map; `ru-by` has no differences yet). None of them is touched by `localize.py`.
  Several are exact copies of a sibling (`cy-gb` of `cy-001`, `ar-001` of
  `ar-eg`, `bn-001` of `bn-bd`, `fr-001` of `fr-fr`, `hi-id` of `hi-001`,
  `ru-001` of `ru-ru`, `zh-001` of `zh-cn`, `pt-001` of `pt-pt`, `de-001` of `de-de`, `ja-001` of `ja-jp`, `ko-001` of `ko-kr`, `tr-001` of `tr-tr`, `th-001` of `th-th`, `nl-001` of `nl-nl`, `sv-001` of `sv-se`, `sw-001` of `sw-tz`, `is-001` of `is-is`, `vi-001` of `vi-vn`, `da-dk` of `da-001`, `ur-pk` of `ur-001`, `bho-001` of `bho-in`, `el-001` and `el-cy` of `el-gr`, `et-001` of `et-ee`, `fa-001` of `fa-ir`, `ga-001` of `ga-ie`, `gu-001` of `gu-in`, `ha-001` of `ha-ng`, `hr-001` of `hr-hr`, `kn-001` of `kn-in`, `lb-001` of `lb-lu`, `lt-001` of `lt-lt`, `lv-001` of `lv-lv`, `sl-001` of `sl-si`, `ta-001` of `ta-in`, `te-001` of `te-in`, `tl-001` of `tl-ph`, `wuu-001` of `wuu-cn`, `yue-001` of `yue-hk`); when you edit one half of a pair,
  copy the result to the other so they stay identical.

No locale is planned but not started.

## Served on the site

The site serves 111 locales: the four English variants plus `ar-001`,
`bn-001`, `cy-001`, `cy-gb`, `da-001`, `de-001`, `es-001`, `fr-001`, `hi-001`, `id-001`,
`is-001`, `is-is`, `it-001`, `ja-001`, `ko-001`, `nl-001`, `nl-nl`, `pt-001`, `ru-001`, `sv-001`, `sv-se`, `sw-001`, `sw-tz`, `ur-001`, `vi-001`, `vi-vn`, `zh-001`, `zh-cn`, `tr-001`, `tr-tr`, `th-001`, `th-th`, `da-dk`, `ur-pk`, `bho-001`, `bho-in`, `el-001`, `el-cy`, `el-gr`, `et-001`, `et-ee`, `fa-001`, `fa-ir`, `ga-001`, `ga-ie`, `gu-001`, `gu-in`, `ha-001`, `ha-ng`, `hr-001`, `hr-hr`, `jv-001`, `kn-in`, `kn-001`, `lb-lu`, `lb-001`, `lt-lt`, `lt-001`, `lv-lv`, `lv-001`, `mr-in`, `mr-001`, `mt-mt`, `mt-001`, `pa-001`, `pcm-ng`, `pcm-001`, `sk-sk`, `sk-001`, `sl-si`, `sl-001`, `ta-in`, `ta-001`, `te-in`, `te-001`, `tl-ph`, `tl-001`, `wuu-cn`, `wuu-001`, `yue-hk` and `yue-001`. The list is `SERVED_LOCALE_CODES` in
`software-engineering-metrics.github.io/scripts/locales.mjs`. A locale is served
only at its own code: `/ar-001/` exists, `/ar/` is a 404.

## Section directory names are per locale

Inside each locale the sections are `topics`, `front-matter`, `examples`,
`contributing`, and `project`, but the directory names are translated:
`topics/` in the English locales, `temas/` in `es-es`, `sujets/` in `fr-fr`,
and so on. The map is [`../spec/section-names.json`](../spec/section-names.json).

- In Python, read a name with `section_dir(locale, "chapters")` from
  `tools/section_names.py`. The key `"chapters"` is the canonical identifier
  for the topics section; it is never the directory name you type.
- Never hardcode `topics` or any other localized name in a tool, a test, or
  the site. The site keeps canonical names in `src/content/` and in URLs, and
  `scripts/sync-content.mjs` does the mapping.
- Locale codes are identifiers and are never translated.

## Peer ids

Every content file has a `.locale-peer-id` sidecar (32 lowercase hex characters
plus a newline). The id for a given file is identical in every locale, so
translations of the same topic share it; a translated file takes the id of the
English file with the same `PP-CC` prefix. `tools/gen_locale_peer_ids.py`
writes them for the four English locales; for a translated locale you copy
them (see [translating.md](translating.md)).

## Vocabulary

The book calls its divisions **topics** (never "chapters") in prose, in every
language. File names keep the `PP-CC-slug.md` form, and the template file is
still `chapter-template.md`. A translated locale uses its own word for topic,
the same one as its section directory (`tema`, `sujet`, `Thema`, `тема`, and
so on).

## Translated locales carry every section

Each hand-translated locale has all five sections (topics, front-matter,
examples, contributing, project) under directory names from
`spec/section-names.json`, plus a translated home `index.md` and table of
contents. After a topic title changes, run `python3 tools/gen_translated_nav.py`
to refresh those topic lists. Translated testing, style-rules, and index
documents are exempt from the English style checks by peer id in
`tests/validate.py`.
