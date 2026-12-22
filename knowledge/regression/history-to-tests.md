# 历史问题到现有测试

- [当前正式基线（2026-11-23）](#2026-11-23-cv-归档基线) · `4d1acf0` · 323 通过、0 失败、19 项私人存档跳过。
- [上一阶段历史基线（2026-11-22）](#2026-11-22-历史基线) · `a60e933` · 287 通过、0 失败、19 项私人存档跳过。

这里不新增测试，也不改 `tianji-turn-addon` 的测试文件。下表只指出当前 `test/run-tests.js` 里已经能对上某次历史问题的检查。行号会随测试文件变动。

历史助手说的「80 项通过」「146 项通过」没有对应到现在的测试数量。那些数字只留在 `decisions/`。

| 历史问题 | 消息 | 当前测试里的检查 | 约在 |
| --- | --- | --- | --- |
| 帮助文本 trim 后对不上登记 | 59 | 传送石帮助文本那条源码夹具 | 第 171 行 |
| `%3$s` 和 `%s` 混用 | 61 | `fixMixedPlaceholders('使用 %3$s 需要 §9%s %s §f的知识')` | 第 183 行 |
| manifest 硬编码包名优先于 lang 的 `pack.name` | 353 | `manifest 写死的包名优先，lang 里原来的 pack.name 删掉` | 第 213 行 |
| 创造栏隐藏物品默认不提取 | 118 | `隐藏物品：默认不提取创造栏隐藏的物品 / 方块名…` | 第 298 行 |
| `%键` 引用不能写进 lang | 360 一类 | `含 %键 引用的消息不提取、保持原样` | 第 352 行 |
| 黑名单不能误删作者改过的值和包内实体 | 150 | `语言黑名单：模板残留条目从所有语言删除…` | 第 413 行 |
| `event entity` 和普通英文 | 87 | `命令：event entity … / runCommand 里原样执行的字符串不当作文本` | 第 538 行 |
| Boss 血条名可以变成翻译键 | 54、55 | `实体 boss 血条名 → 翻译键（游戏内实测有效）` | 第 148 行 |
| 旧版 say 再转换，说话人占用正文键 | 231 | `旧版转换的 say → tellraw 再次转换：发送者用 world.sender…` | 第 1578 行 |
| 书与笔和成书不同 | 66 | `书与笔（未签名）保持原样` | 第 1326 行 |
| `Resource_packs` 目录名 | 216 | `包文件夹名大小写不标准（Resource_packs）…` | 第 1520 行 |
| nameTag 改名要同步查找，不同步普通句子 | 256 | `脚本 nameTag 改名：其他文件里按名字找实体的地方同步…` | 第 1752 行 |
| 竖线数据记录和 HUD 竖线 | 268 | `Molang、竖线数据记录、按键枚举不提取…` | 第 1835 行 |
| 调试语句 | 137 之后的实现 | 注释 `调试输出不提取` 的那一组 | 第 483 行 |

这次没有在测试文件里找到与下面几条同名的检查。它们只在源码里对上了，不能写成已有回归：

- `getEquipmentSlot("Mainhand")`（消息 223）。跳过逻辑在 `src/script.js` 的 `TECH_CALLS`。
- Déesse UI 按模板而不是按整个包判断 `$text`（消息 79）。逻辑在 `src/json.js`。
- `function flamethrower` 那种长变量名（消息 294）。限制在 `src/script.js` 第 2462 行。

要补测试的话，另开产品仓库的分支。本文件不代替那个改动。

## 2026-11-22 历史基线

上一阶段的历史基线为 `a60e93369e43631f47e32b0aed450134a1e9eee6`。合成测试和真实样本测试不是同一套结果。

### 公开合成测试

`node test/run-tests.js`：287 通过，0 失败，私人存档跳过 19 项。新增或在这一基线上对上本轮修复的检查：

| 本轮问题 | 历史编号 | 合成测试 |
| --- | --- | --- |
| 相同英文、不同字典路径各自成键 | B-LANG-01 的后续 | 约第 1209 行起。同一条目各语言仍共用一键；重复处理不另开键 |
| 只回填带短记号的译文 | B-WORLD-02 的后续 | 约第 1918–1967 行。重复句子不丢键、不错位；`getEquipment("Mainhand")` 保持原文 |

### 真实样本

入口 `test/run-real-samples.js`。它不在公开 Tests 工作流里。PR #150 关闭且未合并；这个文件随 PR #152 进入 `main`。样本、哈希和五项结果只登记在 `knowledge/samples/registry.json`。

| 检查 | 基岩版重塑 1.0.6 |
| --- | --- |
| 多语言字典 | PASS，4744/4744 |
| event entity | PASS |
| 短变量 | PASS |
| 二次转换译文迁移 | PASS。preserved 417010，lost 0，changed 0，reassigned 0 |
| ASCII HUD | UNCOVERED |

退出码 2。没有 FAIL。UNCOVERED 不记成 PASS。原包 SHA-256 转换前后都是 `1dd39f1424881a94348805984818f5073acd23f45bdb83ec418bb29fdbfa4be9`。

## 2026-11-23 CV 归档基线

### 公开合成测试

`node test/run-tests.js` 在产品合并提交 `4d1acf048980f0c91c1547b2839f88ec91b381bc` 上为 **323 通过、0 失败、19 项私人存档跳过**。本次归档独立复跑该产品提交，另核验了 [main 的 Tests 状态](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45184904085) 和 [PR #167 的通过记录](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45179511928/job/137709380047)。后者的运行提交为 `c602b6a`，其文件树与合并提交一致。

从历史基线 `a60e933` 的 287 到本次的 323，共净增 36 个断言。#163–#167 对应其中 20 项，其余 16 项来自期间更早的 PR。表中另外记录一项被替换的百分号断言。测试名与行号固定在本次产品基线。

| 本轮问题 | 历史编号 | 合成测试 | 约在 |
| --- | --- | --- | --- |
| 新增 | [#154](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/154) | 沉浸式工作台：给玩家看的 Error 句子登记，throw 保持原文；开发者错误仍不登记 | [第 2288 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2288) |
| 新增 | [#154](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/154) | └ 聊天栏带颜色码的错误句能对上 | [第 2293 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2293) |
| 新增 | [#154](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/154) | └ 动作栏两段拼在一行时分别对上，物品名来自另一个文件 | [第 2294 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2294) |
| 新增 | [#154](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/154) | └ 短句式只吃序号，不把后面的句子留在原文里 | [第 2298 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2298) |
| 新增 | [#155](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/155) | 五号化合物：表单说明整句登记，短按钮名不吞后面的句子；§8 换成 §7 仍能对上 | [第 2384 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2384) |
| 新增 | [#155](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/155) | └ 动作栏名字、技能、[READY] 按段翻译；比较用的技能名不被改写 | [第 2391 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2391) |
| 新增 | [#155](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/155) | └ 目标句、人格按钮、升级说明的 Applies to 不再把说明留在原文里 | [第 2396 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2396) |
| 新增 | [#156](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/156) | 五号化合物：目标句不被句号句式吞掉，按钮和“未解锁”按整句对上 | [第 2471 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2471) |
| 新增 | [#156](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/156) | └ 单位、{x} 说明、罗马数字升级名不再留在原文里 | [第 2477 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2477) |
| 新增 | [#156](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/156) | └ 表单里插值后面的百分号不写进带参数的译文 | [第 2483 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2483) |
| 新增 | [#157](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/157) | 内部编号 _seconds / Push 不登记成句式；说明表键名 Pull、Push 能对上 | [第 2576 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2576) |
| 更新原断言 | [#158](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/158) | 百分号：插值后面的 % 留在参数里；句子里其余的 % 不再写成 %%；已转义的 %% 不翻倍 | [第 1042 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L1042) |
| 新增 | [#158](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/158) | 奖品说明去掉末尾的 · 300s 后能对上；奖励行里的 Luck 不再留在原文里 | [第 2531 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2531) |
| 新增 | [#159](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/159) | 续页 (continued)、% learned、授权按钮和按列折行的档案正文能对上 | [第 2626 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2626) |
| 新增 | [#160](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/160) | 学习监控保留换行，目标、档案折页、档案尾句和动作栏状态能对上 | [第 2697 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2697) |
| 新增 | [#161](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/161) | 只放回译文的大系列按序号认领，不会逐条扫完整串 | [第 1966 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L1966) |
| 新增 | [#162](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/162) | 长中文译文的大系列对齐不会逐格做词关联 | [第 1975 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L1975) |
| 新增 | [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) | CV-2：升级结构里的招式主题、Unlock 剥离与单词主题均被提取并在 Applies to 运行时翻译 | [第 2774 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2774) |
| 新增 | [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) | └ 反例：普通 Title: Description、同名普通函数、同 stat 后续项及含数字前缀不被额外拆分 | [第 2778 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2778) |
| 新增 | [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) | └ 键稳定性：已有 str 键与后续文件键不变，只放回译文时零错配 | [第 2815 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2815) |
| 新增 | [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) | └ 加载顺序无关：仅加载 masteryProfiles 时，跨文件复用的主题仍命中原键且无英文残留 | [第 2823 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2823) |
| 新增 | [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) | └ 仅有延后主题的脚本仍生成可登记的运行时 | [第 2829 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2829) |
| 新增 | [#164](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/164) | 运行时：短句缺少后缀时不回溯，带颜色和数字的拼接文字仍按段翻译 | [第 410 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L410) |
| 新增 | [#165](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/165) | CV-1：说明模板表中的首字母大写后缀键 Depth/Distance/Ticks/Rings/Rise 均被提取并在 cover() 运行时翻译 | [第 2915 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2915) |
| 新增 | [#165](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/165) | └ 反例：未参与替换的同占位符说明表、普通配置、全大写常量及无占位符键不被误提取 | [第 2919 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2919) |
| 新增 | [#165](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/165) | └ v100 跨版本回填：本次提取、只放回旧译文的新原文及旧译文均沿用既有键 | [第 2948 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2948) |
| 新增 | [#165](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/165) | └ 键分配：直接与流水线延后模式使用相同的 suffix 键，回填后保持一致 | [第 2954 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L2954) |
| 新增 | [#166](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/166) | CV-3B：ASCII 折叠的 → 奖励行优先命中整句译文，不被冒号拆分 lv 提前截胡 | [第 3005 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3005) |
| 新增 | [#166](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/166) | └ 反例：整句未登记的动态数值标签 Damage: 20、Radius: 5、Radius: 5 blocks 仍正确回退翻译 | [第 3016 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3016) |
| 新增 | [#166](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/166) | └ HUD：动态冒号标签之后登记的名称可折叠，颜色变化的完整状态行也优先整句 | [第 3034 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3034) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | CV-3A-1：经 .split(";")[0] 截取的目标短语被提取并在运行时完整翻译 | [第 3096 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3096) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | └ 反例：固定表键、不可达回退和取分号后半段不触发整表拆分 | [第 3100 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3100) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | └ v102 跨版本回填：旧键不变，新增短语使用独立 split 系列 | [第 3136 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3136) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | └ 带注释和括号的 \|\| 回退仍识别正确的外层绑定 | [第 3143 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3143) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | └ 反例：%键引用（含 %stats.total）不新增 split 键 | [第 3159 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3159) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | └ 反例：真实命令调用和内部比较排除，同名本地聊天函数保留 | [第 3193 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3193) |
| 新增 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | └ 反例：uiCompared 保护不被 deferredTopics 绕过（Status is already active 保持原文） | [第 3218 行](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/test/run-tests.js#L3218) |

### 真实样本

以下是 [PR #167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) 文件树 `c602b6a` 的留存回归记录。本次归档核对了现存产物、原包身份和计数。没有重新启动私人样本转换。

| 样本与方式 | 结果 | 证据 |
| --- | --- | --- |
| 五号化合物，完整原包首次转换 | 新增 243 个 `split` 键，17,370 个旧提取键保留。lost／changed／reassigned 均为 0 | 与固定 v102 `a533d5d` 的同模式产物比较 |
| 五号化合物，只回填中文 | 新增同一批 243 个键，lost／changed／reassigned 均为 0 | 与同模式 v102 比较。相对首次输出，v102 已有的 139 条英文值变化清单一致 |
| 五号化合物，同时回填中英文 | 新增同一批 243 个键，lost／changed／reassigned 均为 0 | 与同模式 v102 比较。相对首次输出，两种语言各缺失的 111 个相同键清单一致 |
| 基岩版重塑 1.0.6，`test/run-real-samples.js` | 字典 4,744／4,744、event entity、短变量、只回填译文均 PASS。回填保留 441,254 条，lost／changed／reassigned 均为 0 | 原包 SHA-256 前后一致，ASCII HUD 为 UNCOVERED，退出码 2 |

五号化合物对照采用从 v102 原文生成的带短记号合成译文。正式样本登记及基岩版重塑 2026-11-22 的历史验证见 [registry.json](../samples/registry.json)。私人回归独立复跑在本次归档范围内为 UNCOVERED。

### Minecraft 实机

归档稿与用户验收记录的覆盖范围见 [CV 专项追踪](../bug-catalog/bug-index.md#五号化合物-cv-专项追踪)。PR #167 的 Minecraft 实机为 UNCOVERED。公开套件或真实样本的 PASS 只覆盖各自执行的检查。


## 2026-11-29 增量归档

产品基线 `4c920506d96a514b7f6b8393bc29e1195b9a69ca`。固定行为对照基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。这次没有执行 `node test/run-tests.js`，也没有重跑真实样本。

### 测试治理

PR [#185](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/185) 已合并。15 项历史测试继续全部执行。分类和数量按该 PR 记录，这次没有改：

| 分类 | 数量 | 作用 |
| --- | --- | --- |
| Mandatory | 6 | 失败才决定历史回归套件强制退出 |
| Compatibility | 6 | 兼容性回归。失败仍报告，不单独决定强制退出 |
| Exploratory | 3 | 探索性验证。失败仍报告，不单独决定强制退出 |

PR 报告在 `a90ea23` 上：强制检查 385 项通过，另报 Compatibility 6 与 Exploratory 3 通过，合计仍是原先的 394 项。`--acceptance` 18/18。`test/achv-regressions.js` 56/56。隔离的 #169 R3 产物上，HR-007 与 HR-008 失败且退出码仍为 0，因为它们不是 Mandatory。这些是 PR 报告，`REPORTED`。这次归档没有重跑分级哨兵，CI 为 `UNCOVERED`。

### 永久复审回归

PR [#183](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/183) 只改测试。它把 #168、#182、#169 和 CV-3A-2 R9 的独立复现收成 15 项强制回归。PR 报告当时公开套件 338 通过、0 失败、19 项私人存档跳过，单跑 15/15。`--acceptance` 里 #168 的三项额外验收在当时的固定主线上预计不通过，直到 #184 合并。`REPORTED`。

### 各 PR 自己报告的公开套件

这些数字不能相减，也不能写成这次重跑的结果。

| PR | 该 PR 报告的公开结果 |
| --- | --- |
| #183 | 338 通过、0 失败、19 项跳过 |
| #184 | 394 通过、0 失败、19 项跳过 |
| #185 | 385 项强制检查通过，另报 9 项历史分级通过 |
| #186 | 397 项通过、0 失败 |
| #204 | 398 项通过、0 失败 |
| #206 | 399 项通过、0 失败，其中 390 项强制、9 项单列 |
| #207 | 391 通过、0 失败、19 项跳过 |
| #209 | 392 通过、0 失败 |
| #210 | 393 通过、0 失败 |
| #221 | 394 通过、0 失败、19 项私人存档跳过 |

最新一档只引用 #221 的 394。它不是这次归档的执行结果。

### 真实样本与实机

样本哈希和有没有重跑，见 [样本身份](../bug-catalog/samples.md#2026-11-29-样本身份)。Minecraft 实机、独立版 BTA6 2.5.10 未转换原件，以及 #221 三份商店包的仓库文件，都是 `UNCOVERED`。


## 2026-12-21 增量归档

产品基线 `0e814b779c8357622c6a36da37e68175ad4c37dd`。这次没有执行 `node test/run-tests.js`。

### 测试治理

`test/review-regression-tiers.json` 和 `test/review-tier-check.js` 在当前 `main` 上仍登记 Mandatory 6、Compatibility 6、Exploratory 3。`CONFIRMED`。三类都执行。只有 Mandatory 失败决定历史回归套件强制退出。Compatibility 和 Exploratory 失败仍报告。这个数量没有改。

后来的 PR 报告里出现「分级自检 15/15」和「验收 9+6+3」。15 与 6+6+3 的项数相同，但「验收 9+6+3」这串字没有出现在当前 `test/review-regressions.md` 里。它只作为 PR 报告保留，`REPORTED`。不把它改写成新的分级数量。

### CI 执行证据

[逐项运行记录](../current-spec/README.md#2026-12-21-正式产品基线)覆盖 146 个合并 PR。以每个 PR 最终 Head 筛选产品库 Tests 工作流的 pull_request 运行，逐项确认 head_sha 和成功状态。CI 状态为 `CONFIRMED`。未逐条重算日志里的用例数，正文中的计数仍为 `REPORTED`。

### 公开套件计数

PR #427 报告 **1,433 通过、0 失败、19 项私人存档跳过**。`REPORTED`。这不是这次归档重跑的结果。各 PR 自己报告的计数写在对应的 B-M 条目里。不同 PR 的计数口径不同，不能相减，也不能推断测试被删除。

### 真实样本与实机

样本哈希见 [2026-12-21 样本身份](../bug-catalog/samples.md#2026-12-21-样本身份)。七份 [Sample 附件](../bug-catalog/samples.md#sample-release-附件) 已下载并校验。早期缺失整包、此次未执行的转换、实机显示与实际交易仍为 `UNCOVERED`。
