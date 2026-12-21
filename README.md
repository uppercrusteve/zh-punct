# zh-punct

[![ci](https://github.com/uppercrusteve/zh-punct/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/uppercrusteve/zh-punct/actions/workflows/ci.yml)
[![release](https://img.shields.io/github/v/release/uppercrusteve/zh-punct?label=release)](https://github.com/uppercrusteve/zh-punct/releases)
[![license](https://img.shields.io/github/license/uppercrusteve/zh-punct)](./LICENSE)
![python](https://img.shields.io/badge/python-3.10%2B-blue)

**中文排版体检 CLI：只报机器判得准的标点形态错误，自动修复无歧义项，也能接进 pre-commit 与 CI。**

给谁：写中文 Markdown、文档、论文草稿的人；维护文档仓库、想在提交或合并前拦住全半角混用、成对符号不闭合、标点连写、省略号与破折号写法的人。<br>
不做什么：不改文笔、不查错别字和语病、不碰竖排、不替期刊社口径；它不是通用的中文语法检查器。

**English TL;DR** — `zh-punct` is a zero-dependency Python CLI that lints mechanically decidable Chinese punctuation and typography issues: half-width punctuation inside Chinese text, unbalanced paired punctuation, repeated punctuation, and non-standard ellipsis or dash forms. A masking layer skips code blocks, inline code, URLs, HTML tags, front matter and reference lines to keep false positives low. `--fix` only applies unambiguous replacements; output supports text, JSON and GitHub Actions annotations. Requires Python 3.10+; install from Git with pipx or run with uvx.

## 先看效果（合成演示文本，实际运行输出）

`examples/before.md` 是**合成演示文本**，人工构造，非真实稿件。下面是对它实际运行本仓库 CLI 得到的输出：

```text
$ zh-punct examples/before.md
examples/before.md:5:9 ZP001 x 中文里用了半角 ,，应写 ，
examples/before.md:7:3 ZP001 x 中文里用了半角 :，应写 ：
examples/before.md:7:11 ZP006 ! 省略号写成 ...，应为 ……
examples/before.md:9:8 ZP005 x 标点重复 ，，
examples/before.md:9:15 ZP007 ! 破折号写成 --，应为 ——
examples/before.md:11:7 ZP004 x （ 没有闭合
examples/before.md:11:10 ZP001 x 中文里用了半角 )，应写 ）
examples/before.md:11:24 ZP001 x 中文里用了半角 !，应写 ！
```

复制一份再执行 `--fix`，只改无歧义的规则；修复后的文件与 `examples/after.md` 一致，再检查退出码为 `0`：

| 位置 | 改前 | 改后 |
|---|---|---|
| 第 5 行 | `今天先确认三件事,分别是标点、空格和省略号。` | `今天先确认三件事，分别是标点、空格和省略号。` |
| 第 7 行 | `他说:“先跑一遍看看...”` | `他说：“先跑一遍看看……”` |
| 第 9 行 | `标点重复的例子，，还有破折号--这样写不对。` | `标点重复的例子，还有破折号——这样写不对。` |
| 第 11 行 | `他用中文括号（说明)结尾，最后还有一个半角叹号!` | `他用中文括号（说明）结尾，最后还有一个半角叹号！` |

同一文件里的行内代码 `` `a,b` ``、链接 `https://example.com/a?b=1` 和参考文献行 `[1] 张三, 李四. ...` 不会被误报。`examples/after.md` 由实际 `--fix` 生成，并由 `tests/test_cli.py::test_example_fix_matches_expected` 断言。图片版见 [`docs/screenshots/quickstart.png`](docs/screenshots/quickstart.png)（由真实输出渲染，非桌面截图）。

## 安装

需要 Python 3.10+，零运行依赖。

```bash
pipx install git+https://github.com/uppercrusteve/zh-punct
```

不想安装就用 uvx：

```bash
uvx --from git+https://github.com/uppercrusteve/zh-punct zh-punct draft.md
```

装好后自检：

```bash
zh-punct --version
zh-punct --list-rules
```

## 60 秒上手

```bash
zh-punct examples/before.md          # 预期 8 条问题，退出码 1
cp examples/before.md /tmp/demo.md   # 先复制，避免改到仓库里的示例文件
zh-punct /tmp/demo.md --fix          # 修安全项，退出码 0
diff -u examples/after.md /tmp/demo.md   # 无差异
zh-punct examples/after.md           # 干净，退出码 0
```

输出格式是 `文件:行:列 规则号 原始字符 说明`，一行一处。退出码 `0` 干净、`1` 有问题、`2` 用法或编码错误；`--format github` 直接输出 Actions 注解，`--format json` 给编辑器或脚本。

## 用法

```bash
zh-punct draft.md                  # 单文件
zh-punct docs/                     # 递归目录，只收 .md/.markdown/.txt/.rst/.tex/.org
zh-punct docs/ --fix               # 落盘修安全项，剩下的照常报
zh-punct - < draft.md              # 读 stdin
zh-punct --format github docs/     # GitHub Actions 注解
zh-punct --format json docs/       # 给编辑器或脚本
zh-punct --ext .txt corpus/        # 目录递归时临时加后缀
zh-punct --list-rules              # 看全部规则、默认严重度与是否可自动修
```

`--fix` 只改无歧义的规则；改完还有剩项时，退出码仍是 `1`。`--fix` 会直接写回文件，跑之前先提交或备份。

## 接入 pre-commit 与 CI

### pre-commit

复制 [`examples/pre-commit-config.yaml`](examples/pre-commit-config.yaml)，或直接在 `.pre-commit-config.yaml` 里加：

```yaml
repos:
  - repo: https://github.com/uppercrusteve/zh-punct
    rev: v0.1.1
    hooks:
      - id: zh-punct
```

`rev` 与本仓库的 Release tag 对齐。默认只查暂存文件中后缀匹配的文件；需要自动修复时在 hook 下加 `args: [--fix]`，其余未修复项仍会让 hook 失败。

### GitHub Actions

复制 [`examples/github-actions.yml`](examples/github-actions.yml)，或把关键步骤放进自己的 workflow：

```yaml
- uses: actions/checkout@v4
- uses: actions/setup-python@v5
  with:
    python-version: "3.12"
- run: python -m pip install --quiet "git+https://github.com/uppercrusteve/zh-punct@v0.1.1"
- run: zh-punct README.md docs/ --format github
```

`--format github` 输出 `::error` 或 `::warning` 注解；发现问题时退出码 `1`，步骤失败。其他 CI 直接用 `zh-punct <路径>` 即可；把路径换成你要检查的文件或目录。

## 规则

| 编号 | 查什么 | 默认 / 自动改 |
|---|---|---|
| ZP001 | 中文字之间夹半角标点（`, ; : ? ! ( ) .`） | error / 是 |
| ZP002 | 整行没有汉字，却用全角标点 | warn / 否 |
| ZP003 | 汉字与拉丁字母、数字之间缺空格 | off / 是 |
| ZP004 | 成对符号不闭合（`“”（）` 等） | error / 否 |
| ZP005 | 标点连写（`，，`） | error / 是 |
| ZP006 | 用 `...` 或 `。` 顶省略号 | warn / 是 |
| ZP007 | 用 `--` 顶破折号 | warn / 是 |
| ZP009 | 标点落在换行后的行首 | warn / 否 |
| ZP010 | 数字区间用半角 `~` | off / 是 |

按需开关：`--rule ZP003=warn`、`--rule ZP001=off`，可重复、可逗号连写。`off` 连自动修复一起关。每条规则的判据、放过的写法和可能的误报见 [`docs/rules.md`](docs/rules.md)。

## 为什么误报少

误报是这类工具的死因，所以先做掩码层再判：会被误当成正文的片段整段跳过，不参与规则匹配。

- 围栏代码块、缩进代码块、行内代码
- URL、邮箱、自动链接、`<html 标签>`
- 链接目的地 `[文字](dest)`、引用式定义 `[id]: url`
- YAML front matter、HTML 注释
- 反斜杠转义的字符（`\,`）

识别出的写法里另有豁免：小数点和千分位（`3.14`、`1,000`）、版本号（`v0.1.0`）、纯 ASCII 括号内容（`foo(bar)`）、化学式下标（`(NaPO₃)₆`）、Markdown 图片语法开头那个 `!`。参考文献行（`[12] ...` 或表格里的 `| [12] |`）整行的 `, ; :` 不判——GB/T 7714 就要求作者之间用半角逗号，西文题名保留原省略号。

有争议的规则默认关闭：`ZP003`（中英文间距）因为「第3章」「共5人」在中文里本来就合法；`ZP010`（数字区间 `~`）因为工程文档常用 `2~3cm`。需要时再打开。还有行级开关：

```markdown
<!-- zh-punct: off -->
这一段整块不查
<!-- zh-punct: on -->

这一行不查 <!-- zh-punct: skip-line -->
```

以及文件级配置：

```text
# .zhpunctignore，每行一个 glob
draft/**
CHANGELOG.md
```

也可以用 `--ignore GLOB` 或环境变量 `ZH_PUNCT_IGNORE`（按系统路径分隔符分隔：POSIX 为 `:`，Windows 为 `;`）。`--no-markdown` 把文件当纯文本，代码块里的内容也照查，给纯语料用。

目录递归时本来就跳过 `.git/`、`node_modules/`、`.venv/`、`venv/`、`__pycache__/`、`dist/`、`build/`、`.pytest_cache/`、`.ruff_cache/`、`.mypy_cache/` 这类目录，要再排除别的用上面三种方式。

**低误报不等于零误报。** 程序代码混排段落里如果作者故意保留半角，可把 `ZP001` 降为 `warn` 或用 `off` 注释包住；按语义硬换行的散文里 `ZP009` 会偏多；参考文献行整行豁免也可能放过该行真实的全半角混用。遇到误报请带脱敏片段开 Issue。

## 边界

- 判的是形态，不是文笔。该不该断句、逗号还是分号、语气对不对，它不知道。
- 错别字、搭配、语序属于另一类工具，这里不碰。
- 繁体、日文能跑，但规则是按简体调的，没针对性验证。竖排不管。
- 规则依据是 GB/T 15834—2011《标点符号用法》里可机械判定的部分，判断类条文没实现。
- 半角句点只在前后都是汉字时按 `ZP001` 报；行末的 `.` 可能漏报。
- 它报了多半该改，它没报不代表写对了。各家出版社、期刊社的细则跟这里打架时，以对方投稿规范为准，用 `--rule` 关掉对应编号。

方法、误报控制与验证记录见 [`docs/methods.md`](docs/methods.md)。

## 开发与验证

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e . pytest ruff
ruff check .
pytest
zh-punct README.md docs/ --format github
```

CI 在 Ubuntu 的 Python 3.10、3.12、3.13 与 Windows 的 Python 3.13 上跑 `ruff` 和 `pytest`；另有 `selfcheck` job 让 `README.md` 和 `docs/` 通过本工具自检。当前测试包括 86 条原有规则、掩码与 CLI 测试，以及示例输出、版本一致性和 pre-commit 清单的防回归测试。改动前请先读 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 参与贡献与反馈

- 发现误报或漏报：请开 [GitHub Issue](https://github.com/uppercrusteve/zh-punct/issues)，附最小复现片段、期望行为、实际输出；贴日志前先脱敏。如果是某种写作场景需要保留半角，可以先用 `--rule` 或注释开关绕过。
- 想加规则或改判据：在 `src/zh_punct/rules.py` 的 `RULES` 里登记，写检查函数挂进 `CHECKS`，再补测试。**反例测试至少和正例一样多**，覆盖代码块、URL、纯英文行三种语境；行为变化同步更新 `docs/rules.md`、`docs/methods.md` 与 `CHANGELOG.md`。
- 如果这个工具帮你省了手查标点的时间，欢迎点 Star；想改成自己项目或期刊的规则，欢迎 fork。
- 版本记录见 [`CHANGELOG.md`](CHANGELOG.md)，每个 Release 的变更说明见 [Releases](https://github.com/uppercrusteve/zh-punct/releases)。

## 引用与许可

- 需要引用时可用 [`CITATION.cff`](CITATION.cff) 里的元数据（软件名、版本、仓库地址与 MIT 许可）；没有 DOI 时不要伪造 DOI。
- 许可：[MIT](LICENSE)。
