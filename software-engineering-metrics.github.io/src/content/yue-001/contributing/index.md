# 貢獻

多謝幫手改善本書。任何大細嘅貢獻都歡迎，由修錯字到寫新課題都得。

## 基本規則

本書跟嚴格內部風格。要點：

- 唔用長破折號。用逗號、冒號、括號，或者分兩句。
- 唔用套語（"not only ... but also"、"load-bearing" 之類）。
- 溫暖、淺白、直接嘅寫法。稱讀者做「你」。句子短。
- 首次使用時定義術語。首次提及關鍵概念時連去 Wikipedia。
- 只用真實參考資料。
- 每個指標家族課題點名玩弄途徑同護欄。

完整規則喺儲存庫根目錄嘅 `spec/conventions.md`，簡短版係[風格規則](style-rules.md)。測試執行機械部分。

## 設置

需要 Python 3 同 [just](https://github.com/casey/just)。本儲存庫存放本書內容同規格，加上將佢渲染做發布網站嘅 SvelteKit 網站（`software-engineering-metrics.github.io/`）。

```sh
just         # list tasks
just test    # run the validation suite
just nav     # regenerate the generated navigation files
just stats   # topic and word counts
```

## 作出改動

1. 讀相關指南：課題睇[撰寫](authoring.md)、生成檔案睇[導覽](navigation.md)、測試睇[測試](testing.md)。
2. 做到任務嘅最細改動。
3. 有加、刪、改名或重新編號課題，就更新儲存庫根目錄嘅 `spec/structure.md` 兼行 `just nav`。
4. 行 `just test`。一定要過。
5. 喺 [changelog](../project/changelog.md) 嘅 **Unreleased** 下加一行。

## 做乜好

- 修錯誤、唔清楚段落或過時參考。
- 改善例子，特別具體嘅企業同政府例子。
- 對真實來源核實引用。
- 填課題覆蓋嘅缺口而唔破壞範本。

## 避免乜

- 唔好手改生成檔案（`README.md`、每個版本嘅 `index.md`、`front-matter/table-of-contents.md` 同 `topics/09-07-index.md`）。改課題再行 `just nav`。
- 唔好直接改 `en-001`、`en-gb` 或 `en-us`；佢哋由 `tools/localize.py` 由 `en-gb-oxendict` 衍生。
- 唔好加課題而唔同時更新 `spec/structure.md`。
- 唔好引入長破折號或禁用短語；測試會失敗。

## 匯報問題

開 issue 描述問題、檔案同課題，相關時附啱嘅來源或參考。細而具體嘅匯報最易跟進。
