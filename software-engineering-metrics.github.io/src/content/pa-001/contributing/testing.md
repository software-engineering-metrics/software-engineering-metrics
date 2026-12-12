# Testing: validation suite

## ਇਸਨੂੰ ਚਲਾਓ

```sh
just test
# ਜਾਂ
python3 tests/validate.py
```

ਇਹ ਕਿਤੋਂ ਵੀ ਚੱਲਦਾ ਅਤੇ ਸਿਰਫ਼ Python 3 ਚਾਹੀਦਾ (ਕੋਈ third-party package ਨਹੀਂ,
network ਨਹੀਂ)। ਇਹ ਹਰ ਜਾਂਚ ਦੀ ਇੱਕ ਲਾਈਨ ਛਾਪਦਾ ਅਤੇ ਕੋਈ ਜਾਂਚ ਨਾਕਾਮ ਹੋਵੇ ਤਾਂ
ਗ਼ੈਰ-ਸਿਫ਼ਰ ਨਾਲ ਨਿਕਲਦਾ, ਇਸ ਲਈ CI ਅਤੇ pre-commit hook ਵਜੋਂ ਚੱਲਦਾ।

## ਇਹ ਕੀ ਜਾਂਚਦਾ

- **ਉਮੀਦ ਕੀਤੀ ਵਿਸ਼ਾ ਗਿਣਤੀ** (script ਦੇ ਸਿਖਰ 'ਤੇ constant)।
- ਹਰ ਭਾਗ ਅੰਦਰ **ਲਗਾਤਾਰ ਨੰਬਰ**, N.0 ਤੋਂ ਸ਼ੁਰੂ।
- ਹਰ ਵਿਸ਼ੇ ਲਈ **H1 ਫ਼ਾਈਲ ਨਾਂ ਦੇ ਦਸ਼ਮਲਵ ਨਾਲ ਮੇਲ**।
- **H1 ਸਿਰਲੇਖ `spec/structure.md` ਨਾਲ** ਅੱਖਰ-ਦਰ-ਅੱਖਰ ਮੇਲ, ਸਿਰਫ਼ ਅਗਲਾ ਦਸ਼ਮਲਵ
  ਨਹੀਂ।
- ਹਰ ਸਮੱਗਰੀ ਵਿਸ਼ੇ (ਭਾਗ 1 ਤੋਂ 8, ਵਿਸ਼ਾ N.1 ਅਤੇ ਅੱਗੇ) ਵਿੱਚ **ਲੋੜੀਂਦੇ ਭਾਗ** ਮੌਜੂਦ,
  **ਐਨ ਖਾਕੇ ਦੇ ਕ੍ਰਮ ਵਿੱਚ**।
- ਹਰ ਸਮੱਗਰੀ ਵਿਸ਼ੇ ਲਈ **ਘੱਟੋ-ਘੱਟ ਸ਼ਬਦ ਗਿਣਤੀ** (1,500 ਸ਼ਬਦ), ਜਾਣ-ਬੁੱਝ ਅਪਵਾਦਾਂ
  ਲਈ script ਵਿੱਚ allowlist ਨਾਲ।
- ਕਿਸੇ Markdown ਫ਼ਾਈਲ ਵਿੱਚ **ਕੋਈ em-dash ਨਹੀਂ**।
- **En-dashes ਸਿਰਫ਼ ਅੰਕਾਂ ਵਿਚਕਾਰ**, ਇਸ ਲਈ "2.1–2.8" ਪਾਸ ਅਤੇ ਬਾਕੀ ਸਭ ਨਾਕਾਮ।
- **ਕੋਈ ਮਨ੍ਹਾ ਸ਼ਬਦਾਵਲੀ ਨਹੀਂ** ("not only", "but also", "load-bearing")।
- **ਸਾਰੇ ਅੰਦਰੂਨੀ `.md` links ਹੱਲ ਹੁੰਦੇ**।
- **ਗੱਦ ਦੇ ਅੰਤਰ-ਹਵਾਲੇ ਅਸਲ ਵਿਸ਼ਿਆਂ ਵੱਲ**: ਡਿਸਕ 'ਤੇ ਮੇਲ ਫ਼ਾਈਲ ਬਿਨਾਂ ਵਿਸ਼ਾ ਨੰਬਰ ਦਾ
  ਹਵਾਲਾ ਨਾਕਾਮ, ਉਸੇ ਹਵਾਲਾ ਨਮੂਨੇ ਨਾਲ ਜੋ ਛਪੀ site ਦੀ ਵਿਸ਼ਾ-link ਆਪੇ-ਜੋੜ ਵਰਤਦੀ।
- **Wikipedia links ਸਹੀ ਰੂਪ** (`https://en.wikipedia.org/wiki/...`)।
- **`spec/structure.md` ਡਿਸਕ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਨਾਲ** ਦੋਵੇਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਮੇਲ।
- **README, ਮੁੱਖ ਸਫ਼ਾ, ਅਤੇ ਵਿਸ਼ਾ-ਸੂਚੀ ਸਫ਼ਾ ਹਰ ਵਿਸ਼ੇ ਨੂੰ link ਕਰਦੇ।**

## ਜਦੋਂ ਜਾਂਚ ਨਾਕਾਮ ਹੋਵੇ

ਨਾਕਾਮ ਲਾਈਨ ਫ਼ਾਈਲ ਅਤੇ ਸਮੱਸਿਆ ਦੱਸਦੀ। ਆਮ ਹੱਲ:

- Em-dash ਲੱਭਿਆ: ਲੰਮਾ ਡੈਸ਼ (U+2014) ਹਟਾਉਣ ਲਈ ਵਾਕ ਮੁੜ ਲਿਖੋ। ਸਿਰਫ਼ ਮਿਟਾਓ ਨਾ।
- ਭਾਗ ਗ਼ਾਇਬ: ਵਿਸ਼ਾ ਖਾਕੇ ਤੋਂ ਗ਼ਾਇਬ `##` ਭਾਗ ਜੋੜੋ।
- ਬਣਤਰ ਬੇਮੇਲ: `spec/structure.md` ਅੱਪਡੇਟ ਕੀਤੇ ਬਿਨਾਂ ਵਿਸ਼ਾ ਜੋੜਿਆ ਜਾਂ ਨਾਂ ਬਦਲਿਆ,
  ਜਾਂ ਉਲਟ। ਦੋਵੇਂ ਮੇਲ ਵਿੱਚ ਲਿਆਓ।
- ਟੁੱਟਿਆ link: ਰਾਹ ਠੀਕ ਕਰੋ, ਜਾਂ ਨਾਂ ਬਦਲਣ ਬਾਅਦ ਅੱਪਡੇਟ ਕਰੋ।
- ਨੰਬਰ ਖੱਪਾ: ਮੁੜ ਨੰਬਰ ਕਰੋ ਤਾਂ ਜੋ ਭਾਗ N.0 ਤੋਂ ਲਗਾਤਾਰ ਹੋਵੇ।

## Validation suite ਤੋਂ ਅੱਗੇ

- `just spell` repository 'ਤੇ [codespell](https://github.com/codespell-project/codespell)
  ਚਲਾਉਂਦਾ। configuration, ਝੂਠੇ-ਸਕਾਰਾਤਮਕ ਅਣਡਿੱਠ ਸੂਚੀ ਸਮੇਤ, `pyproject.toml` ਦਾ
  `[tool.codespell]` ਭਾਗ।
- `just stats` `tools/stats.py` ਤੋਂ Markdown ਰਿਪੋਰਟ ਛਾਪਦਾ (ਪ੍ਰਤੀ ਵਿਸ਼ਾ ਸ਼ਬਦ
  ਗਿਣਤੀ, ਪਤਲੇ ਵਿਸ਼ੇ, Wikipedia links, ਹਵਾਲਾ ਇੰਦਰਾਜ)।

## ਨਿਰੰਤਰ ਏਕੀਕਰਨ (CI)

- `.github/workflows/test.yml` ਹਰ pull request ਅਤੇ ਗ਼ੈਰ-main branches 'ਤੇ push
  'ਤੇ ਚੱਲਦਾ: validation suite ਅਤੇ codespell। ਇਹ repository site build ਜਾਂ deploy
  ਨਹੀਂ ਕਰਦੀ; rendering ਵੱਖਰੀ `software-engineering-metrics.github.io` repository
  ਵਿੱਚ ਹੁੰਦੀ।
- `.github/workflows/links.yml` ਹਫ਼ਤਾਵਾਰੀ ਬਾਹਰੀ links
  [lychee](https://github.com/lycheeverse/lychee) ਨਾਲ ਜਾਂਚਦਾ (`.lycheeignore` ਵਿੱਚ
  ਅਣਡਿੱਠ ਨਮੂਨੇ) ਅਤੇ ਨਤੀਜੇ ਇੱਕ "Link checker report" issue ਵਿੱਚ ਰੱਖਦਾ। ਬਾਹਰੀ links
  ਜਾਣ-ਬੁੱਝ PR ਰਾਹ ਤੋਂ ਬਾਹਰ।

## ਟੈਸਟ ਕੀ ਕਵਰ ਨਹੀਂ ਕਰਦੇ

suite ਬਣਤਰ ਅਤੇ ਸ਼ੈਲੀ ਜਾਂਚਦਾ, ਸੱਚ ਨਹੀਂ। ਇਹ ਨਹੀਂ ਦੱਸ ਸਕਦਾ ਕਿ ਹਵਾਲਾ ਅਸਲ ਹੈ ਜਾਂ
ਗੱਦ ਸਹੀ। ਹਵਾਲੇ ਅਤੇ ਤੱਥ ਹੱਥੀਂ ਜਾਂ ਖੋਜ ਫੇਰੇ ਨਾਲ ਪੁਸ਼ਟ ਕਰੋ। Wikipedia link ਦੀ
ਹੋਂਦ (link ਰੂਪ ਦੇ ਉਲਟ) ਨੂੰ ਵੀ network ਜਾਂਚ ਚਾਹੀਦੀ, ਜਿਸਨੂੰ suite offline ਚੱਲਣ ਲਈ
ਜਾਣ-ਬੁੱਝ ਛੱਡਦਾ।
