# 贡献

谢谢帮忙改进本书。大小贡献都欢迎，从改错字到写新题目。

## 基本规矩

本书遵守严格内部风格。要点：

- 呒长破折号。用逗号、冒号、括号或两句话。
- 呒套话（"not only ... but also"、"load-bearing" 之类）。
- 温暖、朴素、直接个写法。称读者为“侬”。句子短。
- 术语头一趟出现就定义。关键概念头一趟提到链到维基百科。
- 只用真实参考。
- 每个指标族题目点名刷数路子搭护栏。

完整规则辣仓库根个 `spec/conventions.md`，短版是[风格规则](style-rules.md)。机械部分由测试执行。

## 准备

侬要 Python 3 搭 [just](https://github.com/casey/just)。本仓库存书个内容搭规范，加渲染成发布网站个 SvelteKit 站点（`software-engineering-metrics.github.io/`）。

```sh
just         # 列任务
just test    # 跑校验套件
just nav     # 重新生成导航文件
just stats   # 题目数搭字数
```

## 做改动

1. 读相关指南：题目看[撰写](authoring.md)，生成文件看[导航](navigation.md)，测试看[测试](testing.md)。
2. 做能办成事体个最小改动。
3. 加、删、改名或重编号过题目，就更新仓库根 `spec/structure.md` 并跑 `just nav`。
4. 跑 `just test`。必须通过。
5. 辣[更新日志](../project/changelog.md) **Unreleased** 下头加一行条目。

## 做啥好

- 修错误、勿清楚段落或过时引用。
- 改进例子，尤其具体个企业政府例子。
- 拿引用对真实来源核实。
- 补题目覆盖缺口而勿破模板。

## 勿要做啥

- 勿要手改生成文件（`README.md`、各区域个 `index.md`、`front-matter/table-of-contents.md` 搭 `topics/09-07-index.md`）。改题目再跑 `just nav`。
- 勿要直接改 `en-001`、`en-gb` 或 `en-us`；伊拉由 `tools/localize.py` 从 `en-gb-oxendict` 派生。
- 勿要加题目而呒更新 `spec/structure.md`。
- 勿要引进长破折号或禁用短语；测试会失败。

## 报告问题

开 issue 描述问题、文件搭题目，相关个话给正确来源或引用。小而具体个报告最好处理。
