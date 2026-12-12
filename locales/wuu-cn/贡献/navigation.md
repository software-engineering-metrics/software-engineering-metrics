# 导航：生成文件哪能工作

每个语言区域，四个导航工件从该区域个题目生成，勿是手写（加 `README.md`，只为参考区域 `en-gb-oxendict` 生成一趟）：

- `README.md`（仓库首页个目录；只参考区域）
- `locales/<locale>/index.md`（发布网站个首页）
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md`（带链接个主题索引）

伊拉由 [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py) 生出。勿要手改，因为下趟生成会盖脱侬个改动。

## 几时重新生成

碰着下头情形就跑 `just nav`（或 `python3 tools/gen_nav.py`）：

- 加、删、改名或重编号题目，或
- 改题目个 `# N.M Title` 标题（目录用伊）。

改过 `locales/en-gb-oxendict/` 下任何物事就先跑 `python3 tools/localize.py`，让另外三个区域个题目（连生成标题）辣 `gen_nav.py` 读之前是最新个；见 [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)。

## 哪能运作

每个区域，`gen_nav.py` 读每个 `locales/<locale>/topics/*.md` 文件、按小数编号排、按部分分组，并且：

- 从每个题目个 H1 标题建分部分目录，
- 写进 `locales/<locale>/index.md` 搭 `locales/<locale>/front-matter/table-of-contents.md`（只参考区域还写 `README.md`），
- 扫实质题目（第 1 到第 8 部分）寻固定一批关键术语，拿主题索引写到 `locales/<locale>/topics/09-07-index.md`。

共享样板文字（引言段、“哪能读本书”、“横切主题”搭部分标题）同题目正文一样经 `tools/localize.py` 个区域函数本地化，让生成页面辣每个区域读起来自然。

部分标题住辣脚本开头附近个 `PART_TITLES` 字典里。生成器用冒号式部分标题（"Part 2: Delivery and Flow Metrics"），从来勿用长破折号。

## 伊勿碰啥

仓库根个规范（`spec/index.md`、`spec/structure.md` 搭伴随文件）是手写真相来源。生成器勿写伊，伊也勿是发布网站一部分。改结构就自家更新 `spec/structure.md`，再跑 `just nav` 生派生文件、`just test` 确认全对得上。
