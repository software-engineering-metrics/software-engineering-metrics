# 軟件工程指標

一本做好**軟件工程**量度嘅實作書：點揀反映真結果而唔係活動嘅指標、本書建基嘅框架（流動框架、SPACE 框架、排隊理論同 DORA 指標）、要緊嘅指標家族，同點營運一個改善團隊而唔係監管團隊嘅指標計劃。

本書涵蓋交付同流動、開發者體驗、代碼同質素、產品同業務結果、可靠性同安全，同生成式 AI 點重塑呢啲數嘅意思。

- **[乜嘢係軟件工程指標？](前言/what-are-software-engineering-metrics.md)：** 由呢度開始
- **[導言](前言/introduction.md)：** 呢本書係乜、點樣讀
- **[目錄](前言/table-of-contents.md)：** 完整課題清單

## 點樣讀本書

部分係整數；課題係小數。課題 **N.0** 介紹每個部分；**N.1, N.2, …** 係佢嘅課題。第 9 部分收集附錄（詞彙表、公式參考、檢查清單、範本、成熟度自我評估、參考資料同索引）。每個指標家族課題講原則、建議、取捨、各行各業睇法、例子（企業同政府）、商業理據（ROI/TCO）、反模式、成熟度模型、討論問題同參考資料，並點名指標點俾玩弄、邊個護欄捉到。漸進採用；唔好大爆炸。

## 目錄

### 第 1 部分：量度嘅基礎
- [1.0 介紹](課題/01-00-foundations-of-measurement.md)
- [1.1 點解要量度軟件工程](課題/01-01-why-measure-software-engineering.md)
- [1.2 古德哈特定律同指標嘅心理學](課題/01-02-goodharts-law-and-the-psychology-of-metrics.md)
- [1.3 結果重過產出：揀乜嘢嚟量](課題/01-03-outcomes-over-output.md)
- [1.4 指標管治同擁有權](課題/01-04-metrics-governance-and-ownership.md)
- [1.5 數據來源同埋點](課題/01-05-data-sources-and-instrumentation.md)
- [1.6 工程指標嘅統計素養](課題/01-06-statistical-literacy-for-engineering-metrics.md)

### 第 2 部分：流動指標
- [2.0 介紹](課題/02-00-flow-metrics.md)
- [2.1 流動框架](課題/02-01-the-flow-framework.md)
- [2.2 流動項目：功能、缺陷、風險同債務](課題/02-02-flow-items.md)
- [2.3 流動速度同流動分佈](課題/02-03-flow-velocity-and-flow-distribution.md)
- [2.4 流動時間同流動負載](課題/02-04-flow-time-and-flow-load.md)
- [2.5 流動效率同在製品](課題/02-05-flow-efficiency-and-work-in-process.md)
- [2.6 週期時間同佢嘅組成](課題/02-06-cycle-time-and-its-components.md)
- [2.7 排隊理論](課題/02-07-queueing-theory.md)
- [2.8 精益價值流指標](課題/02-08-lean-value-stream-metrics.md)
- [2.9 拉取請求同代碼審查指標](課題/02-09-pull-request-and-code-review-metrics.md)
- [2.10 DORA 指標框架](課題/02-10-the-dora-metrics-framework.md)

### 第 3 部分：開發者體驗同 SPACE 框架
- [3.0 介紹](課題/03-00-developer-experience-and-space.md)
- [3.1 SPACE 框架](課題/03-01-the-space-framework.md)
- [3.2 滿意度同幸福感指標](課題/03-02-satisfaction-and-well-being-metrics.md)
- [3.3 績效指標同結果代理](課題/03-03-performance-metrics-and-outcome-proxies.md)
- [3.4 活動指標同佢哋嘅局限](課題/03-04-activity-metrics-and-their-limits.md)
- [3.5 溝通同協作指標](課題/03-05-communication-and-collaboration-metrics.md)
- [3.6 效率同流動：深度工作同打擾](課題/03-06-efficiency-and-flow.md)
- [3.7 開發者體驗調查同 DevEx 指標](課題/03-07-developer-experience-surveys-and-devex-metrics.md)

