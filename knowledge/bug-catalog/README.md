# 历史 Bug 与样包目录

给后续排查用。先按现象找到 Bug 编号，再看对应样包、档案位置和有没有用户验证。

档案是 `The History(Important)/12_天际翻译插件修正.md`，SHA-256 `c8fae9f9b2b05a983dd385e887ccbd93b080a90e49fb2035f11dd4b7ec18de13`。行号只对这一份有效。不要改它。

本目录不把历史测试次数写成「当前版本仍然通过」。助手说的「N 项测试通过」只记成当时的工具声明。2026-11-22 正式基线 `a60e933` 的后续写在各编号下面，不新编编号。真实样本的 UNCOVERED 不算通过。

## 怎么查

1. 在 `bug-index.md` 里按现象找编号，例如「命令被当成文本」「JSON UI」「说话人变成正文」。
2. 到 `sample-bug-matrix.md` 看这个编号连到哪个样包，证据是用户原话、上传文件，还是助手声明。
3. 用消息号回档案，不要整份读入：

```bash
python3 knowledge/history/lookup.py --archive "The History(Important)/12_天际翻译插件修正.md" --message 392
```

4. 当前源码或现有测试是否还覆盖，看 `knowledge/decisions/` 和 `knowledge/regression/history-to-tests.md`。没有写进去的，就是这次没复核到。
5. 对不上的放在 `unresolved.md`，不要补一个看起来合理的样包。

## 证据标记

一条记录可以同时带几个标记。用户说了现象，不等于用户确认了样包，也不等于用户确认修复已经生效。

| 标记 | 含义 |
| --- | --- |
| `user_confirmed_symptom` | 用户描述了看到的现象或贴出了出错的文本 |
| `user_confirmed_sample` | 用户把这个现象归到某个样包或文件名 |
| `historical_fix_claim` | 当时助手声明已经修复，或解释了原因和改法 |
| `user_confirmed_fix` | 用户在修复之后说自己看到结果正常 |
| `source_has_logic` | 整理时在 `tianji-turn-addon` 源码里看到对应逻辑。不表示测试覆盖了它 |
| `test_covers` | 现有 `test/run-tests.js` 里有对应断言。不表示重新跑过，也不表示历史样包今天仍通过 |
| `historical_assistant_claim` | 助手的其他结论，例如测试次数、重跑后「提取结果没变」 |
| `observed_in_tool_output` | 档案里的工具输出直接显示 |
| `unresolved` | 证据不足或前后说法冲突 |

`confirmed_by_user` 和 `confirmed_in_current_source` 不再使用。前者分不清现象、样包和修复；后者把源码和测试算成一件事。

2026-11-29 的新增记录另外使用四个等级，不替换上表，也不把旧标记改名：

| 标记 | 含义 |
| --- | --- |
| `CONFIRMED` | 这次归档核对过仓库提交、源码位置，或重新计算过样本身份 |
| `REPORTED` | 来自对应 PR 的报告。这次归档没有独立重跑 |
| `UNCOVERED` | 尚未验证 |
| `OPEN` | 问题仍未解决，不能写入已修复档案 |

`BUG-Test-addon-world/ADD-ON/` 和 `WORLD/` 里的 `notes.md` 是后来整理的 PR 列表，不是这份 Claude 档案。目录名和档案对得上时会写明；只在 notes 里出现、档案没写的对应，标 `unresolved`。

## 文件

| 文件 | 内容 |
| --- | --- |
| `samples.md` | 实际上传或用户点名的材料，以及它们算不算长期样本 |
| `bug-index.md` | 按现象列出的历史 Bug |
| `sample-bug-matrix.md` | 样包到 Bug 编号 |
| `regression-evolution.md` | 为什么有些包被反复拿来回归，以及复发 |
| `unresolved.md` | 不能强行归类的缺口 |
