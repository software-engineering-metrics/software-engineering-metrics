# 关于本项目

本书个项目文档：哪能拼起来、哪能构建检查、真相来源辣啥地方。书本身见[目录](../index.md)。

## 项目地图

- **书：** 辣 `locales/` 下以多个语言区域发布；见 [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md)。本区域 `wuu-cn` 是吴语译本；`en-gb-oxendict/topics/`（63 个文件）、`en-gb-oxendict/front-matter/` 搭第 9 部分附录是手写源头；`en-001`、`en-gb`、`en-us` 从伊派生。
- **真相来源：** 仓库根个 `spec/`（勿发布到网站）。结构辣 `spec/structure.md` 声明，写作规则辣 `spec/conventions.md`，拼写辣 `spec/oxford-spelling.md`。别个一切按伊建。
- **工具：** `tools/localize.py` 派生另外三个区域；`tools/gen_nav.py` 生成导航；`tests/validate.py` 执行规范；`justfile` 拿伊拉接起来。
- **贡献者指南：** 仓库根个 [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)，搭[贡献章节](../contributing/index.md)里个指南。

## 构建搭检查

校验套件用 Python 3 跑，呒别个依赖、呒要网络。任务经 [just](https://github.com/casey/just) 跑。

```sh
just test    # 校验结构、风格、链接，规范对磁盘
just nav     # 重新生成导航文件
just check   # 先 nav 再 test
just stats   # 题目数搭字数
```

本仓库存书个内容搭规范。由分开个 [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io) 仓库渲染成网站。

## 规范驱动开发辣搿里哪能运作

规范先行。`spec/structure.md` 讲有啥题目、哪能编号。`spec/conventions.md` 讲伊拉必须哪能写。题目按两样撰写。`tools/gen_nav.py` 从题目派生导航，`tests/validate.py` 拿结果对回规范核。题目搭规范勿一致个话测试失败，就是拿伊拉对齐个信号。

搿防漂移：改动只有规范、题目、生成个导航搭测试全一致才算“做好”。

## 值得晓得个设计决定

- **扁平、小数编号题目。** 文件是 `locales/<locale>/topics/PP-CC-slug.md`，每个区域同一 slug。部分是整数；题目是小数；N.0 是部分介绍。保稳定标识、让工具呒要目录树就排序分组。
- **一个手写区域、三个派生。** `en-gb-oxendict` 是牛津拼写，大多数国际标准机构个内部风格（见 `spec/oxford-spelling.md`）；`en-001`、`en-gb`、`en-us` 机械派生，译文从来勿离源漂移。
- **生成导航。** 目录、内容页搭主题索引是生成个，从来勿离题目漂移。
- **离线、呒依赖测试。** 套件只用标准库，啥地方都跑得起来，含 CI 搭提交前钩子。
- **交叉引用保纯文本。** 正文按小数编号指题目（"see topic 2.1"），按规范要求；渲染网站负责拿搿些引用变链接。
- **呒长破折号，按规则也按测试。** 特意风格选择，执行起来让书长大后仍成立。
- **每个指标族点名自家刷数路子。** 搿是模板里姊妹项目 `software-engineering-guide` 呒对应个一条规则：伊存在因为本书整个主题是度量，度量本身个风险必须是一等公民，勿是暗含。

## 延伸阅读

- [撰写](../contributing/authoring.md)：写作编辑题目。
- [导航](../contributing/navigation.md)：生成文件哪能工作。
- [测试](../contributing/testing.md)：测试查啥、哪能修失败。
- [例子](../examples/index.md)：小、具体例子。
- [更新日志](changelog.md)：值得注意改动个历史。
