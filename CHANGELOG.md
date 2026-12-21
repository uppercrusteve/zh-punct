# 变更

## 0.1.1 — 2026-12-22

文档、示例与集成修正；规则判定逻辑未改。

### 修正

- `examples/before.md` 换成真正能触发 8 条诊断的合成演示文本，并标注「合成演示 · 人工构造，非真实稿件」；`examples/after.md` 改由 `zh-punct --fix` 实测生成，与 `examples/before.md` 保持 `--fix` 等价。修复审查项 #4、#5、#6。
- README 更正 `ZH_PUNCT_IGNORE` 的分隔符说明：使用系统路径分隔符，POSIX 为 `:`，Windows 为 `;`。
- README 补充半角句点只在前后都是汉字时按 `ZP001` 报告的已知漏报边界。

### 新增与文档

- README 重写：首屏给出合成演示文本的真实报错输出与修复前后对照、目标用户、pipx 与 uvx 一键安装、60 秒上手、pre-commit 与 GitHub Actions 可复制配置、低误报设计、边界与英文 TL;DR。
- 新增 `.pre-commit-hooks.yaml`：下游可用 `repo: https://github.com/uppercrusteve/zh-punct` 与 `rev: v0.1.1` 引用 `zh-punct` hook；本地用 pre-commit 4.7.0 验证通过。
- 新增 `CONTRIBUTING.md`、`docs/methods.md`、`CITATION.cff`、`docs/screenshots/quickstart.png`（实际 CLI 输出渲染，非桌面截图）。
- 新增可复制配置 `examples/pre-commit-config.yaml`、`examples/github-actions.yml`。
- 新增 `tests/test_examples_and_packaging.py`：防止示例再次退化为零输出，并检查版本一致与 hook 清单。

### 升级说明

- 运行行为与 CLI 参数不变；已有 `--rule`、`--fix`、`--format`、退出码与规则编号全部保持兼容。
- 原 86 条测试全部保留并通过；新增 5 条防回归测试后共 91 条。

## 0.1.0

首个公开版本。

- 九条规则：全半角混用、纯英文全角、中西文间距、成对符号、标点连写、省略号、破折号、避头尾、数字区间
- 掩码层跳过代码块、行内代码、URL、HTML 标签、链接目的地、front matter、HTML 注释、转义字符
- `--fix` 只落安全规则；`--format json|github`；退出码 0/1/2
- `.zhpunctignore`、`--ignore`、`ZH_PUNCT_IGNORE`
- 参考文献行与化学式下标豁免
