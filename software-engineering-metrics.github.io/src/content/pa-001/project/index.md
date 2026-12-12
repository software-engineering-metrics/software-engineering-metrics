# ਇਸ ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ

ਕਿਤਾਬ ਲਈ ਪ੍ਰੋਜੈਕਟ ਦਸਤਾਵੇਜ਼: ਇਹ ਕਿਵੇਂ ਬਣੀ, ਇਸਨੂੰ build ਅਤੇ ਜਾਂਚ ਕਿਵੇਂ ਕਰੀਏ, ਅਤੇ
ਸੱਚ ਦਾ ਸਰੋਤ ਕਿੱਥੇ ਰਹਿੰਦਾ। ਖ਼ੁਦ ਕਿਤਾਬ ਲਈ, [ਵਿਸ਼ਾ-ਸੂਚੀ](../index.md) ਦੇਖੋ।

## ਪ੍ਰੋਜੈਕਟ ਦਾ ਨਕਸ਼ਾ

- **ਕਿਤਾਬ:** `locales/` ਹੇਠ ਚਾਰ locales ਵਿੱਚ ਛਪੀ; ਦੇਖੋ
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)।
  ਇਹ locale, `en-gb-oxendict/topics/` (63 ਫ਼ਾਈਲਾਂ), `en-gb-oxendict/front-matter/`,
  ਅਤੇ ਭਾਗ 9 ਦੇ ਅੰਤਿਕੇ ਹੱਥੀਂ-ਲਿਖਿਆ ਸਰੋਤ; `en-001`, `en-gb`, ਅਤੇ `en-us` ਇਸ ਤੋਂ
  ਬਣਦੇ।
- **ਸੱਚ ਦਾ ਸਰੋਤ:** repository ਰੂਟ 'ਤੇ `spec/` (site 'ਤੇ ਨਹੀਂ ਛਪਦਾ)। ਬਣਤਰ
  `spec/structure.md` ਵਿੱਚ, ਲਿਖਤ ਨਿਯਮ `spec/conventions.md` ਵਿੱਚ, ਅਤੇ spelling
  `spec/oxford-spelling.md` ਵਿੱਚ ਘੋਸ਼ਿਤ। ਬਾਕੀ ਸਭ ਮੇਲ ਲਈ ਬਣਿਆ।
- **ਔਜ਼ਾਰ:** `tools/localize.py` ਬਾਕੀ ਤਿੰਨ locales ਬਣਾਉਂਦਾ;
  `tools/gen_nav.py` navigation ਪੈਦਾ ਕਰਦਾ; `tests/validate.py` spec ਲਾਗੂ ਕਰਦਾ;
  `justfile` ਇਨ੍ਹਾਂ ਨੂੰ ਜੋੜਦੀ।
- **ਯੋਗਦਾਨੀ ਅਗਵਾਈ:**
  repository ਰੂਟ 'ਤੇ [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md),
  ਅਤੇ [ਯੋਗਦਾਨ ਭਾਗ](../contributing/index.md) ਦੀਆਂ ਗਾਈਡਾਂ।

## Build ਅਤੇ ਜਾਂਚ

validation suite ਕਿਸੇ ਹੋਰ ਨਿਰਭਰਤਾ ਅਤੇ network ਪਹੁੰਚ ਬਿਨਾਂ Python 3 'ਤੇ ਚੱਲਦਾ।
ਕੰਮ [just](https://github.com/casey/just) ਰਾਹੀਂ ਚੱਲਦੇ।

```sh
just test    # ਬਣਤਰ, ਸ਼ੈਲੀ, links, ਅਤੇ spec-ਬਨਾਮ-ਡਿਸਕ ਜਾਂਚੋ
just nav     # ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ navigation ਫ਼ਾਈਲਾਂ ਮੁੜ ਬਣਾਓ
just check   # nav, ਫਿਰ test
just stats   # ਵਿਸ਼ੇ ਅਤੇ ਸ਼ਬਦ ਗਿਣਤੀ
```

ਇਸ repository ਵਿੱਚ ਕਿਤਾਬ ਦੀ ਸਮੱਗਰੀ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ। ਇਸਨੂੰ ਵੱਖਰੀ
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io)
repository website ਬਣਾਉਂਦੀ।

