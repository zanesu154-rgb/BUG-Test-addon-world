# LFMC Agent Skills

本批技能以知识库归档合并提交 `e908bde87af219ccf3aec7961746a9f59ece3919` 为起点。知识库提供事实和历史记录，技能提供审查、验证、归档的操作步骤。产品基线与证据等级从知识库读取。

## 研究与设计

| 来源 | 采用方式 |
| --- | --- |
| Agent Skills 开放规范 | 独立目录和 `SKILL.md` 为必需。YAML 中的 `name` 和 `description` 为必需。名称与目录相同，1–64 字符，只使用小写、数字和连字符，禁止连续连字符或以连字符起止。描述不超过 1024 字符 |
| 渐进式披露建议 | 主文件只放触发条件、输入、步骤和验收。可选的 `references/` 按任务加载，确定性操作放在 `scripts/`。本批主文件为 23–27 行 |
| Anthropic 仓库示例 | `skill-creator` 展示了按需加载的参考和可复查评估，`mcp-builder` 展示了按阶段组织长流程，`webapp-testing` 展示了用脚本封装重复操作。本批使用这些组织惯例，采用开放规范目录命名和可移植 CLI |

阅读时的来源版本为开放规范仓库 `83021e2` 和 Anthropic 仓库 `e4bb5d9`。[开放规范](https://agentskills.io/specification) · [Anthropic Skills](https://github.com/anthropics/skills)

## 目录与知识映射

```text
skills/
├── README.md
├── lfmc-code-review/
│   ├── SKILL.md
│   ├── references/checklist.md
│   └── scripts/review_diff.py
├── lfmc-regression/
│   ├── SKILL.md
│   ├── references/protocol.md
│   └── scripts/regression.py
├── lfmc-knowledge-archive/
│   ├── SKILL.md
│   ├── references/evidence.md
│   └── scripts/check_archive.py
└── tests/test_workflows.py
```

| 技能 | 输入与关注点 | 知识入口 |
| --- | --- | --- |
| [lfmc-code-review](lfmc-code-review/SKILL.md) | 产品仓库和固定 diff，审查 AST、键分配、测试和反例 | [提取](../knowledge/decisions/extraction.md) · [只读替换](../knowledge/decisions/readonly-replacement.md) · [失败尝试](../knowledge/decisions/failed-attempts.md) |
| [lfmc-regression](lfmc-regression/SKILL.md) | 固定版本、样本和模式，分别验证旧键、样本和实机证据 | [测试映射](../knowledge/regression/history-to-tests.md) · [样本登记](../knowledge/samples/registry.json) · [兼容性](../knowledge/decisions/compatibility.md) |
| [lfmc-knowledge-archive](lfmc-knowledge-archive/SKILL.md) | 知识库提交、产品证据和允许路径，核查历史与文档结构 | [现行规格](../knowledge/current-spec/README.md) · [Bug 索引](../knowledge/bug-catalog/bug-index.md) · [历史完整性](../knowledge/history/integrity-report.md) |

使用时显式提供产品检出目录、知识库根目录和获准使用的样本根目录。单独安装一个技能时，参考文件中的知识链接以原仓库布局为准，按其中列出的相对 `knowledge/` 路径从指定知识库读取。三个脚本使用 Python 标准库，Git 供两个 Git 检查脚本使用。产品回归依赖产品要求的 Node.js 版本。脚本的 `--help` 列出参数，退出码 0、1、2 分别对应 PASS、FAIL、UNCOVERED。缺少必要 CLI 参数时 argparse 同样返回 2。

## 验证报告

```sh
for skill in skills/lfmc-*/; do skills-ref validate "$skill"; done
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/tests -v
git diff --check
```

三个技能通过开放规范仓库的 `skills-ref validate`。另外核对 43 条相对链接和 4 处脚本路径。脚本测试 8 项通过，覆盖路径越界、空白错误、未知提交、缺包、哈希不符、模式不匹配、旧值变动、键迁移、重复原文歧义、Markdown 链接和表格、Bug 编号及历史路径保护。

### 实际工作流程模拟

在固定产品提交 `4d1acf048980f0c91c1547b2839f88ec91b381bc` 独立复跑公开套件，结果为 323 通过、0 失败、19 项私人存档跳过。

1. **审查**以 LFMC PR #167 的 `a533d5d…c602b6a` 为范围，检查 `src/pipeline.js`、`src/script.js`、`test/run-tests.js` 的变更范围和空白，输出 PASS。对照现行规格、失败尝试和回归映射，定位了 `%键`、技术位置及延后 `uiCompared` 的专项断言。Git 检查结果只证明差异范围和空白。
2. **回归**以 PR #167 三种模式的留存产物复核。用产品的 `parseLang` 读取旧英文和中文输出，在每个资源归属下配对键，另外以独立作用域记录提取键值。同模式比较通过，三种模式的 lost／changed／reassigned／ambiguous 均为 0。核验五号化合物与基岩版重塑两个注册原包的大小和 SHA-256。此次回放使用留存产物，未重新转换私包。
3. **归档**以知识库 #7 的合并提交首父 `157c261` 和合并提交 `e908bde` 模拟文档审核。列明八个允许路径后得到 PASS。验证登记结构、Markdown 表格、链接、既有 Bug 编号和受保护的历史路径。

| 五号化合物回放模式 | 保留的比较记录 | 新增的比较记录 |
| --- | ---: | ---: |
| 首次转换 | 34,813 | 486 |
| 只回填中文 | 34,682 | 486 |
| 同时回填中英文 | 17,782 | 486 |

新增比较记录包含两个作用域中的同一批 243 个键，各记录一次提取结果和一次语言文件结果。脚本用例与回放计数分别来自执行的检测；输出范围见 [归档回归记录](../knowledge/regression/history-to-tests.md)。

## 限制与后续

- 私人真实样本本轮独立转换、Minecraft 实机和基岩版重塑 ASCII HUD 保持 UNCOVERED。样本身份校验和产物比较只覆盖对应环节。
- 比较工具使用作用域与精确原文识别迁移。相同原文的多键映射需要属性路径证据。键和原文同时变化时，需人工关联其身份。
- 文档检查覆盖常见行内相对链接、标题锚点、表格列、围栏和登记结构。外部链接、复杂 Markdown 和事实来源仍需人工核验。宿主自动触发及单独安装后的产品级工作流尚未测试。
- 后续可在形成稳定的样本专用转换入口后补产物生成适配，并在目标宿主进行正负触发评估。扩展前用实际调用确定需求。
