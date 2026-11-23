---
name: lfmc-knowledge-archive
description: 维护 LFMC 私有知识库，核对 PR、提交、CI 和样本证据后更新基线、决策、Bug 索引、回归映射与样本登记。适用于阶段归档、证据修订或知识库 PR。
compatibility: Deterministic checks use Git and Python 3.10+. Requires a knowledge repository checkout and access to relevant product evidence.
---

# LFMC 知识库归档

## 输入

获取知识库目标分支和固定基线、产品提交或 PR、允许修改的路径、证据来源和待归档范围。需要新正式基线时确认合并状态及目标提交是否已进入产品主线。指定 `SKILL_DIR` 为技能目录。

## 执行

1. 按[归档参考](references/evidence.md)读取当前文档和历史记录。先核对范围内所有事实与版本，再写内容。PR Head、Merge commit、CI 实际运行提交分别记账，暂缺的数据记 UNCOVERED。
2. 对照实际源码、CI 日志、真实样本报告和用户实机记录。记录来源、适用 SHA、样本身份与覆盖范围，保存历史失败经验及证据归属。
3. 在独立文档分支上为现行规格、Bug 索引、回归映射和样本登记作最小增补。区分新旧基线，保留编号，沿用既有 Markdown 表格及登记结构。检查历史、样包和产品仓库的改动边界。
4. 用下面的脚本验证已提交的候选树。每条 `--allow` 填入本次明确允许改动的一个文档路径。
   ```sh
   python3 "$SKILL_DIR/scripts/check_archive.py" --repo "$KB_ROOT" \
     --base "$BASE" --head "$HEAD" --allow knowledge/current-spec/README.md
   ```
5. 按授权提交归档 PR，将独立检查结果与引用历史的结果分别列出。等待审核后再进入合并阶段。

## 输出与验收

交付归档基线、实际文件清单、PR／提交及 CI 交叉核对、Markdown、JSON、链接和历史完整性结果。任何缺失证据保留来源与 UNCOVERED。自动检查只覆盖明确列出的结构和变更范围，归档事实仍须逐项查证。
