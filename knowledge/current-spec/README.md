# 当前实现观察

这里只写这次对照 `tianji-turn-addon` 源码或现有测试后仍然看得到的行为。历史对话里的说法，没有在下面出现，就不是现行规则。

产品源码不在这个仓库。路径相对于 `tianji-turn-addon` 在 2026-11-22 的 `main`（整理时工作区在 `f2c3165` 之后的本地树）。源码以后变了，以代码为准，并改这里。

| 现在的代码在做什么 | 位置 | 历史记录只作背景 |
| --- | --- | --- |
| 脚本分静态改写和运行时登记。登记不改写被比较的原字符串 | `src/script.js` 第 1–11、2552、832 行 | `decisions/readonly-replacement.md` |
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
