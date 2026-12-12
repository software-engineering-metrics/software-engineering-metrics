# 測試：驗證套件

## 執行

```sh
just test
# or
python3 tests/validate.py
```

佢喺邊度都行得，只要 Python 3（冇第三方套件、唔使網絡）。每項檢查印一行，任何失敗就以非零退出，所以喺 CI 同 pre-commit 鈎都用得。

## 佢查乜

- **預期課題數**（腳本頂嘅常數）。
- 每部分內**連續編號**，由 N.0 起。
- 每個課題 **H1 同檔名小數相配**。
- **H1 標題同 `spec/structure.md`** 逐字相配，唔淨開頭小數。
- 每個內容課題（第 1 至 8 部分、課題 N.1 起）有**必需部分**，**次序同範本完全一樣**。
- 每個內容課題有**最低字數**（1,500 字），刻意例外喺腳本嘅許可清單。
- 任何 Markdown 檔案**冇長破折號**。
- **短破折號只喺數字之間**，所以 `2.1–2.8` 過，其他一律失敗。
- **冇禁用短語**（"not only"、"but also"、"load-bearing"）。
- **所有內部 `.md` 連結解析到。**
- **文章交叉引用指向真課題**：引用冇對應檔案嘅課題號會失敗，用同發布網站課題自動連結一樣嘅引用模式。
- **Wikipedia 連結格式正確**（`https://en.wikipedia.org/wiki/...`）。
- **`spec/structure.md` 同磁碟檔案相配**，雙向。
- **README、首頁同內容頁連晒每個課題。**

## 檢查失敗時

失敗行講明檔案同問題。常見修法：

- 搵到長破折號：改寫句子移走長破折號 (U+2014)。唔好淨刪。
- 缺部分：由課題範本加返缺嘅 `##` 部分。
- 結構唔配：你加咗或改名課題但冇更新 `spec/structure.md`，或者相反。拉返一致。
- 壞連結：修路徑，或改名後更新。
- 編號缺口：重新編號令部分由 N.0 連續。

## 驗證套件以外

- `just spell` 喺成個儲存庫行 [codespell](https://github.com/codespell-project/codespell)。設定（包括誤報忽略清單）係 `pyproject.toml` 嘅 `[tool.codespell]` 部分。
- `just stats` 由 `tools/stats.py` 印 Markdown 報告（逐課題字數、薄課題、Wikipedia 連結、參考條目）。

## 持續整合

- `.github/workflows/test.yml` 喺每個拉取請求同非主分支推送時行：驗證套件同 codespell。本儲存庫唔建造或部署網站；渲染喺另一個 `software-engineering-metrics.github.io` 儲存庫做。
- `.github/workflows/links.yml` 每週用 [lychee](https://github.com/lycheeverse/lychee) 查外部連結（忽略模式喺 `.lycheeignore`），結果留喺單一「Link checker report」issue。外部連結刻意唔入 PR 路徑。

## 測試冇覆蓋

套件查結構同風格，唔查真偽。佢講唔出參考資料係咪真、文章準唔準。人手或研究核實引用同事實。Wikipedia 連結存在（有別於連結格式）亦要網絡檢查，套件刻意唔包，令佢可離線行。
