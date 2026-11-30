# 当前实现观察

这里只写对照 `tianji-turn-addon` 源码或测试后仍然看得到的行为。历史对话里的说法，没有在下面出现，就不是现行规则。

当前正式产品基线为 `4c920506d96a514b7f6b8393bc29e1195b9a69ca`。详见[2026-11-29 正式产品基线](#2026-11-29-正式产品基线)。上一档正式记录 `4d1acf048980f0c91c1547b2839f88ec91b381bc` 保留在下面，公开测试 **323 通过、0 失败、19 项私人存档跳过** 只属于那一档。

## 2026-11-22 历史快照

产品源码不在这个仓库。上一阶段的产品基线是当时 `main` 的 `a60e93369e43631f47e32b0aed450134a1e9eee6`（2026-11-22，合并 PR #152 之后；PR #151 的合并提交是 `e59fd1e`）。更早整理时的阅读点是 `f2c3165`。下面没有标日期的行号来自那次阅读。标了 2026-11-22 的行号来自 `a60e933`。源码以后变了，以代码为准，并改这里。

公开合成测试和真实样本测试分开。合成测试是 `node test/run-tests.js`：该历史基线上 287 通过、0 失败，私人存档跳过 19 项。真实样本入口是 `test/run-real-samples.js`。基岩版重塑 1.0.6 的五项结果在 `knowledge/samples/registry.json`。入口退出码 2 只表示 ASCII HUD 未覆盖。未覆盖不是通过，也不是失败。

| 历史快照中的行为 | 位置 | 历史记录只作背景 |
| --- | --- | --- |
| 脚本分静态改写和运行时登记。登记不改写被比较的原字符串。2026-11-22 的字典路径和短记号认领都没有改这条 | `src/script.js` 第 1–11、2552、832 行 | `decisions/readonly-replacement.md`。六个装备槽位值仍是 B-FP-07 的只读登记，不是误提取 |
| 字典条目按文件和属性路径分配键。同一路径的各语言共用一把键。不同路径即使英文相同也分开。平行字段和普通句子仍用脚本级去重 | 2026-11-22，`src/script.js` 第 503、541、2424–2426 行。公开测试约第 1209 行 | `decisions/extraction.md`。PR #151，`e59fd1e` |
| 只回填译文时，多出来的记号不超过 4 个字符且不含英文字母或数字，就认回原键。人工译文留在原键 | 2026-11-22，`src/context.js` 第 43–55、89–90 行。公开测试约第 1918–1967 行 | `decisions/compatibility.md`。PR #152，`a60e933`。PR #150 未合并 |
| 运行时精确匹配失败后，按每行 trim 再匹配 | `src/script.js` 第 843–849 行。测试夹具约 `test/run-tests.js` 第 171 行 | 消息 59 |
| 命令识别含子命令、弱命令名和「表达式先换成 0」 | `src/commands.js` `looksLikeCommand`；`src/script.js` 约第 2730 行。测试约第 537–538 行 | 消息 16、87 |
| `runCommand` 变量名短于 4 或重复定义时，不把该变量当命令 | `src/script.js` 第 2455–2462 行 | 消息 294 的失败第一版 |
| JSON UI 按模板判断变量是否用在表达式里 | `src/json.js` 第 391–393、589 行 | 消息 79。消息 75 的推测不算 |
| `minecraft:boss.name` 写成 `entity.<id>.boss_name` | `src/json.js` 第 239–241 行。测试约第 148 行 | 消息 55。消息 2 的相反结论作废 |
| 多行默认不拆键。say/tell 默认 tellraw | `src/pipeline.js` 第 21–22 行 | 消息 44 |
| `%1$s` 与 `%s` 混用时补序号。有参数和无参数的 `%` 分开转义 | `src/util.js` 第 249–271 行。测试约第 183–184 行 | 消息 61、180 |
| 含 `%键名` 引用的脚本句子不提取 | `src/script.js` 第 2556 行。测试约第 347–352 行 | 消息 360 一类 |
| 竖线数据记录不提取，带空格的竖线 HUD 文字提取 | `src/util.js` 第 99–102 行。测试约第 1825–1835 行 | 消息 268 |
| 旧版 tellraw 再转换时，说话人用 `world.sender`，不占用正文键 | `src/commands.js` 第 170–176 行。测试约第 1573–1578 行 | 消息 231 |
| 字面量 nameTag 被手动改名后，同步比较、`getEntities({name})` 和 `@e[name=]`，不同步普通 `sendMessage` | 测试约第 1731–1752 行 | 消息 256 |
| 创造栏 `category: none` 或 `is_hidden_in_commands` 默认不提取 | `src/json.js` 第 524–528 行，`src/pipeline.js` 第 24 行。测试约第 281–302 行 | 消息 118 |
| 资源包 lang 优先。manifest 硬编码名字优先于 lang 里旧的 `pack.name`，上次转换写入的译文保留 | `src/pipeline.js` 第 187–188、1037–1050 行。测试约第 204–213 行 | 消息 353、354 |
| 模板残留语言条目默认可删 | `removeJunkLang: true`，`src/lang-blacklist.js`。测试约第 401–413 行 | 消息 150。条数以文件为准，不以历史的 181 为准 |

没有放进来的例子：消息 2 的测试次数、消息 59 对更新版 `setLore` API 的未知、消息 119 里「作者自写的隐藏物品名是否仍提取」的未决提问、消息 89 对 `or` 列表的限制。这些留在 `decisions/`。

## 2026-11-23 正式产品基线

这次归档的正式基线为 [`4d1acf048980f0c91c1547b2839f88ec91b381bc`](https://github.com/zanesu154-rgb/tianji-turn-addon/commit/4d1acf048980f0c91c1547b2839f88ec91b381bc)。归档时它是产品仓库 `main` 的 HEAD。上文保留 `a60e933` 和 `f2c3165` 的历史快照。仓库内版本为 `2026.11.23-102`，以该提交的 `index.html` 和中英文 CHANGELOG 为准。归档时 GitHub Tags 和 Releases 列表均为空。

| PR | 主题 | 状态 | 最终 Head | Merge commit | 公开 CI |
| --- | --- | --- | --- | --- | --- |
| [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) | CV-2 升级冒号主题 | 已合并 | `2850510d4f48fe2762300d2497ad5360000746f7` | `9615ba64b3fd93a08266d34214cdba5fffc3d7a7` | [1/1 通过](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45130700397/job/137545274768) |
| [#164](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/164) | 精通手册 Watchdog | 已合并 | `40b7b79deab9ae445c4cb66fa258f24068c42e11` | `5f144d7c91b7daa809f63104c013ab29e7436b47` | [1/1 通过](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45140092951/job/137575647048) |
| [#165](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/165) | CV-1 说明模板后缀 | 已合并 | `7bc8cafbdea78596c989ef666607d2832cb54940` | `f2cb086a665ce6b9bccd9a5b4defa1f6d5785bde` | [1/1 通过](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45143972670/job/137588575177) |
| [#166](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/166) | CV-3B 折叠整句优先级 | 已合并 | `812699c63d11a9cd70bf23e6b637d46883362eaf` | `a533d5d7295bcf4b4d2de82103e50cf4c4bf215e` | [1/1 通过](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45151124736/job/137612481036) |
| [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) | CV-3A-1 分号前缀和登记保护 | 已合并 | `c602b6abc7496e955ab8d4836e456affb1f6bbb5` | `4d1acf048980f0c91c1547b2839f88ec91b381bc` | [1/1 通过](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/45179511928/job/137709380047) |

| 新增行为 | 固定源码位置 |
| --- | --- |
| CV-2 从包含 `stat`、`label` 和 `value/event/target` 的升级配置结构登记冒号主题。延后分配时复用已有脚本键，并向当前脚本补登记 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/script.js#L3138) · [pipeline.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/pipeline.js#L545) |
| 精通手册的分段匹配按前缀找候选，按字面片段顺序匹配，只翻译选中片段的参数 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/script.js#L1150) |
| CV-1 从实际参与占位符替换的说明表提取首字母大写的后缀键，使用独立 `suffix` 系列 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/script.js#L3473) |
| CV-3B 将 ASCII 折叠整句查表放在冒号拆分之前，动态名称登记后使折叠索引失效 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/script.js#L1073) · [名称登记](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/script.js#L1503) |
| CV-3A-1 按词法作用域识别 `const` 文本表的动态索引和 `.split(";")[0]`，以独立 `split` 系列登记。保留技术用途、键引用和 UI 比较保护 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/script.js#L3505) · [pipeline.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4d1acf048980f0c91c1547b2839f88ec91b381bc/src/pipeline.js#L554) |

基线公开测试为 **323 通过、0 失败、19 项私人存档跳过**。三类验证的来源和覆盖范围见 [回归记录](../regression/history-to-tests.md#2026-11-23-cv-归档基线) 与 [CV 专项追踪](../bug-catalog/bug-index.md#五号化合物-cv-专项追踪)。


## 2026-11-29 正式产品基线

这次归档的正式基线为 [`4c920506d96a514b7f6b8393bc29e1195b9a69ca`](https://github.com/zanesu154-rgb/tianji-turn-addon/commit/4c920506d96a514b7f6b8393bc29e1195b9a69ca)。2026-11-29 核对时，它是产品仓库 `zanesu154-rgb/tianji-turn-addon` 的 `main`。上一档 `4d1acf048980f0c91c1547b2839f88ec91b381bc` 仍是它的祖先。固定行为对照基线是 [`8aa0324d63b4f747d08d00510a66d74deec51ed3`](https://github.com/zanesu154-rgb/tianji-turn-addon/commit/8aa0324d63b4f747d08d00510a66d74deec51ed3)，即 PR #185 的合并提交。各修复 PR 用它对照旧行为。知识库上一档文档基线是 PR #7 的 `e908bde`，其后 PR #8 合并提交是 `470e46b5da42de7fe47598737e1b42694f632f30`。这次归档之前，知识库 `main` 为 `23b3c51bd7ff97021a9566a48cba644c6ae7d21c`，中间只有样包上传，没有新的产品记录。

这次没有重跑公开套件，也没有重跑真实样本转换。PR #221 报告的 **394 通过、0 失败、19 项私人存档跳过** 只记为该 PR 的报告，证据等级 `REPORTED`。#183 报告 338，#184 报告 394，#206 报告 399，前后口径不同。不能从这些数字推断测试被删除。各 PR 的 CI 这次没有重查，记 `UNCOVERED`。合并状态和提交 SHA 来自产品仓库，记 `CONFIRMED`。

| PR | Issue | 主题 | 状态 | 最终 Head | Merge commit |
| --- | --- | --- | --- | --- | --- |
| [#183](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/183) | 无产品缺陷 | 15 项永久复审回归，只改测试 | 已合并 | `08574091e0b9d7f64f6c00e31a48abefc9316546` | `1d7fae5566474ad497b41f1313dea72356faddb9` |
| [#184](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/184) | [#168](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/168) 已关闭 | ACHV 路由标记与可译正文分离 | 已合并 | `16ddba456706ea43662713799a190a6db920c40c` | `a90ea23afd7cb11a5b2f5268dda11a47908060c2` |
| [#185](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/185) | 无产品缺陷 | 历史回归分级 | 已合并 | `5f6046c776d36332a65a8732c6718c0869927bc7` | `8aa0324d63b4f747d08d00510a66d74deec51ed3` |
| [#186](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/186) | [#169](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/169) 已关闭 | 只读 Observable 的安全转换 | 已合并 | `f690a8f2e75a44a081a9b136b74d6e22569716df` | `eb94f85ec1fe2d9c66d2f6d543e290ddf5665f66` |
| [#204](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/204) | [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188) 已关闭 | 条件表达式前缀不再截断出语法错误 | 已合并 | `ee90b47df586b5d5a2dae5cfbbdfaaeac2a39f5b` | `4c5710703376514570bcacf7ddb27fa77bbc0019` |
| [#206](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/206) | [#196](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/196) 已关闭 | 真实玩家聊天和备用副标题 | 已合并 | `ccc2221313f4a0d0a875f8ac5f002c7a95b38d00` | `7700c047ddbdc048b4f894971f2355ce6cc463c5` |
| [#207](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/207) | [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199) 仍开放 | 三个已确认模板的占位符 | 已合并，Issue 未关闭 | `8dfc2a6232ed6a10fecd613b0717ca419f4ebe85` | `c3bb7b05f0a8b525d4f0201170d4d93aa90844b3` |
| [#209](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/209) | [#208](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/208) 已关闭 | HUD 主标题按行保留换行 | 已合并 | `9fccad457d62d7c8f81ec9c267ad085df20ed074` | `5ea0f8f9def95de8b595cc7779a8cb1e21d12849` |
| [#210](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/210) | [#202](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/202) 已关闭 | 士兵表单保留 RawMessage | 已合并 | `1e3a58ebeccb4ec8231b68a11bdc190e076871b4` | `a33c17cb9f3301b9961b31a5dae1c40bf3bfa291` |
| [#221](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/221) | [#200](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/200) 已关闭 | 商店名称按商品身份映射 | 已合并 | `c802e7384cb16fa59b1612909197478f8dc35864` | `4c920506d96a514b7f6b8393bc29e1195b9a69ca` |

[#182](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/182) 已关闭且没有合并。ACHV 的合并修复是 #184。

源码位置对照的是 `4c92050`，这次只读核对，没有改产品仓库。行为细节、样本回放和测试计数来自各 PR 正文，等级是 `REPORTED`。

| 行为 | 在 `4c92050` 上看到的位置 |
| --- | --- |
| ACHV 标记留在译文外。只有资源包路由标记是 `ACHV`，且接收者能确认是原生 `ActionFormData` 时才拆 | [context.js `allocMarked`](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/context.js#L259) · [pipeline.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/pipeline.js#L258) · [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/script.js#L3125) |
| 历史回归分 Mandatory、Compatibility、Exploratory。三类都执行，只有 Mandatory 失败决定强制退出 | PR #185。数量是 6、6、3。这次没有改这组数量 |
| 已确认只读、并且流入标题、标签、按钮或页眉的 Observable 才改成 `ObservableUIRawMessage` | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/script.js#L4423) |
| 拼接前缀保留完整表达式节点，不用会丢掉外层括号的源码切片 | [script.js `flattenConcat`](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/script.js#L169) |
| 工资、当前职业、HUD 日期三个模板 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/script.js#L1051) |
| HUD `renderPanel` 主标题按行保留换行 | [script.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/script.js#L1077) |
| 士兵菜单代理保留 RawMessage | [script.js `openSoldierMenu`](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/script.js#L1111) |
| 商店购买名使用 `.lfmc_shop_name`，价格和分隔符不并进商品名 | [pipeline.js](https://github.com/zanesu154-rgb/tianji-turn-addon/blob/4c920506d96a514b7f6b8393bc29e1195b9a69ca/src/pipeline.js#L966) |

单条现象、剩余开放范围和样本哈希见 [增量缺陷](../bug-catalog/bug-index.md#2026-11-29-已合并修复) 与 [回归记录](../regression/history-to-tests.md#2026-11-29-增量归档)。
