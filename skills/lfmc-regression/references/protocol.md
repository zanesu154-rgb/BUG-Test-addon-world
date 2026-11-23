# 回归参考

按仓库布局链接知识库。单独安装时，从提供的知识库根目录读取相同路径。

| 资料 | 用途 |
| --- | --- |
| [正式规格](../../../knowledge/current-spec/README.md) · [回归映射](../../../knowledge/regression/history-to-tests.md) | 固定基线和断言证据 |
| [样本登记](../../../knowledge/samples/registry.json) · [样本与 Bug 对照](../../../knowledge/bug-catalog/sample-bug-matrix.md) | 包身份、SHA-256 和真实覆盖 |
| [兼容决策](../../../knowledge/decisions/compatibility.md) · [证据标记](../../../knowledge/bug-catalog/README.md) | 旧键认领、证据等级和历史说法 |

## 样本核验与运行

```sh
python3 "$SKILL_DIR/scripts/regression.py" sample \
  --registry "$KB_ROOT/knowledge/samples/registry.json" --root "$SAMPLE_ROOT" --id "$SAMPLE_ID"
```

在固定产品提交核对 `test/run-real-samples.js` 支持的样本与退出语义。使用基线的注册样本入口时，将 `LFMC_SAMPLE_ROOT` 指向登记文件与包都存在的私库根目录。即使进程退出 0，缺少报告或明确跳过仍是 UNCOVERED。有覆盖缺口的报告要按项记录。五号化合物的三模式对照使用完整原包和经审核的转换驱动，保留参数、产物路径与证据。缺少驱动时记录 UNCOVERED。

| 模式 | 基线和候选使用的输入 |
| --- | --- |
| `fresh` | 同一未转换原包 |
| `zh-only` | 同一原包加固定旧版中文译文，记录是否使用带短记号的合成译文 |
| `en-zh` | 同一原包加相同的固定旧版英文和中文 |

`compare` 输入是 UTF-8 JSON，包含 `mode`、`entries` 和可选的 `revision`。每条 `entries` 包含 `scope`（包、输出归属或字典路径）、`key`、`source`（精确原文）和 `translations`（语言到值的对象）。用相同产品解析逻辑读取两边的 lang 文件，保留原始文件。提供已检查的语言值，键或语言缺失须反映在快照中。不同作用域中相同的键分别记录。重复键需先调查。

```json
{"mode":"zh-only","revision":"example-base","entries":[{"scope":"RP","key":"script.guide.str_1","source":"Open the gate","translations":{"zh_CN":"打开门"}}]}
```

```sh
python3 "$SKILL_DIR/scripts/regression.py" compare baseline.json candidate.json
```

脚本把同作用域唯一原文从旧键移到另一键列为重新分配。同原文的多键或保留原映射后的新增同原文键列为歧义，须核对条目身份。原文改写伴随键变更时，人工用属性路径或其他独立证据关联两条记录。脚本输出键和计数，可用于私库审查，转载前按样本权限处理。比较通过只证明给定快照的键值稳定性。

三个子结果可能同时命中。例如旧键消失且其原文出现在另一键时，同时计入 lost 和 reassigned。
