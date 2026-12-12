# 风格规则（共享、可执行）

内部风格集辣一处。标“(test)”个项目由 `tests/validate.py` 执行；违反就构建失败。完整叙述版是仓库根个 `spec/conventions.md`。

## 硬规则

- **呒长破折号。** 从来勿用长破折号（U+2014）。用逗号、冒号、括号或两句话。短破折号（U+2013）只准用辣数字区间，像 `1–9` 或 `2.1–2.8`。(test)
- **呒套话。** 勿用 "not only ... but also"、"but also" 或 "load-bearing"。避开 "It's important to note"、"In today's fast-paced world"、"It's crucial to consider"、"It appears that"、"One could argue" 搭 "it's not just X, it's Y" 公式。(test，头三样)
- **术语头一趟出现就定义。** 每个题目头一趟用缩写行话就展开定义，比方“平均恢复时间（MTTR）”。
- **关键概念链到维基百科**，头一趟提到辰光、每题目一趟、只辣正文里。形式：`[term](https://en.wikipedia.org/wiki/Article_Title)`。从来勿辣标题、表格、代码或参考章节里。(链接形式有测试)
- **只用真实参考。** 真著作个作者搭书名。呒编造书名、作者或网址。
- **点名刷数路子。** 指标族题目讲指标哪能拨刷、啥护栏抓（题目 1.2）。

## 口气

- 温暖、直接、鼓励人。称读者为“侬”。短句、朴素词。要点开头。
- 有主见、实用。对供应商中立。产品名只当事实例子提。

## 结构 (test)

- 内容题目用 [`chapter-template.md`](chapter-template.md) 里个确切章节顺序。
- 头一个标题是 `# N.M Title`（点分题目编号），搭文件个补零 `PP-CC` 前缀一致。
- 每部分里编号连续、从 N.0 起。

## 编辑之后

- 改过题目集合就更新 `spec/structure.md` 并跑 `just nav`。
- 总归跑 `just test`。
