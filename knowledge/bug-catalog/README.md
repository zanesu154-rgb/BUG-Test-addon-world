# 历史 Bug 与样包目录

给后续排查用。先按现象找到 Bug 编号，再看对应样包、档案位置和有没有用户验证。

档案是 `The History(Important)/12_天际翻译插件修正.md`，SHA-256 `c8fae9f9b2b05a983dd385e887ccbd93b080a90e49fb2035f11dd4b7ec18de13`。行号只对这一份有效。不要改它。

本目录不把历史测试次数写成「当前版本仍然通过」。助手说的「N 项测试通过」只记成当时的工具声明。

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

| 标记 | 含义 |
| --- | --- |
| `confirmed_by_user` | 用户明确描述现象、指出样包，或说自己测过 |
| `observed_in_tool_output` | 档案里的工具输出直接显示。本目录很少用到原文输出，多数修复声明没有把输出再抄一遍 |
| `confirmed_in_current_source` | 整理时在 `tianji-turn-addon` 源码或现有测试里看到对应实现 |
| `historical_assistant_claim` | 只有当时助手的结论。包括「测试通过」「用某包重跑没变化」 |
| `unresolved` | 样包对不上、用户没验证，或前后说法冲突 |

`BUG-Test-addon-world/ADD-ON/` 和 `WORLD/` 里的 `notes.md` 是后来整理的 PR 列表，不是这份 Claude 档案。目录名和档案对得上时会写明；只在 notes 里出现、档案没写的对应，标 `unresolved`。

## 文件

| 文件 | 内容 |
| --- | --- |
| `samples.md` | 实际上传或用户点名的材料，以及它们算不算长期样本 |
| `bug-index.md` | 按现象列出的历史 Bug |
| `sample-bug-matrix.md` | 样包到 Bug 编号 |
| `regression-evolution.md` | 为什么有些包被反复拿来回归，以及复发 |
| `unresolved.md` | 不能强行归类的缺口 |
