# 關於本項目

本書嘅項目文件：點組成、點建造同檢查、真相來源喺邊。本書本身見[目錄](../index.md)。

## 項目地圖

- **本書：** 喺 `locales/` 下以四個語言地區版本出版；見 [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)。本版本，`en-gb-oxendict/topics/`（63 個檔案）、`en-gb-oxendict/front-matter/` 同第 9 部分附錄係人手撰寫嘅來源；`en-001`、`en-gb` 同 `en-us` 由佢衍生。
- **真相來源：** 儲存庫根目錄嘅 `spec/`（唔發布到網站）。結構喺 `spec/structure.md` 宣告、寫作規則喺 `spec/conventions.md`、拼寫喺 `spec/oxford-spelling.md`。其他一切起嚟配合。
- **工具：** `tools/localize.py` 衍生其他三個版本；`tools/gen_nav.py` 生成導覽；`tests/validate.py` 執行規格；`justfile` 將佢哋串埋。
- **貢獻者指引：** 儲存庫根目錄嘅 [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)，同[貢獻部分](../contributing/index.md)嘅指南。

## 建造同檢查

驗證套件行喺 Python 3，冇其他依賴、唔使網絡。任務經 [just](https://github.com/casey/just) 執行。

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

本儲存庫存放本書內容同規格。由另一個 [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io) 儲存庫渲染做網站。

## 規格驅動開發喺呢度點運作

規格先行。`spec/structure.md` 講有邊啲課題同點編號。`spec/conventions.md` 講佢哋點寫。課題按兩者撰寫。`tools/gen_nav.py` 由課題衍生導覽，`tests/validate.py` 將結果對返規格。課題同規格唔一致時測試會失敗，即係要將佢哋拉返一致嘅訊號。

呢樣擋住漂移：改動要規格、課題、生成導覽同測試全部一致先算「完成」。

## 值得知嘅設計決定

- **扁平、小數編號嘅課題。** 檔案係 `locales/<locale>/topics/PP-CC-slug.md`，每個版本同一 slug。部分係整數；課題係小數；N.0 係部分介紹。咁保持穩定識別碼，工具唔使目錄樹就排序分組。
- **一個人手撰寫版本，三個衍生。** `en-gb-oxendict` 係牛津拼寫，大部分國際標準機構嘅內部風格（見 `spec/oxford-spelling.md`）；`en-001`、`en-gb` 同 `en-us` 由佢機械衍生，翻譯永遠唔會偏離來源。
- **生成導覽。** 目錄、內容頁同主題索引係生成嘅，永遠唔會偏離課題。
- **離線、冇依賴嘅測試。** 套件只用標準函式庫，所以邊度都行得，包括 CI 同 pre-commit 鈎。
- **交叉引用保持純文字。** 文章按規格要求以小數編號引用課題（「見課題 2.1」）；渲染網站負責將呢啲引用變做連結。
- **冇長破折號，有規則有測試。** 刻意風格選擇，強制執行令本書增長時一直成立。
- **每個指標家族點名自己嘅玩弄途徑。** 呢條係範本入面喺姊妹 `software-engineering-guide` 項目冇對應嘅唯一規則：佢存在係因為本書成個主題係量度，所以量度本身嘅風險要一流、唔好隱含。

## 延伸閱讀

- [撰寫](../contributing/authoring.md) ：寫同改課題。
- [導覽](../contributing/navigation.md) ：生成檔案點運作。
- [測試](../contributing/testing.md) ：測試查乜、點修失敗。
- [例子](../examples/index.md) ：細小具體例子。
- [Changelog](changelog.md) ：重要改動歷史。
