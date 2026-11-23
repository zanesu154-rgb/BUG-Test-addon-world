# 源码审查参考

以下路径按仓库布局链接。技能单独安装时，在调用方提供的知识库根目录下读取相同的 `knowledge/` 路径。

| 需要判定 | 先读 |
| --- | --- |
| 正式基线、功能与测试口径 | [现行规格](../../../knowledge/current-spec/README.md) |
| 提取范围、字典身份与 AST 判断 | [提取决策](../../../knowledge/decisions/extraction.md) |
| 静态改写、运行时登记和延后流程 | [只读替换](../../../knowledge/decisions/readonly-replacement.md) |
| 格式、回填和保留原值的兼容要求 | [兼容性决策](../../../knowledge/decisions/compatibility.md) |
| 已否决方案、证据与回归映射 | [失败尝试](../../../knowledge/decisions/failed-attempts.md) · [Bug 索引](../../../knowledge/bug-catalog/bug-index.md) · [测试映射](../../../knowledge/regression/history-to-tests.md) |

## 核对顺序

- 验证 AST 使用位置和绑定身份。检查同名变量、嵌套作用域、不可达分支、动态索引、正常玩家文本与技术位置相邻的情况。各别特例从其具体形状验证，检查是否改变全局 `looksLikeText` 或 `looksLikeCommand`。
- 追踪命令、内部比较、UI 比较和原样保留通路。检查 `uiCompared` 及 `NS.hasKeyRefs()` 的保护有没有被新增直接登记、包装或延后路径绕过。对比静态改写和 `reg()` 登记，核查原字符串是否继续供技术逻辑使用。
- 核对 `deferredTopics` 是否在常规提取后分配，复用已有键时当前脚本是否也有登记。检查独立键系列的基名、旧系列序号、语言字典的属性路径身份、加载顺序和首用时机。
- 检查首转、仅中文回填和中英双回填时的允许差异。用真实旧版本输出建对照，记录旧键、旧原文、旧译文、重复来源以及新增键的分配。
- 用源码检查确认静态可见的范围。用运行时回放确认输出结构，用实际转换产物确认键和译文，用 Minecraft 实机记录确认游戏内现象。引用的行号与提交必须对应。

## 证据和分级

导致游戏流程损坏或旧译文不可恢复时优先报告。对确认的误提取、漏提取和具体回归给出复现。对可疑而缺乏输入、执行或作用域证据的场景，保留 UNCOVERED 与待验证条件。历史助手说法保留来源标签。参考 [证据标记](../../../knowledge/bug-catalog/README.md)。
