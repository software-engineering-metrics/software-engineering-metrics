# 風格規則（共用、可執行）

內部風格一處睇晒。標「(test)」嘅項目由 `tests/validate.py` 執行；違反就建造失敗。完整敘述版係儲存庫根目錄嘅 `spec/conventions.md`。

## 硬性規則

- **唔用長破折號。** 永遠唔好用長破折號字元 (U+2014)。用逗號、冒號、括號或分兩句。短破折號 (U+2013) 只准用喺數字範圍，例如 `1–9` 或 `2.1–2.8`。(test)
- **唔用套語。** 唔好用 "not only ... but also"、"but also" 或 "load-bearing"。避免 "It's important to note"、"In today's fast-paced world"、"It's crucial to consider"、"It appears that"、"One could argue" 同 "it's not just X, it's Y" 公式。(test，頭三個)
- **首次使用定義術語。** 每個課題首次用時展開縮寫同定義行話，例如 "mean time to recovery (MTTR)"。
- **關鍵概念連去 Wikipedia**，首次提及、每課題一次、只喺文章內。格式：`[term](https://en.wikipedia.org/wiki/Article_Title)`。永遠唔放喺標題、表格、代碼或參考資料部分。(連結格式有測試)
- **只用真實參考資料。** 真實著作嘅作者同書名。唔虛構書名、作者或網址。
- **點名玩弄途徑。** 指標家族課題講指標點俾玩弄、邊個護欄捉到（課題 1.2）。

## 語調

- 溫暖、直接、鼓勵。稱讀者做「你」。短句、淺字。重點行先。
- 有立場兼實用。供應商中立。產品名只做事實例子。

## 結構（test）

- 內容課題用 [`chapter-template.md`](chapter-template.md) 嘅確實部分次序。
- 第一個標題係 `# N.M Title`（點分課題號），同檔案補零嘅 `PP-CC` 前綴相配。
- 每部分內編號連續、由 N.0 開始。

## 改完之後

- 如果改咗課題組，更新 `spec/structure.md` 兼行 `just nav`。
- 一定行 `just test`。