### 第 4 部分：代碼同質素指標
- [4.0 介紹](課題/04-00-code-and-quality-metrics.md)
- [4.1 代碼複雜度指標](課題/04-01-code-complexity-metrics.md)
- [4.2 測試覆蓋率同測試有效性](課題/04-02-test-coverage-and-test-effectiveness.md)
- [4.3 代碼流失同熱點分析](課題/04-03-code-churn-and-hotspot-analysis.md)
- [4.4 靜態分析同代碼異味指標](課題/04-04-static-analysis-and-code-smell-metrics.md)
- [4.5 技術債量度](課題/04-05-technical-debt-measurement.md)
- [4.6 文件同知識指標](課題/04-06-documentation-and-knowledge-metrics.md)

### 第 5 部分：產品同業務指標
- [5.0 介紹](課題/05-00-product-and-business-metrics.md)
- [5.1 缺陷逃逸率同質素逃逸](課題/05-01-escaped-defect-rate-and-quality-escapes.md)
- [5.2 功能採用同使用指標](課題/05-02-feature-adoption-and-usage-metrics.md)
- [5.3 客戶同業務結果指標](課題/05-03-customer-and-business-outcome-metrics.md)
- [5.4 工程成本同單位經濟](課題/05-04-cost-and-unit-economics-of-engineering.md)
- [5.5 工程計劃投資回報](課題/05-05-return-on-investment-for-engineering-initiatives.md)

### 第 6 部分：可靠性、營運同安全指標
- [6.0 介紹](課題/06-00-reliability-operations-and-security-metrics.md)
- [6.1 服務水平指標、目標同錯誤預算](課題/06-01-slis-slos-and-error-budgets.md)
- [6.2 事故指標：偵測、回應同恢復](課題/06-02-incident-metrics.md)
- [6.3 值班、容量同營運負載指標](課題/06-03-on-call-capacity-and-operational-load-metrics.md)
- [6.4 安全同漏洞管理指標](課題/06-04-security-and-vulnerability-management-metrics.md)

### 第 7 部分：AI 時代嘅指標
- [7.0 介紹](課題/07-00-metrics-in-the-age-of-ai.md)
- [7.1 生成式 AI 範式轉移](課題/07-01-the-generative-ai-paradigm-shift.md)
- [7.2 量度 AI 輔助軟件開發](課題/07-02-measuring-ai-assisted-software-development.md)
- [7.3 指標通脹同質素稀釋風險](課題/07-03-metric-inflation-and-quality-dilution-risks.md)
- [7.4 結果遙測做新北極星](課題/07-04-outcome-telemetry-as-the-new-north-star.md)

### 第 8 部分：建立指標計劃
- [8.0 介紹](課題/08-00-building-a-metrics-program.md)
- [8.1 設計工程指標儀表板](課題/08-01-designing-an-engineering-metrics-dashboard.md)
- [8.2 工具格局：自建對購買](課題/08-02-tooling-landscape-build-versus-buy.md)
- [8.3 推出指標而唔滋生恐懼](課題/08-03-rolling-out-metrics-without-breeding-fear.md)
- [8.4 工程指標計劃成熟度模型](課題/08-04-maturity-model-for-engineering-metrics-programs.md)
- [8.5 漸進採用路線圖](課題/08-05-an-incremental-adoption-roadmap.md)

### 第 9 部分：附錄
- [9.0 附錄](課題/09-00-appendices.md)
- [9.1 詞彙表](課題/09-01-glossary.md)
- [9.2 指標定義同公式參考](課題/09-02-metric-definitions-and-formulas-reference.md)
- [9.3 檢查清單](課題/09-03-checklists.md)
- [9.4 範本](課題/09-04-templates.md)
- [9.5 成熟度自我評估](課題/09-05-maturity-self-assessment.md)
- [9.6 參考資料同延伸閱讀](課題/09-06-references-and-further-reading.md)
- [9.7 索引](課題/09-07-index.md)

## 橫切主題

[古德哈特定律](https://en.wikipedia.org/wiki/Goodhart%27s_law)主導每個課題：量度一旦變做目標就唔再係好量度，所以呢度每個指標家族都連埋玩弄途徑同護欄一齊出。通篇結果加權大過產出同活動。政府同企業匯報義務當設計輸入，唔係事後補充，而轉向生成式 AI 當做重新檢視呢啲指標意思嘅理由，唔淨係儀表板多一欄。

## 課題以外

- **[例子](例子/index.md)：** 展示本書概念實際運用嘅細小具體例子。
- **[關於本項目](項目/index.md)：** 本書點建造、檢查同發布。
- **[貢獻](貢獻/index.md)：** 點幫手，同內部風格規則。