## ਇੱਥੇ specification-driven development ਕਿਵੇਂ ਚੱਲਦਾ

ਵਿਸ਼ੇਸ਼ਤਾ ਪਹਿਲਾਂ ਆਉਂਦੀ। `spec/structure.md` ਦੱਸਦਾ ਕਿਹੜੇ ਵਿਸ਼ੇ ਹਨ ਅਤੇ ਕਿਵੇਂ
ਨੰਬਰ ਹੋਏ। `spec/conventions.md` ਦੱਸਦਾ ਕਿਵੇਂ ਲਿਖੇ ਜਾਣ। ਵਿਸ਼ੇ ਦੋਵਾਂ ਨੂੰ ਪੂਰਾ
ਕਰਨ ਲਈ ਲਿਖੇ। `tools/gen_nav.py` ਵਿਸ਼ਿਆਂ ਤੋਂ navigation ਬਣਾਉਂਦਾ, ਅਤੇ
`tests/validate.py` ਨਤੀਜਾ ਮੁੜ spec ਖ਼ਿਲਾਫ਼ ਜਾਂਚਦਾ। ਜੇ ਕਦੇ ਵਿਸ਼ੇ ਅਤੇ spec
ਅਸਹਿਮਤ, ਟੈਸਟ ਨਾਕਾਮ, ਜੋ ਮੁੜ ਮੇਲ ਕਰਨ ਦਾ ਸੰਕੇਤ।

ਇਹ ਭਟਕਾਅ ਬਾਹਰ ਰੱਖਦਾ: ਬਦਲਾਅ ਉਦੋਂ ਹੀ "ਮੁਕੰਮਲ" ਜਦੋਂ spec, ਵਿਸ਼ੇ, ਪੈਦਾ
navigation, ਅਤੇ ਟੈਸਟ ਸਭ ਸਹਿਮਤ।

## ਜਾਣਨ ਯੋਗ ਡਿਜ਼ਾਈਨ ਫ਼ੈਸਲੇ

- **ਸਪਾਟ, ਦਸ਼ਮਲਵ-ਨੰਬਰ ਵਿਸ਼ੇ।** ਫ਼ਾਈਲਾਂ
  `locales/<locale>/topics/PP-CC-slug.md`, ਹਰ locale ਵਿੱਚ ਇੱਕੋ slug। ਭਾਗ ਪੂਰਨ
  ਅੰਕ; ਵਿਸ਼ਾ ਦਸ਼ਮਲਵ; N.0 ਭਾਗ ਜਾਣ-ਪਛਾਣ। ਇਹ ਸਥਿਰ ਪਛਾਣ ਰੱਖਦਾ ਅਤੇ ਔਜ਼ਾਰਾਂ ਨੂੰ
  directory ਰੁੱਖ ਬਿਨਾਂ ਛਾਂਟ ਅਤੇ ਸਮੂਹ ਕਰਨ ਦਿੰਦਾ।
- **ਇੱਕ ਹੱਥੀਂ-ਲਿਖਿਆ locale, ਤਿੰਨ ਬਣੇ।** `en-gb-oxendict` Oxford spelling ਹੈ,
  ਬਹੁਤੀਆਂ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰ ਸੰਸਥਾਵਾਂ ਦੀ ਘਰੇਲੂ ਸ਼ੈਲੀ (`spec/oxford-spelling.md`
  ਦੇਖੋ); `en-001`, `en-gb`, ਅਤੇ `en-us` ਇਸ ਤੋਂ ਮਕੈਨੀਕਲ ਬਣਦੇ, ਇਸ ਲਈ ਅਨੁਵਾਦ
  ਕਦੇ ਸਰੋਤ ਤੋਂ ਨਹੀਂ ਭਟਕਦਾ।
