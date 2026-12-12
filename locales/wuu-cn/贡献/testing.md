# 测试：校验套件

## 跑伊

```sh
just test
# 或者
python3 tests/validate.py
```

啥地方都跑得起来，只要 Python 3（呒第三方包、呒要网络）。每项检查打一行，任一检查失败就非零退出，CI 里或当提交前钩子都用得。

## 查啥

- **预期题目数**（脚本开头个常数）。
- 各部分里**编号连续**、从 N.0 起。
- 每个题目 **H1 搭文件名**小数一致。
- **H1 标题搭 `spec/structure.md`** 逐字一致，勿单开头小数。
- 每个内容题目（第 1 到第 8 部分、题目 N.1 往上）**必需章节**齐、**顺序正好照模板**。
- 每个内容题目**最低字数**（1,500 词），脚本里有特意例外清单。
- 任何 Markdown 文件里**呒长破折号**。
- **短破折号只辣数字之间**，"2.1–2.8" 过、别个全失败。
- **呒禁用短语**（"not only"、"but also"、"load-bearing"）。
- **全部内部 `.md` 链接通**。
- **正文交叉引用指向真题目**：引个题目号磁盘上呒匹配文件就失败，用搭发布网站题目链接自动化一样个引用模式。
- **维基百科链接格式对**（`https://en.wikipedia.org/wiki/...`）。
- **`spec/structure.md` 搭磁盘文件两个方向一致**。
- **README、首页搭目录页链到每个题目。**

## 检查失败个辰光

失败行点名文件搭问题。常见修法：

- 发现长破折号：改写句子去脱长破折号（U+2014）。勿要单单删脱。
- 缺章节：从题目模板补缺个 `##` 章节。
- 结构勿匹配：加或改名题目呒更新 `spec/structure.md`，或反过来。对齐伊拉。
- 断链：修路径，或改名后更新。
- 编号缺口：重编号让部分从 N.0 连续。

## 校验套件以外

- `just spell` 对仓库跑 [codespell](https://github.com/codespell-project/codespell)。配置（含误报忽略清单）是 `pyproject.toml` 里个 `[tool.codespell]` 段。
- `just stats` 从 `tools/stats.py` 打 Markdown 报告（逐题目字数、薄题目、维基百科链接、参考条目）。

## 持续集成

- `.github/workflows/test.yml` 对每个拉取请求搭非主分支推送跑：校验套件搭 codespell。本仓库勿构建部署网站；渲染辣分开个 `software-engineering-metrics.github.io` 仓库里做。
- `.github/workflows/links.yml` 每周用 [lychee](https://github.com/lycheeverse/lychee) 查外部链接（忽略模式辣 `.lycheeignore`），结果存辣单一个 "Link checker report" issue 里。外部链接特意勿进 PR 路径。

## 测试呒盖个

套件查结构搭风格，勿查真假。伊分勿出参考阿真、正文阿准。引用搭事实要手工或研究过一遍核实。维基百科链接阿存在（相对链接格式）也要网络检查，套件特意呒放，好离线跑。
