# 参与贡献

感谢愿意改进 `zh-punct`。这个项目优先保证两件事：**判据可解释、误报可控制**。新增规则或修复 bug 时，请守住这两条。

## 快速开始

```bash
git clone https://github.com/uppercrusteve/zh-punct
cd zh-punct
python -m venv .venv && . .venv/bin/activate
pip install -e . pytest ruff pre-commit
ruff check .
pytest
zh-punct README.md docs/ --format github
```

Windows PowerShell 激活虚拟环境用 `.venv\Scripts\Activate.ps1`；其余命令相同。CI 还会在 Windows 的 Python 3.13 与 Ubuntu 的 Python 3.10、3.12、3.13 上跑测试。

## 报 bug 或误报

请开 [Issue](https://github.com/uppercrusteve/zh-punct/issues)，尽量包含：

- 最小复现片段，最好只有一行或几行，并说明它是合成示例还是真实文档；
- 实际输出与期望行为，涉及规则编号、行列号时请一并给出；
- 运行环境：操作系统、Python 版本、`zh-punct --version`；
- 如果是误报，说明该场景属于哪种写作规范（GB/T 15834、期刊要求、代码混排等）。

贴日志前先脱敏，不要提交未公开稿件、个人信息或凭据。能先用 `--rule CODE=warn` 或 `<!-- zh-punct: off -->` 绕过的问题，也请说明绕过方式。

## 改规则或修 bug

- 规则登记在 `src/zh_punct/rules.py` 的 `RULES`，检查函数挂到 `CHECKS`。只增加机器判得准的形态规则；有争议的规则默认 `off`。
- 新规则必须有正例测试与反例测试，**反例至少和正例一样多**，至少覆盖代码块、URL、纯英文行三种容易误报的语境。
- 涉及自动修复时，要测试替换区间、重叠冲突、CRLF 保留，以及 `off` 规则不被改动。
- 同步更新 `docs/rules.md`、`docs/methods.md`（判据或边界变化时）与 `CHANGELOG.md`。
- 不要为了通过测试而放宽已有断言；如果确实要改变既有行为，在 PR 描述里写清原因、迁移方式和反例。

## 改文档或示例

- `examples/before.md` 是合成演示文本，文件内必须保留「合成演示」来源标注；它不是真实稿件，也不能伪装成实测数据。
- `examples/after.md` 必须由对 `examples/before.md` 执行 `zh-punct --fix` 得到，测试会逐字节比较。改完 `before.md` 后请重新生成 `after.md`，不要手写。
- README 里的运行输出必须来自实际命令；改完请重跑并更新 `docs/screenshots/quickstart.png`（由真实输出渲染，并在正文说明不是桌面截图）。
- README.md 与 `docs/` 会被 `zh-punct README.md docs/ --format github` 自检，请保证通过。
- 新规则、行为变化或集成方式变化时，在 `CHANGELOG.md` 增加条目；版本号在 `pyproject.toml` 与 `src/zh_punct/__init__.py` 保持一致。

## 集成与发布说明

- `.pre-commit-hooks.yaml` 是给下游项目引用的 hook 清单；修改后请用 `pre-commit try-repo . zh-punct --files examples/after.md` 与 `--files examples/before.md` 各验证一次（前者应通过，后者应报出问题）。
- 预提交配置示例在 `examples/pre-commit-config.yaml`，GitHub Actions 示例在 `examples/github-actions.yml`；示例里的 `rev` 与 tag 要跟发布版本对齐。
- 提交 PR 时请说明是否改动了运行时规则，还是只改文档、示例或集成配置；CI 变绿之前不要合并。
- 欢迎提交真实环境的误报/漏报样本，但不要伪造测试数据或使用未经脱敏的稿件片段。

## 许可

提交贡献即表示同意以 MIT 许可发布你的贡献。