- **ਪੈਦਾ navigation।** ਵਿਸ਼ਾ-ਸੂਚੀ, contents ਸਫ਼ਾ, ਅਤੇ ਵਿਸ਼ਾ ਇੰਡੈਕਸ ਪੈਦਾ ਹੁੰਦੇ,
  ਇਸ ਲਈ ਵਿਸ਼ਿਆਂ ਤੋਂ ਕਦੇ ਨਹੀਂ ਭਟਕਦੇ।
- **Offline, ਨਿਰਭਰਤਾ-ਮੁਕਤ ਟੈਸਟ।** suite ਸਿਰਫ਼ standard library ਵਰਤਦਾ ਇਸ ਲਈ
  ਕਿਤੇ ਵੀ ਚੱਲਦਾ, CI ਅਤੇ pre-commit hooks ਸਮੇਤ।
- **ਅੰਤਰ-ਹਵਾਲੇ ਸਾਦੀ ਲਿਖਤ ਰਹਿੰਦੇ।** ਗੱਦ ਵਿਸ਼ਿਆਂ ਨੂੰ ਦਸ਼ਮਲਵ ਨੰਬਰ ਨਾਲ ਹਵਾਲਾ
  ਦਿੰਦੀ ("ਵਿਸ਼ਾ 2.1 ਦੇਖੋ"), ਜਿਵੇਂ spec ਮੰਗਦਾ; ਉਨ੍ਹਾਂ ਨੂੰ links ਬਣਾਉਣਾ rendering
  site ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ।
- **ਨਿਯਮ ਅਤੇ ਟੈਸਟ ਦੋਵਾਂ ਨਾਲ ਕੋਈ em-dash ਨਹੀਂ।** ਜਾਣ-ਬੁੱਝ ਸ਼ੈਲੀ ਚੋਣ, ਲਾਗੂ ਤਾਂ ਜੋ
  ਕਿਤਾਬ ਵਧਦਿਆਂ ਸੱਚ ਰਹੇ।
- **ਹਰ ਮੈਟ੍ਰਿਕ ਪਰਿਵਾਰ ਆਪਣਾ ਖੇਡ ਵੈਕਟਰ ਦੱਸਦਾ।** ਖਾਕੇ ਦਾ ਇਹ ਇੱਕ ਨਿਯਮ sibling
  `software-engineering-guide` project ਵਿੱਚ ਬਰਾਬਰ ਨਹੀਂ ਰੱਖਦਾ: ਇਹ ਇਸ ਲਈ ਹੈ ਕਿ
  ਇਸ ਕਿਤਾਬ ਦਾ ਸਾਰਾ ਵਿਸ਼ਾ ਮਾਪ ਹੈ, ਇਸ ਲਈ ਮਾਪ ਦਾ ਖ਼ਤਰਾ ਆਪ ਪਹਿਲੇ-ਦਰਜੇ ਦਾ ਹੋਣਾ
  ਚਾਹੀਦਾ, ਅੰਦਰ-ਲੁਕਿਆ ਨਹੀਂ।

## ਹੋਰ ਪੜ੍ਹਨ ਲਈ

- [Authoring](../contributing/authoring.md) : ਵਿਸ਼ੇ ਲਿਖਣਾ ਅਤੇ ਸੋਧਣਾ।
- [Navigation](../contributing/navigation.md) : ਪੈਦਾ ਫ਼ਾਈਲਾਂ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀਆਂ।
- [Testing](../contributing/testing.md) : ਟੈਸਟ ਕੀ ਜਾਂਚਦੇ ਅਤੇ ਨਾਕਾਮੀਆਂ ਕਿਵੇਂ ਠੀਕ ਕਰੀਏ।
- [ਮਿਸਾਲਾਂ](../examples/index.md) : ਛੋਟੀਆਂ, ਠੋਸ ਮਿਸਾਲਾਂ।
- [Changelog](changelog.md) : ਅਹਿਮ ਬਦਲਾਵਾਂ ਦਾ ਇਤਿਹਾਸ।
