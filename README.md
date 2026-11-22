# BUG-Test-addon-world

这个仓库同时放三样东西：

- `The History(Important)/`：LFMC 的原始 Claude 对话档案。只读，不改、不覆盖。
- `knowledge/`：从档案整理出来的历史索引、设计记录、以及和当前源码对过的观察。
- 样包目录：当时用来试刀的附加包和地图。它们不是 LFMC 本身。

LFMC 的产品代码在 `zanesu154-rgb/tianji-turn-addon`。本仓库不修改那份源码。

## knowledge

| 路径 | 内容 |
| --- | --- |
| `knowledge/history/` | 会话索引。先查这里，再按行号回档案 |
| `knowledge/decisions/` | 第二阶段抽出的设计记录。每条都带消息号和行号 |
| `knowledge/current-spec/` | 只收已经对上当前源码或测试的行为。历史对话本身不能写进这里 |
| `knowledge/regression/` | 历史问题对应到现有测试的位置。不在这里新增测试。2026-11-22 的正式基线把合成测试和真实样本分开登记 |
| `knowledge/samples/` | 已核对哈希的样本和正式回归结果。基岩版重塑 1.0.6 的五项检查在 `registry.json` |

历史助手回复、思考摘要和工具输出都不是现行规则。用户说「测过」只说明那一次。
