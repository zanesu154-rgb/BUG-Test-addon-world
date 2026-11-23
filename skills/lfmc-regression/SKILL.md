---
name: lfmc-regression
description: 验证 LFMC 公开套件、真实样本转换、只回填中文和中英双回填的结果，核对旧键、翻译及 Minecraft 实机证据。适用于 PR 回归、版本迁移和样本验收。
compatibility: Requires Python 3.10+ for evidence checks and the product-supported Node.js version for product tests. Private samples and Minecraft are needed only for their corresponding checks.
---

# LFMC 回归验证

## 输入

获取固定的产品基线和候选 SHA、两个独立工作树、预期改变、转换参数及需要验证的模式。真实样本需要知识库中的登记、可访问的样本根目录和包 ID。指定 `SKILL_DIR` 为技能目录。

## 执行

1. 按[回归参考](references/protocol.md)确认样本和执行参数。在每次转换前后核对适用的原包身份。无样本或无法核对身份时记录 UNCOVERED。
2. 用可信的产品工作树运行 `node test/run-tests.js`。保存提交、命令、退出码和实际计数。只有运行了真实样本入口或样本专用转换程序，才能汇报对应的真实样本结果。
3. 按任务范围在相同原包和参数下配对运行首次转换、只放回旧中文、同时放回旧英文和中文。旧语言文件从固定基线生成。每一种模式对照基线的同一种模式，保存原始文件或哈希和分析快照。
4. 对规范化快照运行 `compare`，分别核对旧键丢失、值变化、重新分配和歧义。拆开新增键、源文和译文的检查。需要逐字节一致时额外比较原始文件。
5. Minecraft 独立验收记录包、游戏版本、入口、操作、预期与实测现象。只具备浏览器、Node 回放或用户转述时明确证据来源；仍未核实的路径标记 UNCOVERED。

## 输出与验收

每项检查记录类型、基线与候选 SHA、模式或样包、命令与来源、PASS／FAIL／UNCOVERED 和原因。给出 lost、changed、reassigned、歧义及新增键的计数，附可定位的输出。验证失败应保留差异，输入或身份无法确认则保留缺口。
