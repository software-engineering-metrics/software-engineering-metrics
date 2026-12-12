# Navigation: ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਫ਼ਾਈਲਾਂ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀਆਂ

ਹਰ locale ਲਈ, ਚਾਰ navigation ਵਸਤਾਂ ਉਸ locale ਦੇ ਵਿਸ਼ਿਆਂ ਤੋਂ ਪੈਦਾ ਹੁੰਦੀਆਂ, ਹੱਥੀਂ
ਨਹੀਂ ਲਿਖੀਆਂ (ਨਾਲ `README.md`, ਹਵਾਲਾ locale `en-gb-oxendict` ਲਈ ਇੱਕ ਵਾਰ):

- `README.md` (repository ਮੁੱਖ ਸਫ਼ੇ 'ਤੇ ਵਿਸ਼ਾ-ਸੂਚੀ; ਸਿਰਫ਼ ਹਵਾਲਾ locale)
- `locales/<locale>/index.md` (ਛਪੀ site ਦਾ ਮੁੱਖ ਸਫ਼ਾ)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (links ਸਮੇਤ ਵਿਸ਼ਾ ਇੰਡੈਕਸ)

ਇਹ [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py)
ਪੈਦਾ ਕਰਦਾ। ਇਨ੍ਹਾਂ ਨੂੰ ਹੱਥੀਂ ਨਾ ਸੋਧੋ, ਕਿਉਂਕਿ ਅਗਲੀ ਪੈਦਾਵਾਰ ਤੁਹਾਡਾ ਬਦਲਾਅ ਉੱਪਰ
ਲਿਖ ਦੇਵੇਗੀ।

## ਕਦੋਂ ਮੁੜ ਬਣਾਈਏ

`just nav` (ਜਾਂ `python3 tools/gen_nav.py`) ਚਲਾਓ ਜਦੋਂ ਵੀ ਤੁਸੀਂ:

- ਕੋਈ ਵਿਸ਼ਾ ਜੋੜੋ, ਹਟਾਓ, ਨਾਂ ਬਦਲੋ, ਜਾਂ ਮੁੜ ਨੰਬਰ ਕਰੋ, ਜਾਂ
- ਕਿਸੇ ਵਿਸ਼ੇ ਦਾ `# N.M Title` ਸਿਰਲੇਖ ਬਦਲੋ (TOC ਉਸਨੂੰ ਵਰਤਦੀ)।

ਜੇ `locales/en-gb-oxendict/` ਹੇਠ ਕੁਝ ਬਦਲਿਆ, ਪਹਿਲਾਂ `python3 tools/localize.py`
ਚਲਾਓ, ਤਾਂ ਜੋ `gen_nav.py` ਪੜ੍ਹਨ ਤੋਂ ਪਹਿਲਾਂ ਬਾਕੀ ਤਿੰਨ locales ਦੇ ਵਿਸ਼ੇ (ਅਤੇ
ਪੈਦਾ ਸਿਰਲੇਖ) ਤਾਜ਼ਾ ਹੋਣ; ਦੇਖੋ
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)।

## ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ

ਹਰ locale ਲਈ, `gen_nav.py` ਹਰ `locales/<locale>/topics/*.md` ਫ਼ਾਈਲ ਪੜ੍ਹਦਾ,
ਦਸ਼ਮਲਵ ਨੰਬਰ ਮੁਤਾਬਕ ਛਾਂਟਦਾ, ਭਾਗ ਮੁਤਾਬਕ ਸਮੂਹ ਬਣਾਉਂਦਾ, ਅਤੇ:

- ਹਰ ਵਿਸ਼ੇ ਦੇ H1 ਸਿਰਲੇਖ ਤੋਂ ਭਾਗ-ਦਰ-ਭਾਗ ਵਿਸ਼ਾ-ਸੂਚੀ ਬਣਾਉਂਦਾ,
- ਇਸਨੂੰ `locales/<locale>/index.md` ਅਤੇ
  `locales/<locale>/front-matter/table-of-contents.md` (ਅਤੇ ਸਿਰਫ਼ ਹਵਾਲਾ
  locale ਲਈ `README.md`) ਵਿੱਚ ਲਿਖਦਾ,
- ਮੁੱਖ ਵਿਸ਼ਿਆਂ (ਭਾਗ 1 ਤੋਂ 8) ਨੂੰ ਮੁੱਖ ਸ਼ਬਦਾਂ ਦੀ ਤੈਅ ਸੂਚੀ ਲਈ ਖੰਗਾਲਦਾ ਅਤੇ
  ਵਿਸ਼ਾ ਇੰਡੈਕਸ `locales/<locale>/topics/09-07-index.md` ਵਿੱਚ ਲਿਖਦਾ।

ਸਾਂਝੀ boilerplate ਲਿਖਤ (ਜਾਣ-ਪਛਾਣ ਪੈਰਾ, "ਇਹ ਕਿਤਾਬ ਕਿਵੇਂ ਪੜ੍ਹੀਏ", "ਕੱਟਵੇਂ
ਵਿਸ਼ੇ", ਅਤੇ ਭਾਗ ਸਿਰਲੇਖ) ਵਿਸ਼ੇ ਦੀ ਗੱਦ ਵਾਂਗ ਹੀ `tools/localize.py` ਦੇ locale
functions ਨਾਲ ਸਥਾਨਕ ਬਣਦੀ, ਇਸ ਲਈ ਪੈਦਾ ਸਫ਼ੇ ਹਰ locale ਵਿੱਚ ਕੁਦਰਤੀ ਪੜ੍ਹੇ
ਜਾਂਦੇ।

ਭਾਗ ਸਿਰਲੇਖ script ਦੇ ਸਿਖਰ ਨੇੜੇ `PART_TITLES` dictionary ਵਿੱਚ ਰਹਿੰਦੇ।
ਜਨਰੇਟਰ colon-ਸ਼ੈਲੀ ਭਾਗ ਸਿਰਲੇਖ ("Part 2: Delivery and Flow Metrics") ਵਰਤਦਾ, ਕਦੇ
em-dashes ਨਹੀਂ।

## ਇਹ ਕਿਸ ਨੂੰ ਨਹੀਂ ਛੂਹੰਦਾ

repository ਰੂਟ 'ਤੇ ਵਿਸ਼ੇਸ਼ਤਾ (`spec/index.md`, `spec/structure.md`, ਅਤੇ ਇਸਦੇ
ਸਾਥੀ) ਹੱਥੀਂ-ਲਿਖਿਆ ਸੱਚ ਦਾ ਸਰੋਤ ਹੈ। ਜਨਰੇਟਰ ਇਸ ਵਿੱਚ ਨਹੀਂ ਲਿਖਦਾ, ਅਤੇ ਇਹ ਛਪੀ
site ਦਾ ਹਿੱਸਾ ਨਹੀਂ। ਜੇ ਬਣਤਰ ਬਦਲੋ, `spec/structure.md` ਖ਼ੁਦ ਅੱਪਡੇਟ ਕਰੋ, ਫਿਰ
ਪੈਦਾ ਫ਼ਾਈਲਾਂ ਲਈ `just nav` ਅਤੇ ਸਭ ਮੇਲ ਖਾਂਦਾ ਪੁਸ਼ਟ ਕਰਨ ਲਈ `just test` ਚਲਾਓ।
