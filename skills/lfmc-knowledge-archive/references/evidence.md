# 知识库归档参考

技能单独安装时，从提供的知识库根目录读取下列链接对应路径。

| 归档内容 | 权威文档 |
| --- | --- |
| 当前正式基线与历史快照 | [现行规格](../../../knowledge/current-spec/README.md) |
| Bug 编号、样本关系和未决项 | [Bug 索引](../../../knowledge/bug-catalog/bug-index.md) · [样本矩阵](../../../knowledge/bug-catalog/sample-bug-matrix.md) · [未决项](../../../knowledge/bug-catalog/unresolved.md) |
| 提取、兼容和不再采用的方案 | [提取决策](../../../knowledge/decisions/extraction.md) · [兼容性决策](../../../knowledge/decisions/compatibility.md) · [只读替换](../../../knowledge/decisions/readonly-replacement.md) · [失败尝试](../../../knowledge/decisions/failed-attempts.md) |
| 测试映射和正式样本 | [历史到测试](../../../knowledge/regression/history-to-tests.md) · [登记 JSON](../../../knowledge/samples/registry.json) |
| 历史校验与取证 | [历史索引入口](../../../knowledge/history/README.md) · [完整性报告](../../../knowledge/history/integrity-report.md) · [证据标记](../../../knowledge/bug-catalog/README.md) |

## 证据确认

- PR 标题、最终 Head、合并 SHA 和 CI 状态来自仓库。测试计数从对应运行的日志或可复核的本地输出读取。注明运行提交，只有确认等价的文件树才把证据映射到合并提交。
- 公开合成测试、真实样本测试和 Minecraft 实机分别记录。附包身份、SHA-256、输入模式、是否本次重跑、结果来源及执行范围。保留报告中的 UNCOVERED 和历史测试计数。
- 用户确认现象、用户确认样本、用户确认修复、源码观察、测试断言和工具结果分别记证据等级。助手历史说明按来源引用；缺原始证据的归因或根因记 UNCOVERED。用历史索引定位消息，保留原始历史文件和历史哈希。
- 优先在既有 Bug 项下追加，避免重新编号或重复建立同一缺陷。更新正式基线时明确旧快照的历史属性。修改登记 JSON 前检查现有结构，并使用核对过的版本、字节数和哈希。
- 用链接指向权威知识，避免在技能中维护另一份事实台账。文档结构检查通过后，人工核对新增来源仍可获得、行号确实覆盖对应断言、结论措辞没有扩大证据范围。
