---
name: lfmc-code-review
description: 审查 LFMC 的 PR、提交或补丁，核对文本提取、运行时登记、技术与 UI 保护、键分配和回填稳定性。适用于源码变更、误提取排查和合并前审查。
compatibility: Deterministic checks use Git and Python 3.10+. Requires access to a product checkout and the LFMC knowledge base.
---

# LFMC 源码审查

## 输入

获取产品工作树、PR 或明确的审查起点和终点，以及知识库根目录。有 PR 时记录实时的 base、head 和 CI 对应提交。明确允许的变更范围、预期行为及用户要求的验收。将 `SKILL_DIR` 设为当前技能目录。

## 执行

1. 把 PR 或分支解析为固定 SHA。审查 PR 差异时，以实际 merge base 为起点，并记录该 SHA。用下列命令检查范围和空白错误。按任务决定是否传入可重复的 `--allow` 路径。
   ```sh
   python3 "$SKILL_DIR/scripts/review_diff.py" --repo "$PRODUCT_ROOT" --base "$BASE" --head "$HEAD"
   ```
2. 按[审查参考](references/checklist.md)读取知识库对应条目，并核对当前源码。逐项追踪值从 AST 或资源字段到玩家显示、技术用途、原文比较或命令参数。对每个新增入口找一个正常显示用例和一个相似的反例。
3. 核对分配键的阶段、去重范围和已有键认领。按影响选择固定旧版的跨版本回填、全包输出对照、公开测试或运行时回放。需要执行回归时使用 `lfmc-regression` 的流程。
4. 把缺陷按对游戏逻辑、旧译文或可见文本的影响排序。每项写出文件和行号、触发条件、反例或可复核的因果链。记录已执行检查和未覆盖场景。
5. 仅在任务授权的范围内改动代码或测试。修订后重新审查实际的新 head。

## 输出与验收

返回基线 SHA、审查 head、主要发现、源码与断言对应关系和剩余风险。没有发现时明确记录已检查的路径与限制。脚本 PASS 仅表示 Git 差异检查通过。源码观察、可重现反例、CI 状态、游戏内现象须按各自的证据等级报告。
