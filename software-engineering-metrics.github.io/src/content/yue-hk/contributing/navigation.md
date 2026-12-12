# 導覽：生成檔案點運作

每個版本有四個導覽製品由該版本嘅課題生成，唔係人手寫（另加 `README.md`，只為參考版本 `en-gb-oxendict` 生成一次）：

- `README.md`（儲存庫首頁嘅目錄；只限參考版本）
- `locales/<locale>/index.md`（發布網站嘅首頁）
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md`（附連結嘅主題索引）

佢哋由 [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py) 產出。唔好手改，因為下次生成會覆蓋你嘅改動。

## 幾時重新生成

每當你做以下事就行 `just nav`（或 `python3 tools/gen_nav.py`）：

- 加、刪、改名或重新編號課題，或者
- 改課題嘅 `# N.M Title` 標題（目錄用緊）。

如果改咗 `locales/en-gb-oxendict/` 下任何嘢，先行 `python3 tools/localize.py`，令其他三個版本嘅課題（同生成標題）喺 `gen_nav.py` 讀之前係最新；見 [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)。

## 點運作

每個版本，`gen_nav.py` 讀每個 `locales/<locale>/topics/*.md` 檔案，按小數編號排序、按部分分組，然後：

- 由每個課題嘅 H1 標題起逐部分目錄，
- 寫入 `locales/<locale>/index.md` 同 `locales/<locale>/front-matter/table-of-contents.md`（參考版本另加 `README.md`），
- 掃描實質課題（第 1 至 8 部分）搵固定嘅主要術語清單，將主題索引寫去 `locales/<locale>/topics/09-07-index.md`。

共用樣板文字（簡介段、「點樣讀本書」、「橫切主題」同部分標題）同課題文章一樣經 `tools/localize.py` 嘅版本函數本地化，令生成頁喺每個版本讀落自然。

部分標題喺腳本近頂嘅 `PART_TITLES` 字典。生成器用冒號式部分標題（"Part 2: Delivery and Flow Metrics"），永遠唔用長破折號。

## 佢唔掂乜

儲存庫根目錄嘅規格（`spec/index.md`、`spec/structure.md` 同相關檔案）係人手撰寫嘅真相來源。生成器唔寫佢，佢亦唔屬發布網站。如果改結構，自己更新 `spec/structure.md`，然後行 `just nav` 整衍生檔案、`just test` 確認一切對得上。
