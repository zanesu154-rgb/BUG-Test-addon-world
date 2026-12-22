# 历史 Bug 总表

每条都分开写：当时发生了什么、样包、修过没有、用户有没有验证、当前源码里有没有对应实现。

「当前源码」指整理时看到的 `tianji-turn-addon`，约在 `f2c3165`（合并 PR #144 之后）的本地树。那次只读对照，没有改产品代码。现有测试指 `test/run-tests.js` 里已经存在的断言，不是这次新写的。源码里有逻辑记 `source_has_logic`，测试里有断言记 `test_covers`，两件事分开写。

上一阶段的历史产品基线（2026-11-22）是 `a60e93369e43631f47e32b0aed450134a1e9eee6`。下面各条里标了这个日期的段落，才是对照这次合并结果补上的。更早的「当前」段落仍是 `f2c3165` 那次阅读，没有改写成新的行号。历史编号不重新编排。当前基线见[现行规格](../current-spec/README.md#2026-11-23-正式产品基线)。

## 误提取

### B-FP-01 方块命令被当成文本

- 现象：`fill`、`setblock` 里的方块状态被提出来。
- 材料：用户消息 15 粘贴了体内世界的命令，不是完整附加包。消息 16 第 8352 行是助手在确认这个判断：`fill`、`setblock` 不该登记成文本。`historical_assistant_claim`。用户原话在消息 15，没有把「判断对了」写成用户的句子。
- 否决：一开始按关键词硬过滤，消息 138 第 62644 行改口为尽量按命令结构判断。
- 当前：`src/commands.js` 的 `looksLikeCommand` 仍在。`source_has_logic`。`event entity` 的断言属于 B-FP-02，这次没有把 `fill` / `setblock` 单独对到一条测试。没有 `test_covers`。

### B-FP-02 `event entity` 被提取

- 现象：基岩版重塑转换结果里有 `event entity @s`。
- 材料：消息 86 第 38956 行用户粘贴该句。`user_confirmed_symptom`。包是消息 80 上传的基岩版重塑，这句本身没有再写包名。
- 修复：消息 87 第 39021 行起补子命令表，PR #31。助手说重新转换后没有命令字符串。`historical_fix_claim`。用户没有复述游戏内结果。没有 `user_confirmed_fix`。
- 2026-11-22：基岩版重塑 1.0.6 正式回归的 event entity 检查为 PASS，34 处调用保留。这是 `test/run-real-samples.js` 的回归证据，不是用户在游戏里复述的 `user_confirmed_fix`。
- 当前：`SUBCOMMANDS` 仍在 `src/commands.js`。`source_has_logic`。测试约第 537–538 行。`test_covers`。

### B-FP-03 直接装备 API 参数被提取

- 现象：lang 里有 `script.block_trigger.str=Mainhand`。用户消息 222 第 124539–124540 行问这是不是错误提取。`user_confirmed_symptom`。这句没有写样包名。当时的材料是消息 216 的范例地图，样包归属不是这句原话里的 `user_confirmed_sample`。
- 这条只指直接写在 `getEquipment`、`getEquipmentSlot`、`setEquipment` 参数里的字符串。
- 修复：消息 223 第 124649–124651 行，PR #88。助手说参数是栏位名，脚本那一行没有被改。第 124656 行说这类调用的参数不再提取。`historical_fix_claim`。用户没有复述修复后的结果。没有 `user_confirmed_fix`。
- 当前：`src/script.js` 第 54–55 行把这三个调用放进 `TECH_CALLS`，第 2517–2522 行把它们的直接参数当成技术位置。`source_has_logic`。`test/run-tests.js` 里没有名为 Mainhand 的断言。没有 `test_covers`。
- 第 124656 行还说「Mainhand、Offhand 之类以后都不会再出现」。这句话比直接参数更宽。不在这三个调用参数里的槽位值见 B-FP-07，不得按这句当成必须删除的错误键。同一条消息里的 `function` 命令见 B-FP-08。短变量误伤在 B-FP-05，不属于本条。

### B-FP-04 管道数据和 Molang

- 现象：五号化合物一次提出 2288 条不该翻的内容。
- 材料：消息 267 上传 `5号化合物模组.mcaddon`。消息 268 第 154557 行助手报这个数字，PR #105。数字是 `historical_fix_claim`。消息 392 第 223517 行用户把「正则和判断式」归到这个包。`user_confirmed_sample`。
- 当前：`src/util.js` 约第 96–102 行跳过管道分隔数据。`source_has_logic`。测试约第 1825–1835 行。`test_covers`。用户没有写「游戏里已经正常」。没有 `user_confirmed_fix`。

### B-FP-05 函数声明被当成字符串

- 现象：`script.flamethrower.str=function flamethrower`。
- 材料：消息 293 第 175630 行出现 `function flamethrower`，第 175641 行文件名是 `flamethrower.js`。`user_confirmed_symptom`。包名用户在消息 392 第 223527 行说不记得。样包归属 `unresolved`。这和 B-FP-08 的命令列表不是同一件事。
- 修复：消息 294，PR #114。`historical_fix_claim`。
- 失败：同一条消息第 175698 行，第一版把过短的变量名也当成命令，基岩版重塑里 4 条正常文字被误伤，随后收成「至少 4 个字符且只声明一次」。`historical_fix_claim`。
- 当前：收紧后的规则在 `src/script.js` 第 2455–2462 行。`source_has_logic`。整理 `f2c3165` 时没有名为 flamethrower 的测试。没有把当时的 `test_covers` 补写回去。
- 2026-11-22：基线 `a60e933` 的公开测试含 `function flamethrower` 与短变量句子的断言。基岩版重塑正式回归的短变量检查为 PASS。这不把消息 294 的助手声明升级成用户确认，也不改变样包归属仍是 `unresolved`。

### B-FP-06 `%%` 被转义两次

- 现象：百分号在 lang 里变成过多的百分号。
- 材料：消息 180 第 93044 行助手承认「之前工具确实处理错了」，PR #71。`historical_fix_claim`。上下文被叙述成 RPG 相关条目，包的边界仍是助手叙述。`historical_assistant_claim`。
- 这条是普通百分号被转义两次。占位符序号混用是 B-LANG-02。已有 `%键` 被写进 lang 之后变成 `%%` 是 B-LANG-05。不要并成一条。
- 当前：`pctArgs`、`pctPlain` 在 `src/util.js` 第 270–271 行。`source_has_logic`。测试约第 948–952 行。`test_covers`。`fixMixedPlaceholders` 属于 B-LANG-02，不是本条。

### B-FP-07 六个装备槽位值的只读登记（非确认缺陷，保护性记录）

- 六个值是 Mainhand、Offhand、Head、Chest、Legs、Feet。消息 223 第 124656 行只写出 Mainhand 和 Offhand。`src/script.js` 第 54 行的注释写到 Head 后省略。
- 直接出现在 B-FP-03 那三个调用参数里的字符串会跳过。出现在别的位置时，单个首字母大写的词仍能通过 `looksLikeText` 的 strict 规则（`src/util.js` 第 136 行），再由 `registerExact`（`src/script.js` 第 2552 行起）登记。脚本里的原文保留，显示时再查。这是只读登记。
- 没有针对这六个大写枚举值的完整回归测试。没有 `test_covers`。约第 1838 行的测试是小写 `head` / `chest` 拼进显示文字，不是这六个枚举值。公开测试保留 `getEquipment("Mainhand")` 原文，确认的是直接装备参数不被改写。
- 档案里没有用户要求删除或保留这六个键。第 124656 行「以后都不会再出现」只覆盖直接 API 参数，不能用来否定其他位置的登记。
- 2026-11-22 证据等级：
  - 机制行为已确认。六个值在非直接装备 API 参数的位置，可以由通用扫描登记为只读映射；原始脚本字面量不因此被改写。`source_has_logic`。
  - 兼容性风险已确认。直接删除这些登记，可能使其他附加包里通过运行时显示路径展示槽位名的文本失去翻译能力。
  - 跨样本必要性尚未验证。没有逐个确认其他附加包实际使用了这些显示路径。
- 因此 B-FP-07 是保护性兼容记录，不是已经确认的产品缺陷。设计意图没有被用户原话确认，证据等级仍不是 `user_confirmed_fix`。现阶段保留现有行为，不要求删除登记。以后若出现实际误提取或兼容问题，按具体样包和游戏内证据单独判断。PR #151、#152 都没有改这条。

### B-FP-08 命令列表里的函数名

- 现象：`"command": ["function ants_spawner1"]` 这类函数命令被提取。
- 证据只在消息 223 第 124653–124658 行。`historical_fix_claim`。用户消息 222 问的是 Mainhand，没有提到函数名。没有 `user_confirmed_symptom`。
- 和 B-FP-05 不同。B-FP-05 的原文是字符串 `function flamethrower`。
- 当前：`src/commands.js` 第 237–238 行把 `function ants_spawner1` 这种路径认成命令。`source_has_logic`。这次没有找到同名测试。没有 `test_covers`。

## 漏提取

### B-MISS-01 脚本选择器漏掉传送石帮助

- 现象：`waystone` 帮助文本没进 lang，缩进被吃掉。
- 材料：消息 58 第 26974 行 `Dlcraft_translation.zip`。
- 修复：消息 59 第 27166 行，PR #21。同一条消息里助手对较新的 `setLore` API 表示不确定，这项保持 `unresolved`。
- 当前：测试约第 171 行覆盖去缩进。`test_covers`。这次没有另写一条源码行号。

### B-MISS-02 三元、拼接和 `or` 列表

- 现象：技能树里职业名、`Tanker or Demolitionist` 仍是英文。
- 材料：消息 88、90 的 YTAUN。用户用截图指出仍是英文。`user_confirmed_symptom`。样包是这两次上传的文件。
- 过程：消息 89 第 39778、39798 行助手先说职业名是只读、不是漏翻。消息 95 承认 `or` 连接当时说做不到，随后 PR #35 又说修好了。被否决的是「一律当只读」。
- 当前：`knowledge/current-spec/README.md` 明确把 `or` 列表排除在已复核范围外。不要把 PR #35 的声明当成当前行为。

### B-MISS-03 自定义 UI 表达式

- 现象：`$text` 整包规则太粗，漏掉或误伤界面文字。
- 材料：消息 72 的 JSON，消息 76 第 33430 行 `_déesse_common.json`，消息 78 的 mcpack。
- 推测：消息 75 第 33372 行助手标明原因是推测。
- 修复：消息 79 第 33772 行说规则太粗。第 33786 行改成「按模板分别判断」，并说多提取的 75 条只在工具里核对过。第 33797 行请用户进游戏看。
- 验证：消息 80 第 35033 行用户说「这个问题解决了，显示正常」。`user_confirmed_fix`。
- 当前：`src/json.js` 约第 391–393、465、589 行按模板检查。`source_has_logic`。没有名为 Déesse 的测试。没有 `test_covers`。

### B-MISS-04 战利品表成书

- 现象：`set_book_contents` 的书页没提取。
- 材料：消息 232 用户贴出战利品表。`user_confirmed_symptom`。消息 281 才上传遗落之旅。消息 392 第 223526 行把书页归到遗落之旅。`user_confirmed_sample`。消息 232 的片段和消息 281 的包是否同一份，档案没有文件级对照。`unresolved`。
- 修复：消息 233 第 129989 行，PR #92。
- 当前：测试约第 1326 行有成书相关断言，不是这条战利品表原文。

### B-MISS-05 只有标点，以及下划线显示名

- 现象：单独问号不提取；`Spawnpoint_Save` 这类动作栏不提取。
- 材料：消息 336、338 讨论标点和 `Spawnpoint_Save`。用户消息 392 第 223518 行把它们归到 Night of restlessness。`user_confirmed_sample`。原始两条消息没有写出这个地图名。样包同一性 `unresolved`。
- 修复：消息 337 PR #129，消息 339 PR #130。
- 当前：没有按这个地图名写的测试。

### B-MISS-06 ASCII 图形 HUD

- 现象：纯 ASCII 的界面文字提不出来。
- 材料：消息 139 第 62773 行用户点名 PalCraft 的 `animation-data`。消息 145 说有文字提取了但没映射上。消息 146 第 69950–69951 行助手引用 `Palbox`、`FIND A WILD PAL`，并说这种 HUD 会截成 ASCII，提取了也用不上。消息 147 的文件名是 `scripts.zip`。消息 148 第 70767–70777 行 PR #57：认出来之后不再提取，改列进无法本地化。
- 归类：消息 392 第 223520 行用户写「ASCII不能被提取的是帕鲁工艺」。`user_confirmed_sample`。这和消息 148 的结果一致，和消息 146「提取了也用不上」不是同一句话。文件名没有写成帕鲁工艺。

## JSON UI 与脚本命令

### B-UI-01 整段 UI 被替换后界面坏掉

- 现象：项目初期，JSON UI 的 rawtext 被整段换成翻译键，界面异常。
- 材料：消息 1 的工具源码包，不是外部样包。消息 2 第 388–404 行是助手的设计说明，其中第 404 行曾说 Boss 不支持翻译，后来被用户测试推翻，见 B-BOSS-01。
- 当前：`src/json.js` 仍按字段改写，不整文件替换。`source_has_logic`。这次没有单独的整文件替换测试。没有 `test_covers`。

### B-UI-02 `hud.js` 被破坏

- 现象：转换后自定义 HUD 脚本坏了。
- 材料：消息 362 第 207163 行用户写「hud.js … 用工具转换后被破坏了」。`user_confirmed_symptom`。同一条上传的是 `RPG.zip`。消息 364 第 207813 行「刚发错了，配套的是这个」，标题是 `符文工艺.zip`（第 207823 行）。`user_confirmed_sample`。消息 392 第 223519 行再次指定符文工艺。`user_confirmed_sample`。没有 `user_confirmed_fix`。
- 修复：消息 365，PR #137。`historical_fix_claim`。用户在消息 392 之前没有写「游戏里 HUD 已恢复」。没有 `user_confirmed_fix`。
- 当前：这次没有在源码里按 `hud.js` 文件名复核。标 `unresolved` 对当前是否仍覆盖。

### B-CMD-01 say 改成 tellraw，以及说话人键被正文占用

- 现象：用户要 `titleraw`。助手把默认改成 `tellraw`，并说还没做游戏内转换。后来旧存档再转换时，说话人的键被正文占用。
- 材料：消息 43 第 22273 行用户要求改成 `titleraw`。消息 44 第 22289–22293 行助手建议默认用 `tellraw`，因为 `titleraw` 会改到屏幕中央。第 22397 行 PR #15，并写明还没进游戏。第 22287 行是另一件事：用户确认 `\n` 能换行后，多行拆键改成默认关闭。
- 复发：消息 230 第 128834 行，旧存档再转换时说话人变成正文。消息 231 第 128913 行解释直接转原始存档会用 `world.sender`；第 128915 行 PR #91 只修「旧版已经转过、再用新版转一次」。样包没有单独的长期名字。
- 验证：消息 44 和第 22397 行都写了还没进游戏。消息 231 的修复是 `historical_fix_claim`。没有 `user_confirmed_fix`。
- 当前：`src/pipeline.js` 默认 `sayMode: tellraw`，`splitNewlines: false`。`src/world/world.js` 约第 736 行同样默认。`source_has_logic`。测试约第 1573–1578 行覆盖 `world.sender`。`test_covers` 只覆盖说话人键，不覆盖「用户接受 titleraw 被换成 tellraw」。

## 世界存档

### B-WORLD-01 测试世界里的告示牌、NPC、成书

- 材料：消息 31 `测试世界.mctemplate`。这是工具自己的夹具，后来 PR #9、#10、#11、#14 都从它长出来。
- 用户验证：消息 48、50 有「使用正常」一类短句，指的是当时页面流程，不是某一个外部地图。

### B-WORLD-02 二次转换覆盖旧译文

- 现象：再转一次，原来的翻译资源包被重写，译文变回原文。
- 材料：消息 108–113，PR #44。消息 224–225 用范例地图模拟三种放法，第 126220 行助手说 5929 条没丢，并写明没进游戏。`historical_fix_claim`。没有 `user_confirmed_fix`。
- 复发：消息 231 的说话人键是同一条「旧包再转一次」链上的另一个坑，见 B-CMD-01。
- 当前：`src/pipeline.js` 约第 1037–1050 行保留已有译文，硬编码的 manifest 名称优先于旧的 `pack.name`。`source_has_logic`。测试约第 1506–1520、204–213 行。`test_covers`。
- 2026-11-22 后续，同一编号，不另编：只回填译文时，短记号让旧键认领失败，译文错位或被删。根因和认领规则见 `knowledge/decisions/compatibility.md`。PR [#152](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/152) 已合并，提交 `a60e93369e43631f47e32b0aed450134a1e9eee6`。没有放宽原有断言。基岩版重塑正式回归的二次转换是 PASS：preserved 417010，lost 0，changed 0，reassigned 0。这是回归入口的结果，不把消息 225 的 5929 条模拟改写成用户进游戏确认。

### B-WORLD-03 破碎之径：房间没生成，以及 summon 同步

两条证据范围不同，不要合成「用户确认 summon 已修好」。

- 用户看到的现象：消息 314 第 186996 行。前三关之后第四关应该是后室，能看到盔甲架，房间没有正常生成。命令方块大约在 -10014 253 12。`user_confirmed_symptom`。文件名在第 187007 行。`user_confirmed_sample` 对这份 `破碎之径.mcworld`。用户这句话没有写 summon。
- 助手给出的机制：消息 315 第 187124–187129 行。房间靠盔甲架接力；`@e[name="房间"]` 已同步，8 条 `summon armor_stand room` 没有同步，新盔甲架仍叫 `room`。第 187133 行 PR #123。`historical_fix_claim`。第 187124 行助手还说「这张图也修好了」，那是修复声明，不是用户的话。
- 用户后来的验证：消息 316 第 188731 行「地图修好了」。`user_confirmed_fix` 对着第 186996 行的现象，也就是房间能生成。它没有复述 summon 规则。
- 事后归类：消息 392 第 223522 行把这个包写成 summon。`user_confirmed_sample` 对「破碎之径对应 summon 这个说法」。它不是一次新的游戏内复测记录。第 223521 行说破碎之径和后室不是同一个。
- 当前：`src/commands.js` 的 `renameSelectorNames` 处理 summon 名字。`source_has_logic`。测试约第 1641–1649 行用了 `summon armor_stand room` 和「房间」。`test_covers` 覆盖这条改名规则，不覆盖「破碎之径今天再转一次仍能生成第四关」。

### B-WORLD-04 重复包、无效包、`name=`

- 现象：存档里同内容多份、登记了但没启用、`name=` 和 nameTag 不同步。
- 材料：消息 216 `范例地图.zip` 之后 PR #82、#85、#86、#87。消息 256 第 143359 行 PR #99 处理常见 `nameTag` 写法。
- 归类：消息 392 第 223523 行把「同步 name= 和重复/无效包删除」归到后室。范例地图和后室文件夹是否同一份，`unresolved`。
- 当前：测试约第 1731–1752 行有 nameTag 同步。`test_covers`。这次没有另写 name= 删除逻辑的源码行号。没有把删除重复包记成 `source_has_logic`。

### B-WORLD-05 计分板

- 现象：计分板目标名不该进 lang；后来又有 ID 和 `tag=` 的区分。
- 材料：消息 299–300，第 179503 行 PR #117 默认隐藏。消息 346–347 第 197703 行再区分。没有稳定的样包文件名。
- 当前：这次没有按计分板用例重跑测试。

### B-WORLD-06 转换直接失败

| 编号 | 地图 | 消息 | 现象 | 修复声明 | 用户验证 |
| --- | --- | --- | --- | --- | --- |
| B-WORLD-06a | GetOut v7.0 | 324，第 190343 行报错，第 190353 行文件名 | `t is not a function`。`user_confirmed_symptom`，文件名是 `user_confirmed_sample` | 消息 325 PR #126。第 190409 行助手说用这张地图跑过。`historical_fix_claim` | 消息 326 第 190937 行「嗯，正常了」。`user_confirmed_fix` |
| B-WORLD-06b | 阈限 | 340，第 195245 行 | 读了 null | 消息 341 PR #131 | 档案里没看到用户复述「这张地图已经能转」 |

## lang、键和占位符

### B-LANG-01 一个函数里塞了多国语言

- 现象：基岩版重塑用字典一次性返回多国文本，工具不认识。
- 材料：消息 80 的包。消息 81 第 35198 行 PR #28。`historical_fix_claim`。
- 更早：Verity 的 `s`/`v` 在消息 19–28，PR #8 修的是上一版改坏的键，不是同一套字典。不要并成一个 Bug。
- 2026-11-22 后续，同一编号，不另编：字典已经被识别之后，相同英文、不同属性路径仍被并进一把键，后写的译文丢失。PR [#151](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/151) 已合并，提交 `e59fd1e49add3ee3a5f6aacf9858e717a9fc7d63`。规则见 `knowledge/decisions/extraction.md`。基岩版重塑正式回归的多语言字典是 PASS，4744/4744。原先 485 组没有共用正确的键，修复后缺失 0。`Normal` 分成两把键：atlas 一侧是 `Обычный` / `普通`，performance 一侧是 `Обычная` / `正常`。这不把消息 81 的历史声明改写成用户确认。

### B-LANG-02 占位符序号混用

- 现象：消息 60 第 29789 行用户看到「使用%3需要末影4」。`user_confirmed_symptom`。
- 原因和修复：消息 61 第 29859 行，助手解释成同一句里 `%1$s` 被改成了 `%s`，带序号的 `%3$s` 不再被替换，PR #22。`historical_fix_claim`。包是前面的 Dlcraft，这句没有再写包名。
- 当前：`fixMixedPlaceholders` 在 `src/util.js` 第 249–262 行。`source_has_logic`。测试约第 183–189 行。`test_covers`。
- 已有 `%键` 被提取是 B-LANG-05。普通百分号被转义两次是 B-FP-06。不要写回本条。

### B-LANG-05 已有 `%键` 被提取后变成 `%%`

- 现象：消息 360 第 204283 行，用户说脚本里大量误提取，看起来是双百分号。`user_confirmed_symptom`。文件名是 `scripts.zip`，不是 `符文工艺.zip`。
- 诊断：消息 361 第 204485 行，助手引用的代码里有 `item.runecraft`。第 204490–204496 行解释 `%键名` 被提取后，lang 里写成 `%%`。PR #136。`historical_fix_claim`。runecraft 这个包名来自助手引用，不是用户文件名。
- 样包：消息 392 第 223519 行把符文工艺归到 HUD，见 B-UI-02。那句没有归 `%键`。本条没有 `user_confirmed_sample`。
- 当前：`registerExact` 在 `src/script.js` 第 2556 行遇到键引用就返回。`source_has_logic`。测试第 347–352 行使用 `item.runecraft` 和 `%stats.total`，并检查结果里没有 `%%`。`test_covers`。
- 这里的 `%%` 是键引用被写进 lang 的结果。B-FP-06 是另一类百分号转义。

### B-LANG-03 `pack.name` 和资源包 lang

- 现象：行为包名称、资源包名称和旧译文抢同一个键。
- 材料：消息 352 第 200053–200055 行，用户描述行为包里的 `pack.name`、语言文件放错包、以及 manifest 硬编码。第 200053 行先说「这个修好了」，指的是上一件事。
- 纠正：消息 354 第 201961 行，用户改口：问题一其实是问题三，作者在行为包里写了两个 `pack.name`。以这句为准。`user_confirmed_symptom`。
- 助手规则：消息 353 第 200191 行「一律以资源包的 lang 为准」。`historical_fix_claim`。
- 当前：`src/pipeline.js` 约第 187–188、1037–1050 行。`source_has_logic`。测试约第 204–213 行。`test_covers`。

### B-LANG-04 带重音的键

- 材料：消息 73 PR #26。样包是当时正在转的界面包，和 Déesse 的 `_déesse` 键同一段时间。
- 当前：`src/util.js` 约第 62 行。`source_has_logic`。这次没有对应测试。没有 `test_covers`。

## 运行时显示和兼容

### B-BOSS-01 Boss 血条

- 否决：消息 2 第 404 行助手说不支持翻译键。这是推测。
- 材料：消息 52 `ancient_terror.json`。消息 54 用户说游戏里能显示测试血条。`user_confirmed_symptom`。这是在验证游戏能显示翻译键，还不是对 PR #19 的 `user_confirmed_fix`。
- 修复：消息 55 第 25770 行 PR #19。第 25772 行写出键 `entity.<实体ID>.boss_name`。`historical_fix_claim`。
- 当前：`src/json.js` 约第 239–241 行。`source_has_logic`。测试约第 148 行。`test_covers`。

### B-RT-01 隐藏物品

- 现象：作者命名的物品在「隐藏物品」选项下被跳过，或相反。
- 材料：消息 118 Myths and Magic，第 54283 行起。消息 119 第 54423 行 PR #47，助手把第 3 点留给用户进游戏确认。消息 171 附近还有睡莲一类例子，和基岩版重塑的讨论叠在一起。
- 当前：`src/json.js` 约第 524–528 行，默认 `includeHiddenItems` 为 false（`pipeline.js` 第 21–29 行）。`source_has_logic`。测试约第 281–302 行。`test_covers` 覆盖已有的隐藏物品断言。作者具名隐藏物品是否仍提取，`knowledge/current-spec/README.md` 标为未复核。那一部分没有 `test_covers`。

### B-RT-02 槽位名称

- 材料：消息 269 `高级附魔台.mcaddon`。消息 270、272 修手持物和附魔对照，PR #106、#107。`historical_fix_claim`。消息 392 第 223525 行用户归类为槽位名称映射。`user_confirmed_sample`。这和 B-FP-03、B-FP-07 的装备槽位枚举不是同一条。
- 当前：没有按「高级附魔台」字符串写的测试。

### B-RT-03 自定义 NPC

- 材料：只有消息 392 第 223524 行把 Universe-467 和自定义 NPC 连在一起。更早 PR #46（消息 117）修的是另一段漏提取，助手没有写出 Universe-467。不要把 PR #46 算成这个包的已证实修复。`unresolved` 对修复编号。

### B-RT-04 沉浸式工作台

- 材料：消息 382、384。
- 过程：助手先说不是工具造成的，消息 385 第 222031 行收回，说对比原版后确认是转换造成的，PR #144。
- 验证：下一条消息 386 转到私有仓库，没有用户复述游戏内结果。`unresolved`。
- 当前：PR #144 已在产品仓库 main 的提交说明里。这次没有重放那个附加包。

### B-RT-05 远古饰品 manifest

- 材料：消息 358。消息 359 第 202787 行：行为包 manifest 多一个 `}`，整个行为包被跳过。PR #135。`historical_fix_claim`。没有 `user_confirmed_fix`。
- 用户随后又上传 UI zip（消息 366），问题不止 manifest 这一条。不要把后面的 Lore、槽位都算进 manifest 这一条。

## 五号化合物 CV 专项追踪

以下条目沿用归档稿的 CV 编号。既有 B-* 历史编号见上文。

| 编号 | 现象 | 产品状态 | 公开测试 | 真实样本 | Minecraft 实机 |
| --- | --- | --- | --- | --- | --- |
| CV-2 | `Applies to:` 冒号主题漏译 | [#163](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/163) 已合并 | CI PASS | PR 记录含五号化合物转换对照 | 归档稿汇总称已抽查。#163 单独验收记录 UNCOVERED |
| CV-2 配套 | 打开精通手册触发 Watchdog | [#164](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/164) 已合并 | CI PASS | PR 记录含原包运行时回放 | 用户确认 #164 游戏内测试通过 |
| CV-1 | `Depth` 等说明表后缀漏译 | [#165](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/165) 已合并 | CI PASS | PR 记录含五号化合物三模式对照 | 用户确认局部验收完成 |
| CV-3B | ASCII 奖励整句被冒号拆分 | [#166](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/166) 已合并 | CI PASS | PR 记录含五号化合物语言文件逐字节对照 | 用户确认游戏内审核通过 |
| CV-3A-1 | 分号截断目标漏译，以及键引用、技术用途和 UI 保护 | [#167](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/167) 已合并 | CI PASS，323／0／19 | 五号化合物三模式与基岩版重塑结果见回归记录，后者 ASCII HUD 为 UNCOVERED | UNCOVERED，资料未记录执行 |
| CV-3A-2 | `- Goal:` 双句号 | 归档稿列为待处理 | UNCOVERED | UNCOVERED | 归档稿转述截图，独立核验 UNCOVERED |
| CV-4 | Learning Monitor 布局错乱及颜色重置切块吞行 | 归档稿列为待处理 | UNCOVERED | UNCOVERED | 归档稿转述截图，独立核验 UNCOVERED |
| CV-5 | 62 列折行后的匹配失败 | 归档稿列为待处理 | UNCOVERED | UNCOVERED | 归档稿转述截图，独立核验 UNCOVERED |
| CV-6 | 多行 `- Reward:` 的颜色重置切块匹配优先级 | 归档稿列为待处理 | UNCOVERED | UNCOVERED | 归档稿转述截图，独立核验 UNCOVERED |
| CV-1 补充 | 内联分支产生的 `Directions: 1` | 归档稿列为待处理 | UNCOVERED | UNCOVERED | 归档稿转述截图，独立核验 UNCOVERED |
| CV-2 模板变体 | Laser Eyes 的动态 range／damage 主题 | 归档稿列为待处理 | UNCOVERED | UNCOVERED | 归档稿转述截图，独立核验 UNCOVERED |

归档稿转述用户于 2026-11-23 随机抽查时没有发现 CV 系列以外的新问题。这个结论限于稿件描述的抽查路径。截图及抽查范围的独立核验为 UNCOVERED。

[回归证据](../regression/history-to-tests.md#2026-11-23-cv-归档基线) · [提交台账](../current-spec/README.md#2026-11-23-正式产品基线)


## 2026-11-29 已合并修复

以下编号是这一档新增的。旧的 B-* 和 CV 编号没有改。证据等级见目录说明。源码位置对照产品 `4c920506d96a514b7f6b8393bc29e1195b9a69ca`，记 `CONFIRMED`。PR 里的回放、语言差异和测试计数这次没有重跑，记 `REPORTED`。Minecraft 实机一律 `UNCOVERED`。

### B-ACHV-01 咒术回战成就标题里的 ACHV 路由标记

- PR [#184](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/184)，Issue [#168](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/168) 已关闭。调查 Issue [#181](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/181) 已关闭。PR [#182](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/182) 已关闭且没有合并。
- 现象：资源包用 `#title_text - 'ACHV'` 识别成就表单。`gui.title("ACHV§l Progress")` 被整段提取后，译文可能改掉或丢掉 `ACHV`。
- 根因：路由标记和可见标题写在同一个字符串里。
- 修复：确认接收者是原生 `ActionFormData` 时，输出把 `ACHV`、后面的格式码和可见正文拆开。lang 里只留可见正文。旧键只有能确认归属时才迁移。整段文字若还被标题以外的位置使用，或者可见正文和普通标题抢同一把旧键，就保持整段并警告。IDCARD、TITLE、ACHT、CHEAT 不动。
- 范围：带 `ACHV` 路由标记的成就表单标题。不是所有大写前缀。
- 回归：PR 报告 `test/achv-regressions.js` 56/56，公开套件 394 通过、0 失败、19 项私人存档跳过，`--acceptance` 18/18。`REPORTED`。
- 样本：咒术回战原包 SHA-256 `474f39ee85bdf71a50858d9a1e8c67c192bfeb2e44780ac7a2721213b0efda9e`。PR 报告 fresh、仅中文、双语以及五轮回填只改 `script.phone_and_shop.title` 和两行脚本。旧译文是模拟的。这次归档重新计算了仓库内该文件的哈希，没有重跑转换。
- 未覆盖：Minecraft 实机的路由、首显和刷新。真实用户语言包。动态拼接或带首尾格式码的源标题。无法证明接收者的调用。`UNCOVERED`。

### B-ORE-01 载具工坊只读 Observable 的类型

- PR [#186](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/186)，Issue [#169](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/169) 已关闭。
- 现象：灯光设置等 Ore UI 只读文本仍显示英文。
- 根因：只读 `ObservableString` 进了标题、标签、按钮或页眉，运行时类型仍是字符串，已有译文用不上。
- 修复：只在导入和词法绑定能确认是 `CustomForm`，并且值确认只读、流入上述显示位置时，才改成 `ObservableUIRawMessage`。可写输入、逻辑枚举、比较值和无法确认的接收者保持原类型。
- 范围：已确认的只读显示 Observable。不是所有 Observable，也不是普通字符串表单入口。
- 回归：PR 报告公开套件 397 项通过、0 失败，Mandatory 6/6、Compatibility 6/6、Exploratory 3/3。`REPORTED`。
- 样本：载具工坊 1.0.0，SHA-256 `4c2e480aa8ed5d7e47a8c84ed65ad7024925dceeae81c21328dc455a6fc981ad`。PR 报告只改 `Build Your Vehicle BP/scripts/rc_bv/main.js`。该文件不在这次核对的知识库树里，字节数未登记。
- 未覆盖：Minecraft 实机首显和刷新。历史半汉化包。方法值、间接接收者和动态构造选项仍保守回退。`UNCOVERED`。

### B-JS-01 条件表达式前缀被截出多余括号

- PR [#204](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/204)，Issue [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188) 已关闭。
- 现象：BTA6 转换后的队伍按钮生成多余右括号，`ball/items.js` 约第 944 列 85 无法解析。
- 根因：`flattenConcat` 用操作数的源码区间截取动态前缀。条件表达式的节点范围不含外层括号，跨操作数截取时会把右括号夹进去。
- 修复：前缀保留完整的加法 AST 节点，按完整表达式范围生成动态参数。前缀仍整体求值。
- 范围：第一个字符串前面有多个操作数的拼接。PR 同时记录独立包 2.5.10 的一份已转换历史产物有同一处语法错误。
- 回归：PR 报告公开套件 398 项通过、0 失败。新增用例在固定基线 `8aa0324` 上复现语法错误，在候选上通过。`REPORTED`。
- 样本：PR 所称原始世界内嵌 BP/RP 的摘要是 `5c95a9d1ee2b60c4539aa66032bdb8f62ed19359d3f8d0a20b6656063487a4f1`。这次归档对仓库文件 `WORLD/BTA6/WORLD_BTA6.mcworld` 重新计算，得到同一摘要，包内 manifest 为 2.7.0。没有把该世界再拆出单独的 BP/RP 压缩包后另算哈希。
- 未覆盖：未经转换的独立版 2.5.10 原件，以及候选对那份原件的完整转换。Minecraft 实机的模块加载、按钮显示和删除。`UNCOVERED`。

### B-CHAT-01 模拟玩家 sendMessage 跳过真实聊天

- PR [#206](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/206)，Issue [#196](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/196) 已关闭。
- 现象：开局通知、每日奖励、手机提示和偷车任务副标题仍是原文。
- 根因：世界生成脚本声明了模拟玩家的 `sendMessage`。LFMC 把这个方法名当成全包冲突，真实玩家的聊天也被跳过。备用标题的箭头函数原样转发选项，直接写在调用里的选项对象才会被处理。
- 修复：有原生 server 导入且发生这类冲突时，在输出处核验原生 `Player` 后再映射字符串。已确定的方括号前缀留成独立文本。已确认的备用路径上，直传普通选项的 `subtitle` 走既有映射。自定义接收者、已构造的 RawMessage 和作者钩子保持原路径。
- 范围：上述已确认的聊天和备用副标题。不处理 #199 的行内模板，也不处理 #202 的作者 RawMessage 展平。
- 回归：PR 报告公开套件 399 项通过、0 失败，其中 390 项强制检查和 9 项单列历史检查。这个 399 与后来 PR 报告的 394 不是同一口径。`REPORTED`。
- 样本：同上，摘要 `5c95a9d1ee2b60c4539aa66032bdb8f62ed19359d3f8d0a20b6656063487a4f1` 的 BTA6 2.7.0 世界文件。PR 报告 fresh、双语和仅中文的目标入口输出已有语言键。
- 未覆盖：Minecraft 实机。BTA6 2.5.10 未转换原包。`UNCOVERED`。

### B-TPL-01 BTA6 三个已确认模板的占位符

- PR [#207](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/207) 已合并。Issue [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199) 仍是 `OPEN`，不能把整张 Issue 写成已修复。
- 现象：工资、当前职业和 HUD 日期在作者的 `t()` 替换 `{0}` 之后，对不上只登记了带花括号的字符串。
- 根因：显示时的成品字符串和登记时的模板不是同一串。
- 修复：只复用 `job.salary`、`job.current`、`hud.day` 这三个已核实节点。输出时把对应语言值里的 `{0}` 规范成 `%1$s`。职业参数只有字典属性和键归属都能确认时才带嵌套翻译键。出租车职业允许由较晚的 `role.taxi_driver` 复用 `job.taxi` 先取得的键。
- 已修复范围：薪资数字、原包五种职业、原有时钟行格式下的这三个模板。
- 仍开放：声望、拆钞、每日奖励 `streak`、护送动作栏、上岗和受雇提示、Wanted、市民对话、鸣笛。这些留在 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)。
- 回归：PR 报告公开套件 391 通过、0 失败、19 项跳过，Mandatory 6/6、Compatibility 6/6、Exploratory 3/3。`REPORTED`。
- 样本：同上，`5c95a9d1ee2b60c4539aa66032bdb8f62ed19359d3f8d0a20b6656063487a4f1`。PR 报告中文回填后工资、当前职业和日期命中原键。
- 未覆盖：Minecraft 实机。独立版 2.5.10 原包。已经生成、没有这些模板登记的旧脚本。`UNCOVERED`。

### B-HUD-01 BTA6 HUD 主标题被收成一行

- PR [#209](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/209)，Issue [#208](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/208) 已关闭。
- 现象：五行 HUD 主标题在运行时变成两行，换行被换成空格。
- 根因：`panelText()` 先拼出多行，`renderPanel()` 再交给 `setTitle()`。通用 `lookup()` 会把多行恢复成连续文字。
- 修复：只识别 `scripts/bta/hud.js` 里 `renderPanel()` 把 `panelText(p)` 或 `PANEL` 传给 `p.onScreenDisplay.setTitle()` 的主标题。带 `§r§r§r` 的多行标题按行映射并保留换行。小地图副标题、显示选项和普通说明折行沿用原代码。
- 范围：这条 HUD 主标题。PR 报告默认 HUD 从 2 行回到 5 行，含债务时为 6 行。
- 回归：PR 报告公开套件 392 通过、0 失败。`REPORTED`。
- 样本：同上，`5c95a9d1ee2b60c4539aa66032bdb8f62ed19359d3f8d0a20b6656063487a4f1`。
- 未覆盖：Minecraft 实机上的五行、债务第六行和小地图开关。`UNCOVERED`。

### B-FORM-01 士兵表单代理把 RawMessage 展平成裸键

- PR [#210](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/210)，Issue [#202](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/202) 已关闭。
- 现象：士兵菜单标题变成 `script.warfare.str_37` 这类裸键，正文和 Close 仍是作者原文。
- 根因：LFMC 先生成 RawMessage，作者的 `R()` 只认识 STR/EXT，再把 translate 展平。正文和 Close 又在外层映射之后被代理求值成普通字符串。
- 修复：保留作者的 `R()` 和代理分发。只为已核实的士兵 ActionForm 传入结构化解析。用作者原文绑定已有键。没有适用译文时回退作者选定语言。五个参数模板在输出时把旧 `%N` 规范成 `%N$s`，回填认识两种写法。普通表单、聊天和 HUD 钩子不在这次范围。
- 范围：已核实的士兵 ActionForm。
- 回归：PR 报告公开套件 393 通过、0 失败，Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，独立 acceptance 18/18。`REPORTED`。
- 样本：同上，`5c95a9d1ee2b60c4539aa66032bdb8f62ed19359d3f8d0a20b6656063487a4f1`。PR 写明 BTA6 原包使用 Script API 2.6.0，游戏语言属性从 2.8.0 起才可用。
- 未覆盖：Minecraft 实机，以及 2.6.0 客户端在没有输出 locale 时的原生语言包回退。`UNCOVERED`。

### B-SHOP-01 商店购买按钮把商品名和价格拼成一整串

- PR [#221](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/221)，Issue [#200](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/200) 已关闭。合并提交就是当前基线 `4c920506d96a514b7f6b8393bc29e1195b9a69ca`。
- 现象：`openShop()` 先把商品名和动态价格拼成整枚按钮，对不上历史语言键里的独立商品名。
- 根因：显示字符串比已登记的商品名多了价格和分隔符。
- 修复：只在购买按钮的两个 icon 分支，把名称作为 RawMessage 的独立翻译节点，价格和分隔符留在纯文本节点。按商品 ID 和作者实际返回的原文选择名称节点。`.lfmc_shop_name` 是从既有键派生的显示值。未登记的自定义物品可使用已确认的资源包键，原版物品使用游戏原生键。跨商品同文和未知商品保留作者输出。
- 范围：这两个购买按钮分支。不改商品 ID、定价、颜色、图标、选择索引和购买参数。
- 回归：PR 报告公开套件 394 通过、0 失败、19 项私人存档跳过，Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，acceptance 18/18。这是该 PR 的报告，不是这次归档重跑的结果。`REPORTED`。
- 样本：PR #221 单独记录三份摘要，不能并进上面的 `5c95a9d1`。原包 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。更正双语样本 `79ff4bcf420591a181702dec6f45f61199791d42f36876b62e1c733a0c695520`。仅中文样本 `00388f73035f7a7ae3c8ae066838abd5fb3f60824b23602533064dd36d5023de`。这三份没有出现在这次核对的知识库文件树里，字节数未登记。
- 未覆盖：Minecraft 实机渲染和交易。2.7.0 以外的版本。英西中以外的客户端语言。已经转换、仍使用旧购买按钮的世界按原跳过规则处理。`UNCOVERED`。

[开放问题](unresolved.md#2026-11-29-仍开放的问题) · [样本](samples.md#2026-11-29-样本身份) · [回归](../regression/history-to-tests.md#2026-11-29-增量归档)


## 2026-12-21 已合并修复

按产品 PR 号检索。每条记录的 Head、合并提交及对应 Tests 运行均已核对。直接修复表示该 PR 针对的具体范围，集中单可能仍开放。关联追踪只表示正文提及。状态以 2026-12-21 为准。

技术说明及验证摘自产品 PR，均为 `REPORTED`。引用中的编号指产品仓库。未说明的根因及本次未执行的实机验证均为 `UNCOVERED`。运行链接与执行 SHA 见[基线表](../current-spec/README.md#2026-12-21-正式产品基线)。

### B-M-232 Localize the BTA6 daily reward notification (199)

- [产品 PR #232](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/232) · Head `0a52019a87483be1bad015a4c1d4290ad47d9f3b` · 合并 `24846f1c3e849fcb6eddd1d6496e654d5daab233`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> BTA6 每日奖励先把金额和连领天数组装成字符串。现有聊天映射只命中「每日奖励」短词，留下 `streak`／`racha` 原文。此次只适配 `dailyReward()` 的成功领取通知，按作者英西词典节点复用已登记的 `script.i18n.str_558`／`script.i18n.str_1480`。金额和连领天数分别进入 RawMessage 参数，保留原 `[BTA]` 前缀、颜色及发送前的玩家有效性检查。无法确认调用、键或参数时保留原通知。两条已登记键的 `{0}`、`{1}` 可随历史回填转为 `%1$s`、`%2$s`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `4c920506d96a514b7f6b8393bc29e1195b9a69ca`，Issue 固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> BTA6 原世界 BP/RP 2.7.0，原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。使用更正双语与仅中文历史附件。真实转包覆盖 fresh、双语、仅中文及两种导出语言文件各连续两轮原字节回填，7 组均为 100/100 个 JS 模块通过 Acorn。
>
> 真实生成脚本的 Node 回放中，首领 `每日奖励：$50（连续第 1 天）。`，次日 `每日奖励：$100（连续第 2 天）。`。重复领取、断签重置、连领上限 `7` 以及 `$350` 发放实参与 main 一致。Fresh 保留作者所选英／西原文。
>
> 七组对比 main，既有语言键与顺序相同，语言内容差分限上述两条键在各语言文件的占位符。已核对非目标脚本及产物，世界资源包生成 UUID 的两份元数据从字节比较中排除。
>
> 新公开回归验证旧格式、混合占位符、回填后的键与值、重复领取、非原生接收者和未满足适配条件的回退。公开套件 395 通过、0 失败，跳过 19 项私人测试。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，独立验收 18/18。分级登记和 `git diff --check` 通过。
>
> **UNCOVERED**：Minecraft 基岩客户端实机显示、其它 BTA6 版本及回放范围外的语言组合。等待独立审核。

</details>

### B-M-233 Localize BTA6 reputation changes by faction identity (199)

- [产品 PR #233](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/233) · Head `c2b82c2f99828a33c14d94bc5b4a8b0c428e17f4` · 合并 `553dd12cc4c0cef8dba5a8004dcbe52bf86dce8b`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 只适配 BTA6 `addRep()` 的 `rep.up`／`rep.down` 通知。按作者语言和升降分支复用英语 `script.i18n.str_354/355`、西语 `script.i18n.str_1279/1280`，仅对这四条旧键写出双参数占位符。保留 `[BTA]` 前缀和升降色码，阵营名称与原有符号增量分别传入。
>
> 名称键来自原词典的 `fac.<id>` 或同 ID 的 `GANG_NAMES[id]` 声明。三个帮派沿用原键。警察阵营保留作者的 `Police`／`Policía`。未知阵营、未确认模板和不适用输入沿用原通知。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `24846f1c3e849fcb6eddd1d6496e654d5daab233`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> 真实 BTA6 2.7.0 用审定的原世界、更正双语和仅中文附件。原世界 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。Fresh、双语、仅中文及两种历史各两轮原字节回填全部通过，每组 100/100 个 JS 模块通过 Acorn。英西作者语言分别回放。
>
> 双语和仅中文中，帮派实例显示 `毒蛇帮 声望：-8`，平民显示 `平民 声望：+6`，警察使用作者名称。 `98 + 6` 保存 `100` 且显示 `+6`。`-20 - 8` 保存 `-28` 并添加敌对标签，回升到 `-22` 时清除。静默、小额、零值、未知阵营的输出与主线基线一致。声望写入、标签和通知次数也与固定行为基线一致。
>
> 七组与主线对照，既有语言键、顺序、城市名称及 `daily.got` 回放一致。语言行差分限四个目标键的占位符，生成脚本差分限 `bta/factions.js`。另两份世界资源包的随机 UUID 元数据排除在字节比较之外。
>
> 新增公开回归覆盖四条旧键、同 ID 名称、警察同文隔离、静默和阈值。 `node test/run-tests.js` 396 通过、0 失败，19 项私人测试跳过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，独立验收 18/18。分级登记与 `git diff --check` 通过。
>
> **UNCOVERED**：Minecraft 基岩实机显示、其它版本及回放范围之外的客户端语言。等待独立审核。

</details>

### B-M-234 Localize BTA6 hiring notices by job identity (199)

- [产品 PR #234](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/234) · Head `38e310a276f46378d15900aed118626daa9111b4` · 合并 `294860ac8e7e161c80ef95eb03a6da00d50c712a`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 只适配 `bta/jobs.js` 的 `jobsMenu()` 成功录用通知。使用表单实际选中的职业 ID，复用英西 `job.hired` 旧键 `script.i18n.str_565` 和 `script.i18n.str_1487`。仅这两条模板支持 `{0}`／`%1$s` 回填。保留 `[BTA]` 前缀、绿色格式和业务调用顺序。
>
> 名称使用现有 `job.<id>` 键归属。职业已确认而名称键无法确认时，以作者原文作为参数。职业或模板身份不明时沿用原通知。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `553dd12cc4c0cef8dba5a8004dcbe52bf86dce8b`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> BTA6 2.7.0 原世界 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。Fresh、更正双语、仅中文及两种历史各两轮原字节回填，7 组各 100/100 个生成 JS 模块通过 Acorn。
>
> 共 231 次录用相关场景回放，覆盖英语、西语和默认英语。Fresh 显示作者原文。两种历史模式的出租车通过 `str_573`／`str_1495` 显示「出租车司机」。双语英语警察显示「警员」，仅中文英语保留 `Police officer`，西语保留 `Policía`。城市 `Policía` 仍显示「警察局」。
>
> 五种职业的写入、通知与声音顺序、警用装备、通缉拒绝、取消、返回、辞职和下一任务与基线一致。装备和任务启动通过记录调用的替身验证。工资、当前职业、HUD 日期、每日奖励和声望回放与同模式 main 一致。
>
> 七组对比 main，生成脚本差异限 `bta/jobs.js`，既有语言键和顺序一致。语言文本差异限两条目标模板的占位符。除世界翻译包随机 UUID 的两份元数据外，其余非目标产物一致。
>
> 公开套件 397 通过、0 失败，19 私人用例跳过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，独立验收 18/18。分级登记和 `git diff --check` 通过。
>
> **UNCOVERED**：Minecraft 基岩版实机聊天及业务表现。等待独立审核。

</details>

### B-M-235 199 本地化 BTA6 钱包拆钞按钮

- [产品 PR #235](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/235) · Head `4299a127f819ac7859094c978652ccdcf9d90e64` · 合并 `39e5083b2b2731a5e141947316fe6e40a512b9c5`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 只适配 BTA6 2.7.0 `walletMenu()` 的四个拆钞按钮。使用作者实际语言对应的旧模板键 `script.i18n.str_507`／`str_1429`，以 RawMessage 传入钞票名称。仅对这两条目标模板兼容 `{0}` 与 `%1$s`。
>
> 名称由实际 `DENOMS` 物品 ID 绑定 `NAMES`，复用 `str_2108–2111` 的历史译文。每个已验证 ID 最多一条钱包显示派生键。目标语言缺译时使用作者实际名称，遇到已有独立同名键时保留该键。
>
> 新增公开回归，覆盖实际形状的表单循环、四种金额、作者语言与客户端语言回退、键冲突、双语及仅中文两轮原字节回填。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `294860ac8e7e161c80ef95eb03a6da00d50c712a`。固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> Fresh、双语、仅中文及两种历史模式各两轮原字节回填均通过。七组各有 100/100 个生成 JS 模块可解析。Fresh 保留 `Break one $1,000 bundle` 和 `Separar un Fajo de $1,000`。两种历史模式和回填轮次下，英西作者设置均显示「拆开一张 $1,000 钞票捆」。
>
> 252 次生成脚本 Node 回放，与开发基线同模式产物和固定基线的 36 次双语回放对照。四种面额、按钮顺序、同栈扣减、库存不足、缺钞、整合、返回和取消均保持原有行为。发放调用保持 `store: true`。
>
> 对照同模式 main，生成脚本仅 `bta/bank.js` 有差异。既有语言键和值及顺序一致，差异限于两条模板的占位符和每个 ID 至多一条的钱包显示派生键。
>
> 公开套件 398 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3。加上三项额外强制验收，共 18/18。分级登记与 `git diff --check` 通过。
>
> **UNCOVERED**
>
> Minecraft 基岩版实机按钮及库存交易，样本外 BTA6 版本，回放范围外的客户端语言，以及 19 项私人存档用例。Node 回放使用库存、发放及整合替身。等待 Codex B 独立复审。

</details>

### B-M-236 199 本地化 BTA6 值班动作栏

- [产品 PR #236](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/236) · Head `1441247b11974b6c6e7205d8171eb535a6944138` · 合并 `13815a5039181ac30495ef39f2488f150541a249`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修复范围**
>
> 只处理 BTA6 2.7.0 的 `job.on_duty`。作者 `t()` 会先插入职业名，整句随后进入动作栏。候选复用 `script.i18n.str_568`、`str_1490` 两条旧模板，以及由实际 `job.<id>` 词典节点确认的职业译文键。
>
> 值班 provider 保留原显示字符串供选择、去重和清屏判断。选中的值班行到原生 `setActionBar` 边界才转成 RawMessage。未选中、重复、未知职业时沿用原有行为。颜色、通知、任务、GPS 和外部动作栏的排序及换行保留。缺少可确认的职业键时使用作者名称。
>
> 仅为两条模板兼容 `{0}`／`%1$s`，保留原键和历史译文。新增永久回归，覆盖原 provider 和 HUD 入口、同文城市身份、通知混排、两条更高优先级 provider、重复行、执行任务、未知职业和无职业。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `39e5083b2b2731a5e141947316fe6e40a512b9c5`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原世界 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 七组真实转换，包括 Fresh、双语、仅中文和两种历史回填各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。
>
> 315 次实际生成脚本 Node 回放，与同模式 main 及固定基线的 45 次双语回放对照。原始 `barText`、显示调用次数与职业／任务状态一致。Fresh 保留英西作者原文。两种历史模式下英西出租车均显示「值班中：出租车司机」。双语英语警察显示「警员」，仅中文英语警察回退 `Police officer`，西语警察始终回退 `Policía`。
>
> 排除世界导出随机 UUID 后，差分仅涉及生成的 `bta/jobs.js`、`bta/hud.js` 及两条模板占位符。既有键、顺序和其他输出字节与同模式 main 一致。
>
> 公开套件 399 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含三项额外强制验收共 18/18。分级登记和 `git diff --check` 通过。
>
> **UNCOVERED**
>
> Minecraft 基岩版实机的动作栏排版与时序、2.7.0 外版本、回放范围外客户端语言和 19 项私人存档回归。等待 Codex B 独立复审。

</details>

### B-M-237 199 本地化 BTA6 升星通知

- [产品 PR #237](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/237) · Head `2845c9c8494e0caaf5eec5d3f915cb301ab231e9` · 合并 `b6605b2c809020c6b6c91aac2e8a64557a5a67bc`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **实现**
>
> 仅适配 BTA6 2.7.0 `setWanted()` 的升星分支。星号作为参数复用 `script.i18n.str_336` 和 `script.i18n.str_1261`，占位符兼容限于这两条模板。原因按原 `crime.<reason>` 字段与已有键的归属核对，保留灰色括号和空格。无原因省略后缀，未知或无法确认归属时保留作者返回值。
>
> HUD 仅在接受通知时保存显示载荷。被拦截的通知不进入显示路径，同优先级替换清掉旧载荷，到期后继续沿用原清屏逻辑。`barText()` 的字符串和定时行为保留，原生 `setActionBar` 可同时输出升星和值班两条译文。
>
> 新增公开专项，覆盖真实调用形状、两条模板、原因键及同文回退、通知优先级和到期、替换清除和值班/GPS/外部动作栏混排。变更位于 `src/script.js`、`src/pipeline.js`、`test/bta-wanted-up-regressions.js`、`test/run-tests.js`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `13815a5039181ac30495ef39f2488f150541a249`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原世界 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> Fresh、双语、仅中文，以及两种历史模式各两轮原字节回填共七组，每组 100/100 个 JS 模块可解析。252 次候选 Node 回放与同模式 main 及 36 次固定基线双语回放对照。两种历史模式的实际载荷保留原半角括号和色码，例如 `§c★★ 通缉 §7(持械抢劫)`。三种已验证原因均复用旧键。仅中文输入无法确认的其他原因保留作者名称。
>
> 同优先级替换、通知拦截、四秒到期、升星时的星级、标签、统计、音效和事件调用保持基线行为。清除通缉仍用现有译文。与 GPS、值班及外部动作栏组合时保留顺序和换行。
>
> 排除导出随机 UUID 后，差分限于生成的 `bta/wanted.js`、`bta/hud.js` 和两条模板的占位符格式。语言文件的原有键名、顺序、其他译文及其他字节一致。
>
> 公开套件 400 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含三项额外强制验收共 18/18。分级登记及 `git diff --check` 通过。
>
> **UNCOVERED**
>
> Minecraft 基岩版实机动作栏显示与时序、其他 BTA6 版本、回放范围外客户端语言与 19 项私人存档回归。等待 Codex B 独立复审。

</details>

### B-M-238 201 按地点身份本地化 BTA6 银行和警局名称

- [产品 PR #238](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/238) · Head `07c547cdeb5680119a54239b66cb24db547034de` · 合并 `b8422fe73ffbf53b910ddb73e14e06f87c8b4108`
- 直接修复 [#201](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/201)（已关闭）

> Refs #201。合流基线 `c760e6035272c4de95528f789b433a0949fedc38`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 保留 #201 第二轮修订。手机地图、GPS 导航与抵达、VIP 护送只在存档地点身份、默认地名和现场方块符合时使用银行或警局译名。缺少身份、方块不匹配或不可读时显示原名。无关地图条目和商人沿用现有路径。
>
> 与 #244 合流后使用同一个护送 provider 和 HUD 选中行消费点。句式有译文时，用一个 RawMessage 把 `mis.escort` 与地点参数组合；原始字符串继续用于排序、去重和清屏。句式缺译时保留作者句式和 #201 地名回退。坐标、距离、时序和存档记录保持原样。
>
> 同身份同方块且玩家恰好输入与默认名完全相同的名称，受限于旧存档字段，按默认名处理。GPS 确认聊天沿用主线。
>
> 更新中英文日志、页脚和网页资源版本为 `2026.12.02-109`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原世界 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。七组转换涵盖 Fresh、双语、仅中文和两种历史模式各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。排除转换生成的 UUID 后，仅四个目标脚本有差异，语言文件和存档与同模式主线逐字节一致。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 使用真实 43 条地点记录回放 602 份最近 30 项菜单，16,856 条非目标条目与主线一致。另回放 140 组地图、GPS、抵达及护送目标，坐标、确认聊天和旧 #238 的目标地点显示一致。
>
> 1,764 组联合 HUD Node 回放通过。简中同一行显示「护送重要人物前往 银行」或「护送重要人物前往 警察局」。自定义名称及不可读方块保留原名。HUD 优先级、同文去重后不补选第三条、GPS 和外部动作栏同屏顺序、退出只清屏一次均与主线一致。
>
> 公开套件 406 通过、0 失败。地点和护送专项、分级登记、差异空白检查通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。当前 Head CI 通过。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/46825036646)
>
> **UNCOVERED**：Minecraft 基岩客户端实机区块可读距离、GPS 和任务时序；其他地点、干净的独立版 2.5.10、其他样本外版本及 19 项私人用例。等待独立复审。

</details>

### B-M-239 修复 BTA6 实机复验中的副标题与战斗 HUD 漏译

- [产品 PR #239](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/239) · Head `6a74b8e5d118f0de8f63ff5cc0145b8cd0ef6645` · 合并 `1f9332b44e29f6f6d61bd7f1320b424381dd9b15`
- 直接修复 [#196](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/196)（已关闭）、[#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **本批实机复验修复**
>
> BTA6 作者已安装 `__btaTitle` 时，在原生 `setTitle` 消费点映射副标题。保持主标题、展示选项、作者清屏与时序规则。
>
> 已核实的弹药与爆头／击杀同屏文案独立复用三条已有译文，保留弹药数量、色码、空格、计时和同一行显示。仅当客户端语言有可用的已有译文时使用该译文，缺译时保留作者原文。历史语言表的已有键和值维持原样，显示用派生键承担语言回退。
>
> 为升星理由 `crime.murder` 和任务锁定标签 `mis.locked` 各生成英西独立键，显示入口直接使用这些键。首次缺译时沿用作者原文，简中译文由后续词条回填提供。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `b6605b2c809020c6b6c91aac2e8a64557a5a67bc`。#238 的地点名候选继续独立复审。用真实 BTA6 2.7.0 原世界及更正双语、仅中文历史语言文件执行七组转换，每组 100/100 个 JavaScript 模块通过解析。两种历史模式各做两轮原字节回填。
>
> 实际生成脚本回放命中六个副标题。包括手机提示、银行、Jackpot Empire、VIP 生存、死亡掉落与 VIP 抵达提示。
>
> 英语和西语作者设置均复验 `pushFeed()` 和弹药栏刷新。带历史译文时输出「弹药：19 / 30   ✖ 爆头 ☠ 确认击杀」，更新到 18 / 30 仍同屏，到期清空。Fresh 维持作者语言。锁定与可用任务的实际按钮、升星原因键和原有字节排布均做对照。已有语言键值及其顺序一致。
>
> 专项、分级登记、差异空白检查通过。公开套件 401 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外强制验收共 18/18。
>
> **后续与 UNCOVERED**
>
> 金额插值、士兵 `none`、开场逐帧文案、其他地点、名牌、赌场表单及足球解说仍需独立处理。本批候选的 Minecraft 实机、2.7.0 以外版本、未回放语言和 19 项私人存档仍为 UNCOVERED。
>
> 请求 Codex B 独立复审。

</details>

### B-M-240 修复 BTA6 士兵状态表单「无指挥官」漏译

- [产品 PR #240](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/240) · Head `9614052f9e0a97239365d738a987063d1d552fcc` · 合并 `3f2616d10b73aae80150bddbd3b9e57097dad21f`
- 直接修复 [#202](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/202)（已关闭）

> **变更**
>
> Refs #202, #210。基线 `1f9332b44e29f6f6d61bd7f1320b424381dd9b15`。
>
> 以 BTA 作者字典的 `sando.ui.none` 字段身份，复用配对资源包的原有显示键。已有译文时，现代 Script API 使用原键。旧版 API 沿用士兵表单的按作者语言回退别名。
>
> 无适用译文时沿用作者语言，未设置作者语言时沿用西语。指挥官的实际姓名继续按字面文本传递。
>
> 增加公开回归及真实样本专项入口。中英文更新日志、页脚和网页资源版本更新为 `2026.12.02-104`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实 BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。完成 Fresh、双语、仅中文及两种历史模式各两轮原字节回填，每组 100 个生成 JS 模块通过 Acorn。
>
> 与同模式 main 对照 189 组表单载荷。六组历史回填的目标中文载荷均显示「指挥官：无」。标题、其他参数、按钮及图标保持一致。Fresh 产物一致，六组历史产物的差分限于 `bod/sando/warfare.js` 和配对资源包的 `sando.ui.none.lfmc_form_en/es`。原键、键值和顺序保持一致。
>
> 公开套件 401 通过、0 失败，跳过 19 项私人存档用例。分级登记通过，Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，`--acceptance` 共 18/18。语法及差异空白检查通过。
>
> 新专项通过 504 次真实样本表单回放，每组 72 次。原 #210 实包专项九组均通过，每组 100 个 JS 模块可解析。
>
> GitHub CI 在同一 Head 重跑通过。首次仅字形画性能用例耗时 374 ms，超过 300 ms 门槛。已确认该用例的生成脚本与 main 字节一致。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/46803827360)
>
> 专项入口 `node test/bta-soldier-form-real.js ORIGINAL.mcworld BILINGUAL.mcworld --no-commander ZH_ONLY.mcworld` 覆盖英西及默认作者设置、英西中客户端语言、两条 API 路径和三个姓名对照。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> **UNCOVERED**：Minecraft 基岩客户端实机渲染、BTA6 其他版本、19 项私人存档用例。等待独立复审。

</details>

### B-M-241 修复 BTA6 地图开场欢迎动画的中间帧漏译

- [产品 PR #241](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/241) · Head `db2165085ffaf3c774861c26c2676685b1e36859` · 合并 `204151d10dcb3a9495ed507d75f6ad7773bea78d`
- 未标注 Issue

> **变更**
>
> 基线 `3f2616d10b73aae80150bddbd3b9e57097dad21f`。范围限于 BTA6 2.7.0 地图版 `playMapIntro()` 的欢迎打字动画。
>
> 根据英西旧键 `script.i18n.str_1061`、`script.i18n.str_1949` 的已有译文生成中间帧。完整帧与停留帧沿用原键。
>
> 保留原帧数、tick、标题样式和灰色光标。Fresh 保留原动画，缺译资源行按当前作者语言生成原文前缀，兼容 Script API 2.6.0 无客户端语言信息的路径。
>
> 新增公开转换及载荷回归，覆盖旧键复用、英西及默认作者设置、双语和仅中文各两轮回填、派生键冲突。中英文更新日志、页脚和网页资源版本更新为 `2026.12.02-105`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 分级登记通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外三项的 `--acceptance` 共 18/18。
>
> 真实 BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。Fresh、双语、仅中文及两种历史模式各两轮原字节回填共七组，每组 100/100 个 JS 模块通过 Acorn。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 63 组显示对照覆盖英西及默认作者设置与英西中语言表。历史简中帧逐步显示「欢_」至「欢迎来到...」，原调度、标题选项、灰色光标、镜头、音效、结尾状态保持一致。固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3` 的九组基线显示与 main 一致。
>
> Fresh 产物与 main 一致。历史差分限于 `bta/mapintro.js` 以及配对资源包每张语言表的 26 个派生帧键。旧行及相对顺序、两次回填的派生帧值、非目标脚本与产物保持一致。另执行 21 组独立 `bta/intro.js` 的 `playIntro()` 对照，输出和调用记录与主线一致。
>
> 公开套件 402 通过、0 失败，私人存档跳过 19 项。差异空白检查和当前 Head CI 通过。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/46810268814)
>
> **UNCOVERED**：Minecraft 基岩客户端实机动画、标题样式及播放时序，BTA6 其他版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-242 199 修复 BTA6 重生医疗账单副标题漏译

- [产品 PR #242](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/242) · Head `daf7c4bd8cf006c7122a3c4279eddb6fb428bb39` · 合并 `19f745d45feb50a1f8ec46444f2828fbb8416aba`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **变更**
>
> Refs #199。开发基线 `204151d10dcb3a9495ed507d75f6ad7773bea78d`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> 仅在重生实际扣款后，将 `fmt(paid)` 作为一个结构化参数传给英西旧键 `script.i18n.str_821`、`script.i18n.str_1715`。两条旧键兼容 `{0}` 与 `%1$s`。
>
> 已知客户端缺译时走原副标题表达式。无法读取客户端语言的旧版 API 仅在语言表都能解析对应作者模板或有效译文时使用旧键。保留空副标题、掉落提示、标题时序及医院路由。
>
> 新增公开专项。更新中英文日志、页脚和网页资源版本为 `2026.12.02-106`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 公开套件 403 通过、0 失败；分级登记、Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。差异空白检查通过。
>
> 真实 BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。Fresh、双语、仅中文及两种历史模式各两轮原字节回填共七组，各有 100/100 个 JS 模块通过 Acorn。[样本 Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 2,016 组实际生成脚本 Node 回放通过，覆盖两条标题路径、英西及默认作者设置、三种客户端语言和有无客户端语言信息。简中显示「医疗账单：$1,200」或实收「医疗账单：$42」，零实收为空，掉落提示继续显示已有译文，第二次重生无重复收费。主标题、显示时长、HUD 暂停、扣款调用和医院传送与同模式 Base 一致。底层扣款及传送使用替身。
>
> Fresh 产物与 Base 一致。六组历史回填与 Base 的差异限于 `bta/index.js` 和配对资源包两条旧键的占位符格式。其他语言行与键序保持一致。GitHub CI 通过。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/46816600085)
>
> **UNCOVERED**：Minecraft 基岩版实机副标题渲染、重生时序和底层游戏交易、其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-243 199 修复 BTA6 成就奖励副标题漏译

- [产品 PR #243](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/243) · Head `59d38ffc170f75050d231e402ddb5f0bc6119b58` · 合并 `62b8b3044f0a9b6d30b4ef58bbe38b0e1c0050a2`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **变更**
>
> Refs #199。开发基线 `19f745d45feb50a1f8ec46444f2828fbb8416aba`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> 仅在 `unlock()` 的奖励副标题复用 `ach.unlocked` 的英西旧键 `script.i18n.str_771`、`script.i18n.str_1686`。金额使用 `fmt(ACH[id])`，正号来自模板。
>
> 沿用 #242 的语言回退和旧键占位符兼容。保留成就主标题、状态、发奖顺序及 HUD 行为。新增公开专项。中英文更新日志、页脚和网页资源版本更新为 `2026.12.02-107`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 公开套件 404 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外强制验收共 18/18。分级登记和差异空白检查通过。
>
> 真实 BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。七组转换覆盖 Fresh、双语、仅中文及两种历史模式各两轮原字节回填。每组 100/100 个 JS 模块通过解析。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 1,512 组生成脚本 Node 回放通过，覆盖英西及默认作者设置、三种客户端语言、已安装 HUD 和原生标题路径。简中副标题显示「成就 · +$300」「成就 · +$3,000」。主标题、状态、标题参数、HUD 暂停、声音和发奖顺序与同模式 Base 一致。重复、已解锁及未知 ID 无额外显示或发奖。
>
> 背包满时执行生成脚本的 `giveCash()` 和库存分配路径，库存容器及动态属性接口使用替身。$3,000 奖励使银行余额从 $123 增至 $3,123，重复触发后余额稳定，调用记录与 Base 一致。
>
> Fresh 产物与 Base 一致。历史产物差分限于 `bta/achievements.js` 和配对资源包两条成就旧键的占位符。其他语言行、键序和医疗账单产物与 Base 一致。当前 Head CI 通过。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/46818302045)
>
> **UNCOVERED**：Minecraft 基岩客户端实机副标题和奖励入账、其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-244 199 修复 BTA6 VIP 护送动作栏句式漏译

- [产品 PR #244](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/244) · Head `2bb6a415677ef334905e79c6066d0933ec4edc56` · 合并 `c760e6035272c4de95528f789b433a0949fedc38`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭） · 兼容性回归 [#201](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/201)（已关闭）

> **变更**
>
> Refs #199。开发基线 `62b8b3044f0a9b6d30b4ef58bbe38b0e1c0050a2`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> 护送 provider 保留原字符串和优先级，借用已有选中行的 HUD 组装路径，复用 `mis.escort` 的英西旧键 `script.i18n.str_640`、`script.i18n.str_1560`。
>
> 地点名作为字面参数，方向、距离和倒计时直接沿用原后缀。缺译时沿用作者原文。仅对两条模板接受 `{0}` 和 `%1$s`。
>
> 增加公开回归，覆盖高优先级挤出、同文通知去重后不补选、同屏顺序、清屏一次、语言回退及两轮原字节回填。中英文日志、页脚及网页资源版本更新为 `2026.12.02-108`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 公开套件 405 通过、0 失败。分级登记及差异空白检查通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。
>
> 七组转换各 100/100 个生成 JS 模块通过解析。Fresh 与同模式 Base 一致，历史产物差分限于护送 provider、HUD 选中行消费点及两条模板占位符。实际原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。两种历史回填各两轮均使用原始脚本及上轮语言文件原字节，保留旧键、译文和键序。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 1,512 组真实产物 Node 回放通过，覆盖英西及默认作者语言、有无客户端 locale、实际银行和警局记录、自定义地名、方向与计时。简中显示「护送重要人物前往 Banco」，地点字面值与坐标保持一致。
>
> 高优先级挤出护送时无结构化载荷。同文通知去重后只保留原选中项，无第三候选补选。通知、护送、GPS、外部动作栏顺序与 Base 一致。真实生成 HUD 定时回调验证任务离开后只清屏一次。当前 Head 的 GitHub CI 通过。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/46823445899)
>
> **UNCOVERED**：Minecraft 基岩版实机动作栏、与 #201／#238 合流的护送句式和地名显示、其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-245 199 修复 BTA6 保镖目标倒计时漏译

- [产品 PR #245](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/245) · Head `c63496f86bb243a64fe36b72e52ea9124a8c1a54` · 合并 `e62840e213cd5f3b919ec8e5a25ef5d8333c79f8`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **变更**
>
> Refs #199。开发基线 `b8422fe73ffbf53b910ddb73e14e06f87c8b4108`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> 从原目标函数捕获已计算的秒数。HUD 按原字符串筛选保镖行，再使用 `mis.protect` 的英西历史键 `script.i18n.str_632`、`script.i18n.str_1553` 与独立秒数参数。
>
> 保留通用任务时限、任务轮询、波次、发奖及 #238 的护送地点载荷。缺译回退作者原句。守卫岗位 `job.guard` 沿用现有路径。
>
> 扩充护送与保镖公开回归，覆盖秒数边界、HUD 筛选、缺译回退及两种历史模式各两轮原字节回填。中英文日志、页脚和网页资源版本更新为 `2026.12.03-110`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 公开套件 406 通过、0 失败。分级登记及差异空白检查通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。
>
> 原世界 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。Fresh、双语、仅中文及两种历史模式各两轮原字节回填共七组，各有 100/100 个生成 JS 模块通过解析。Fresh 产物与同模式主线一致。历史产物差分限于 `bta/missions.js` 及两条目标旧键的占位符，非目标语言行、键序和存档保持一致。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> 672 组显示与 84 组任务轮询回放通过。真实生成脚本在 tick 1795 显示「保护重要人物 (1秒)」与 `0:31`，tick 1800 显示「保护重要人物 (0秒)」与 `0:30`，tick 1805 完成并调用一次 `earn(3200)`。目标缺失和超时均无发奖。发奖、实体及 Bedrock API 使用替身。
>
> 1,764 组护送与地点名回归的实际载荷和渲染与 #238 合流主线逐项一致。当前 Head 的 GitHub CI 通过。[CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47004593479)
>
> **UNCOVERED**：Minecraft 基岩版实机动作栏及任务、波次和奖励时序，其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-246 199 修复 BTA6 守卫岗位目标倒计时漏译

- [产品 PR #246](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/246) · Head `34c6a260da3f56cd5218a5d3d89afdcd300f15c7` · 合并 `168855eb2ab8537c2e928ab53bd217aaf4e03b25`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **变更**
>
> Refs #199。开发基线 `e62840e213cd5f3b919ec8e5a25ef5d8333c79f8`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> 仅为运行中的 `MISSIONS.security` 捕获原逻辑计算的秒数，复用 `job.guard` 的英西旧键 `script.i18n.str_570`、`script.i18n.str_1492`。仅 HUD 选中的行使用结构化载荷。缺译沿用作者原句。
>
> 守卫岗位与保镖复用倒计时的显示路径。原排序、去重、清屏、通用时限、岗位奖酬、护送地点和句式沿用既有逻辑。
>
> 扩充守卫、保镖和护送公开专项。中英文更新日志、页脚与网页资源版本更新为 `2026.12.03-111`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 公开套件 406 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。分级登记和差异空白检查通过。
>
> 真实 BTA6 2.7.0 原包、双语和仅中文历史包共七组转换，含两种历史模式各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。两条旧键保留原译文和键序，仅将目标占位符适配为运行时格式。Fresh 与同模式主线产物一致；历史产物差异限于 `bta/jobs.js`、`bta/missions.js` 和两条模板占位符，另有转换生成的随机 UUID。[Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample)
>
> Node 回放覆盖 672 组守卫显示、140 组守卫任务流程，以及保镖与护送地点回归。简中由 1 秒到 0 秒，0 秒时通用时限仍为 `0:05`。完成时依序调用一次 `$350` 任务奖励和一次 `$60` 岗位薪资。离岗、劫匪仍存活和超时均无发奖调用。
>
> 当前 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47017880585)
>
> **UNCOVERED**：Minecraft 基岩客户端实机动作栏、任务时序、实际奖酬入账、其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-247 199 修复 BTA6 钱包打包通知漏译

- [产品 PR #247](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/247) · Head `c960444786dcfd4dd8da537a9a834eb73e6dbde1` · 合并 `8364c1e4ebcd32a9b176be98c4a1b6bbbe91cc5f`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `168855eb2ab8537c2e928ab53bd217aaf4e03b25`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 只适配 `walletMenu()` 打包分支的 `wallet.packed` 发送点。按英西词典字段确认两条旧键归属，传入现有 `fmt(v)` 计算出的总打包金额。保留 `[BTA]` 前缀与绿色格式，缺译时仍走作者原句。
>
> 更新中英文日志及页脚和资源版本 `2026.12.03-112`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> BTA6 2.7.0 原包、双语及仅中文历史包共七组转换，含两种历史模式各两轮原字节回填。七组各 100/100 个生成 JS 模块通过解析。Fresh 产物与主线一致；排除生成资源包 UUID 后，历史产物差异限于 `bta/bank.js` 和旧键 `script.i18n.str_508`、`script.i18n.str_1430` 的占位符。
>
> 672 组候选 Node 回放对照主线。部分溢出先入账并发出 `$234` 通知，然后播放硬币音效，最后显示「已打包 $1,234。」零金额、取消、返回、锁已占用以及拆钞成功提示均完成对照。固定基线的双语回放也确认原打包分支顺序。
>
> 公开套件 407 通过、0 失败，包含钱包打包及拆钞专项。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3，合计 18/18。分级登记和空白检查通过。
>
> 当前 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47020391574)
>
> **UNCOVERED** 包括 Minecraft 基岩客户端实机聊天、音效及库存交易、其他 BTA6 版本、19 项私人存档用例。等待独立复审。

</details>

### B-M-248 199 修复 BTA6 银行全部金额选项漏译

- [产品 PR #248](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/248) · Head `aa2a3ad98c72e2d88a7c260a61da0aff10bb1587` · 合并 `03c01c6711602ecdda92d6c3f7bc3d12753c60e7`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `8364c1e4ebcd32a9b176be98c4a1b6bbbe91cc5f`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 同时核对 `bta/i18n.js` 与 `casino/lang.js` 的英西 `all_amount` 字段、登记及所有者。仅对共享旧键 `script.i18n.str_318`、`script.i18n.str_1243` 兼容 `{0}` 和 `%1$s`。
>
> 仅替换银行 `askAmount()` 下拉框第 0 项，传入原 `fmt(max)`。缺译或共享归属无法确认时沿用作者原标签。赌场选择器沿用原脚本。
>
> 更新中英文日志、页脚和资源版本为 `2026.12.03-113`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 最终提交的真实 BTA6 2.7.0 七组转换及 756 组银行、504 组赌场 Node 回放完成。双语和仅中文各两轮原字节回填均保留共享旧键、译文及键序。每组 100/100 个生成 JS 模块可解析。排除转换产生的资源包 UUID 后，Fresh 与主线一致，历史差异限于 `bta/bank.js` 与两条共享键的占位符。
>
> 银行默认索引、预设、自填优先、金额截断、取消、锁占用、无资金与库存不足分支均完成对照。赌场的选项、步长取整和金额结果与同模式主线一致。钱包打包和拆钞另有 672 组回放，与主线一致。交易服务和表单使用替身。
>
> 公开套件 408 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。分级登记和空白检查通过。
>
> 当前 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47023076330)
>
> **UNCOVERED** 包括 Minecraft 基岩客户端实机下拉框和库存交易、其他 BTA6 版本，以及 19 项私人存档用例。等待独立复审。

</details>

### B-M-249 199 修复 BTA6 银行交易记录类型漏译

- [产品 PR #249](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/249) · Head `83fe014d9e1c5fbbdd410ce4751a6557cc3bbb08` · 合并 `7787ccf052e069c4ee45a1a06c2430c0c70ea757`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `03c01c6711602ecdda92d6c3f7bc3d12753c60e7`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 只适配 `historyMenu()` 的交易类型标签，按作者语言、实际 `hist.<kind>` 字段、登记与文件归属复用 13 个旧键。英语入账 `In`、未知类型和缺译保留原标签，英语存取款核对与现有按钮共用的词典字段。
>
> 日期、金额正负号、颜色、换行和备注保留原值。历史条数、标题、关闭按钮、空状态和存档流程沿用原行为。
>
> 更新中英文日志、页脚和资源版本为 `2026.12.03-114`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实 BTA6 2.7.0 七组转换，含双语和仅中文各两轮原字节回填，每组 100/100 个生成 JS 模块通过解析。排除生成资源包 UUID 后，Fresh 与主线一致，历史产物只改 `bta/bank.js`。全部语言文件逐字节一致。
>
> 420 组候选历史菜单 Node 回放，对照同模式主线和固定基线。覆盖七类交易、与类型同文的备注、负数、颜色、缺译、未知类型、空状态、最近 20 条及菜单只读。原记录用实际 `logTx()` 构建并保留 40 条写入上限，表单和存储由替身承接。
>
> 756 组银行、504 组赌场和 672 组钱包回放与主线一致。公开套件 409 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。分级登记和空白检查通过。
>
> 当前 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47025012199)
>
> **UNCOVERED** 包括 Minecraft 基岩客户端实机多行排版、来自长时实机存档的交易组合、其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-250 199 修复 BTA6 银行存取款成功通知漏译

- [产品 PR #250](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/250) · Head `bbcb505c61ad701605b5962c7904d5f999b0699b` · 合并 `ce34b93a62d6e92ea03fe74d9e514197e78bbad8`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `7787ccf052e069c4ee45a1a06c2430c0c70ea757`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 只适配 `bankMenu()` 存款和取款成功通知。按实际英西词典字段、登记与归属复用 `script.i18n.str_499`、`str_500`、`str_1421`、`str_1422`，传入原 `fmt(v)`。保留 `[BTA]` 前缀、绿色格式及缺译回退。占位符兼容限于四条旧键。
>
> 部分返还保留既有行为。申请 `$1,234`、退回 `$234` 时，历史净额仍为 `$1,000`，通知显示 `$1,234`。结算、历史写入、硬币音效及通知顺序保持一致。
>
> 中英文日志、页脚和资源版本更新为 `2026.12.03-115`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实 BTA6 2.7.0 七组转换，含双语和仅中文各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。排除生成资源包 UUID 后，Fresh 与主线一致，历史产物只改 `bta/bank.js` 和四条旧键的占位符。
>
> 1,092 组候选 Node 回放与同模式主线对照，另核对固定基线双语。覆盖申请金额、返还、历史净额、库存不足、余额不足、取消、交易锁及缺译。表单、库存接口和持久存储使用替身。
>
> 另复验 420 组历史记录、672 组钱包、756 组银行金额及 504 组赌场。公开套件 410 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。分级登记及差异空白检查通过。
>
> 当前 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47029191964)
>
> **UNCOVERED** 包括 Minecraft 基岩客户端实机聊天、音效和持久化交易，其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-251 199 修复 BTA6 银行转账成功通知漏译

- [产品 PR #251](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/251) · Head `8c185527fe2fd6a2f2314a97bc88feffcd34a61f` · 合并 `2559e99bb3f604044a94b40d1fc32bffda29c1ca`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `ce34b93a62d6e92ea03fe74d9e514197e78bbad8`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 只适配 `transferMenu()` 成功分支的付款和收款通知，按各自收件人的作者语言选择旧键，按客户端语言确认译文可用性。四条旧键为 `script.i18n.str_501`、`str_502`、`str_1423`、`str_1424`。
>
> 金额为第一个参数，对方玩家名为第二个纯文本参数。简中译文按原译文将名字置于金额之前。保留 `[BTA]` 前缀、绿色格式和单方缺译回退。占位符兼容限于四条目标键。
>
> 中英文日志、页脚和资源版本更新为 `2026.12.03-116`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实 BTA6 2.7.0 七组转换，含双语和仅中文各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。排除生成资源包 UUID 后，Fresh 与主线一致，历史差异限于 `bta/bank.js` 和四条旧键的占位符。
>
> 1,120 组候选 Node 回放覆盖双方英西及默认作者设置、不同客户端语言、含百分号或颜色的原名、余额不足、无收款人、失效收款人、取消、无效索引和交易锁。实际生成的经济代码维持双方结算及历史、付款方音效、付款方通知、收款方通知、收款方音效的顺序。Minecraft 接口及存储使用替身。
>
> 1,092 组存取款与 420 组历史回放与同模式主线一致。公开套件 411 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含额外验收共 18/18。分级登记和差异空白检查通过。
>
> **UNCOVERED** 包括 Minecraft 基岩版实机双人聊天、音效和持久化交易，其他 BTA6 版本及 19 项私人存档用例。等待独立复审。
>
> **独立复审修订**
>
> 复现审核输入。用 #250 的真实仅中文导出删除 `script.i18n.str_1424` 后，从未经修改的原包重转。旧候选把西语付款登记到 `str_127`、西语收款登记到 `str_1423`，双方回退。修订在历史对齐前按字段保留四条原键，随后逐键独立检查登记和可用译文。空缺的 `str_1424` 只补作者原文。
>
> 真实样本首次缺行转换和两轮原字节再回填均通过。英文付款方看到「已向 Banco 转账 $1,234。」，西语收款方收到 `Recibiste $1,234 de Deposit.`。新增 `test/bta-bank-transfer-real.js` 与仅中文稀疏夹具测试。缺行产物还完成 480 组 Node 对照，原交易状态与顺序一致。
>
> 常规七组转换的比较产物与首轮候选一致，保留完整历史回填和既有回放证据。缺行三组及常规七组各 100/100 个模块通过解析。公开套件 411 通过、0 失败，分级及附加强制验收 18/18。新 Head 的 CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47094057053)
>
> Draft 等待独立复审。

</details>

### B-M-252 199 修复 BTA6 出租车地点进入提示漏译

- [产品 PR #252](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/252) · Head `241d0687af46fa2080acad16fc350eb9933b32fa` · 合并 `232aaf7101a3491ecee72e8202fac489f260e93f`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `2559e99bb3f604044a94b40d1fc32bffda29c1ca`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 仅在出租车地点名及整行无法命中既有映射且说明有可用译文时，为原样地名附加独立译文。按作者语言复用 `script.index.str_27` 或 `script.index.str_28`。沿用现有 HUD 通知载荷及优先级、到期与去重路径。
>
> `Disco Club`、`Concierto` 和同文改名 `Banco` 继续走整行映射。Fresh 和缺译保留既有回退。
>
> 中英文日志、页脚与资源版本更新到 `2026.12.03-117`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实 BTA6 2.7.0 七组转换，包括双语和仅中文各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。全部语言文件与同模式主线逐字节一致。排除转换生成的随机资源包 UUID 后，Fresh 与主线一致，历史产物差异限于 `bta/index.js`。
>
> 1,008 组 Node 比对覆盖实际生成的地点进入检查、HUD 和最终 `setActionBar()`。保留「迪斯科俱乐部 · 快速出行」「演唱会 · 快速出行」及「银行 · 快速出行」。未登记的 `Mi parada personal 9` 显示「Mi parada personal 9 · 快速出行」。覆盖同级替换、高优先阻挡、提示关闭、三秒到期、GPS 同屏、颜色和访问记录。固定基线对照跳过无关的既有语法错误模块 `ball/items.js`。
>
> 公开套件 412 通过、0 失败，专项、分级登记及差异空白检查通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，含附加强制验收共 18/18。
>
> 当前 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47101961843)
>
> **UNCOVERED** 包括 Minecraft 实机 HUD 排版和刷新、其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-253 199 修复 BTA6 地点改名成功通知漏译

- [产品 PR #253](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/253) · Head `f8b29c7b613623dfe42c4cb0023fba869d45c784` · 合并 `18ee9bee27f48a91a5aa50c9cc4565d4f6efe794`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> Refs #199。开发基线 `232aaf7101a3491ecee72e8202fac489f260e93f`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。
>
> **变更**
>
> 只适配 `renameMenu()` 的 `wset("bta:zones", list)` 后的成功通知。按独立登记复用英语 `script.i18n.str_1002` 和西语 `script.i18n.str_1892`。唯一参数为实际保存的名称，加入纯文本节点，保留 `[BTA]` 前缀、绿色格式与缺译回退。
>
> 双语和仅中文各两轮原字节回填，附加两种仅中文各缺一条译文的真实样本场景。保留 `Banco`、色码、百分号及占位符字样。中英文更新日志、页脚和资源版本更新为 `2026.12.03-118`。
>
> 取消、空名称与记录失效沿用现有流程。回放确认先调用 `wset()` 再通知，实机持久化另列未覆盖。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实样本回放覆盖 840 组常规改名和 720 组单条缺译场景。缺译时只有对应作者语言回退。常规七组及缺译六组每组 100/100 个生成 JS 模块可解析。排除生成资源包 UUID 后，常规 Fresh 与主线一致，完整历史产物差异只在 `bta/places.js` 和两条旧键的占位符。地图、导航和出租车进入提示回放与同模式主线一致。
>
> 公开套件 413 通过、0 失败，分级及额外强制验收 18/18。专项、分级登记与差异空白检查通过。当前 Head 的 CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47111645992)
>
> **UNCOVERED** 包括 Minecraft 基岩版实机改名、聊天渲染和重载后存档持久化，其他 BTA6 版本及 19 项私人存档用例。等待独立复审。

</details>

### B-M-254 199 修复 BTA6 新增地点通知漏译

- [产品 PR #254](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/254) · Head `1fc03ecdd72eb01864dc18fc3f2ad5c6bc8f12d7` · 合并 `08941bf62d2aef319e54f21ef0bbf042f0572030`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭） · 兼容性回归 [#201](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/201)（已关闭）

> 关联 #199。适配范围为 BTA6 2.7.0 的 `playerPlaceBlock` 回调内的 `place.added` 通知。
>
> **修改**
>
> `src/script.js` 复用现有聊天适配器，按实际英西词典字段确认 `script.i18n.str_997` 和 `script.i18n.str_1887`。根据玩家作者语言选模板，把世界语言选出的默认地点名作为单个纯文本参数传入。保留 `[BTA]` 前缀和绿色格式。
>
> `test/bta-place-added-regressions.js` 和 `test/run-tests.js` 新增生成脚本放置回调专项，覆盖两个占位符形态、事件顺序、世界与玩家语言组合、重复放置、无关方块、连续回填和各自缺译。
>
> `CHANGELOG.md`、`CHANGELOG_en.md`、`index.html` 同步到 `2026.12.03-119`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实样本**
>
> 开发基线 `18ee9bee27f48a91a5aa50c9cc4565d4f6efe794`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。更正双语包为 `79ff4bcf420591a181702dec6f45f61199791d42f36876b62e1c733a0c695520`，仅中文包为 `00388f73035f7a7ae3c8ae066838abd5fb3f60824b23602533064dd36d5023de`。
>
> 13 组转换及 585 组 Node 放置回放。Fresh、双语、仅中文和两种单条缺译输入均通过预期检查。四种历史输入各有两轮原字节再回填，每轮使用原始脚本。每组 100/100 个生成 JS 模块通过 Acorn 解析。
>
> 英语玩家在西语世界放置银行时使用英语旧键，简中显示「新地点：Banco。出租车、地图、HUD 与任务现已同步识别。」。各删除一条译文时，对应语言沿用主线的作者句首与既有后半句翻译，另一条旧键继续完整显示中文。
>
> 地点数据、登记、聊天和改名调度顺序与固定基线及主线一致。重复地点跳过写入，继续按默认名通知并调度。无关方块三项均不触发。七种常规模式的 #253 改名以及 #201 地图、导航与护送回放等同主线。
>
> 排除转换时生成的随机资源包 UUID 后，Fresh 产物一致。完整历史回填差异限于 `bta/places.js` 和四份 RP 语言文件中的两条占位符格式，译文和键序经连续回填保持稳定。原包文件未改动。
>
> **测试**
>
> `node test/bta-place-added-regressions.js`、`node test/bta-place-named-regressions.js`、`node test/review-tier-check.js` 及 `git diff --check origin/main` 通过。
>
> `node test/review-regressions.js --acceptance` 18/18。Mandatory 6/6，额外强制验收 3/3，Compatibility 6/6，Exploratory 3/3。
>
> GitHub CI 的 `node test/run-tests.js` 报告 414 通过、0 失败、19 项私人存档跳过。本地公开套件在生成合成存档时遇到 Node 子进程 `EPERM`，完整套件结果以 GitHub CI 为准。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47122065782)
>
> **UNCOVERED** 包括 Minecraft 基岩版实机通知、表单时序、重载后的存档持久化、其他 BTA6 版本及跳过的 19 项私人存档用例。

</details>

### B-M-255 199 修复 BTA6 足球手球与断球解说漏译

- [产品 PR #255](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/255) · Head `226e4eb70542dba9aab9752e4eb37c642f554ab1` · 合并 `78cc993324572f919d0f47e9142bac2b7cc7d357`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> 关联 #199。范围限于 BTA6 2.7.0 `comment()` 的两条手球及三条断球台词。
>
> **本轮 P1 修订**
>
> 历史版本在 Script API 2.6.0 缺少 `locale` 时发出英西共用的翻译键，客户端语言表可能覆盖听众的作者语言。修订在这条路径按原来选中的 `NARR.en` 或 `NARR.es` 使用显示键。每份资源包语言表中，有适用译文时派生键沿用原译文，缺译时写入对应作者台词。可读取 `locale` 时保留原有的按语言判定及旧键路由。两条手球和三条断球继续使用原选句、前缀、色码、听众筛选、节流和纯文本玩家名。
>
> `src/pipeline.js` 写出并维护带生成标记的显示键，保留同名独立词条。`src/script.js` 选择作者语言对应的显示键。`test/bta-narrator-regressions.js` 补上 2.6.0 客户端字段、交叉渲染、单条缺译、派生键去重和独立词条冲突回归。五条旧键与此前的缺行归属保护仍在。
>
> **BTA6 2.7.0 真实样本**
>
> 开发基线 `08941bf62d2aef319e54f21ef0bbf042f0572030`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`，上一轮 Head `203282ed08207e23c51f0a21f56dc573a68ddb6c`。原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。原包和历史附件保持原样。
>
> | 无 locale 的回放 | 上一轮 | 修订 Head |
>
> | --- | --- | --- |
>
> | 西语作者、英语客户端，双语回填 | [Narrador] HANDBALL by Banco! The referee sees everything. | [Narrador] ¡MANO de Banco! El árbitro lo ve todo. |
>
> | 英语作者、西语客户端，仅中文回填 | [Commentator] ¡MANO de Banco! El árbitro lo ve todo. | [Commentator] HANDBALL by Banco! The referee sees everything. |
>
> | 默认西语作者、简中客户端，历史回填 | [Narrador] Banco 手球！裁判看得很清楚。 | [Narrador] Banco 手球！裁判看得很清楚。 |
>
> **13 组转换、234 组 Node 场景**，覆盖 Fresh、双语、仅中文、分别缺 `str_261` 和 `str_269`，四种历史输入各两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。
>
> 回放自由模式手球、比赛手球、主动抢断和近身断球。四处业务调用、29／30 tick 节流、强制消息、听众距离与上一轮一致。
>
> Fresh 产物与上一轮一致。排除随机 UUID 后，历史产物只增加显示键并调整 `ball/match.js` 的发送路由。五条旧键与其他语言条目的有序键值和上一轮一致。完整回填每份 RP 语言表有 10 条派生键，任一目标条目缺译时有 8 条。两轮回填后派生键和值稳定，无重复键。缺 `str_261` 时第二条断球独立回退，第三条仍显示「Deposit 干净利落的断球！」。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **测试**
>
> 解说、银行转账、新增地点专项及分级登记、`git diff --check origin/main` 通过。
>
> `node test/review-regressions.js --acceptance` 为 18/18。Mandatory 6/6，Compatibility 6/6，Exploratory 3/3，另有强制验收 3/3。
>
> GitHub CI 公共套件 415 通过、0 失败，跳过 19 项私人存档。当前审核 Head 为 `226e4eb70542dba9aab9752e4eb37c642f554ab1`。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47160543956)
>
> **UNCOVERED** 包括 Minecraft 基岩版实机对局、聊天渲染和底层物理，其他 BTA6 版本、未采样客户端语言及 19 项私人存档用例。

</details>

### B-M-256 199 修复 BTA6 老虎机旋转按钮漏译

- [产品 PR #256](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/256) · Head `dffd194957f14a036daf3f94259d813ae147d2ee` · 合并 `0600ef261f9a91cefdf6f861e24079e45ac4adf2`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> 关联 #199。适配范围为 BTA6 2.7.0 `playSlot()` 的第 0 枚旋转按钮。
>
> 在 `src/script.js` 和 `src/pipeline.js` 核对赌场词典 `slot.spin` 和 `lw.spin` 的共享归属，按作者语言复用 `script.lang.str_225` 或 `script.lang.str_678`。金额由原 `fmt(bet)` 计算并作为独立参数传入。占位符兼容仅涉及两条旧键。
>
> 可读客户端语言时检查对应译文。无 `locale` 时，所采用的旧键在已写语言表中必须有可用译文或对应作者原文。未设置作者语言沿用英语。缺译回退至原按钮表达式。
>
> 新增 `test/bta-slot-spin-regressions.js` 并接入公开套件。中英文日志、网页页脚及资源版本更新为 `2026.12.04-121`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实样本**
>
> 开发基线 `78cc993324572f919d0f47e9142bac2b7cc7d357`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 世界原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。以更正双语历史附件及仅中文历史附件回填，缺行探针用主线仅中文产物，只移除对应旧译文。
>
> **13 组转换、2,821 组 Node 回放**。覆盖 Fresh、双语、仅中文、分别缺英语和西语旧译文。四种历史输入各两轮原字节回填，每次使用原始脚本。每组 100/100 个生成 JS 模块通过解析。
>
> 核对真实 `playSlot()` 和 `menu()` 的最终 `ActionFormData.button()` 载荷，覆盖五种老虎机、调价、取消、锁、余额不足和扣款。按钮序号、图标、其他按钮和业务调用顺序与主线一致。扣款、会话和转动通过替身记录。
>
> 无 `locale` 的 2.6.0 字段回放中，西语作者配英语客户端显示 `GIRAR ($5)`，英语作者配西语客户端显示 `SPIN ($5)`。默认作者语言为英语，简中表可显示「旋转 ($5)」和「旋转 ($500)」。分别缺一条旧译文时仅该作者语言回退，另一条继续使用中文。
>
> 幸运轮盘真实付费、获得免费次数及免费按钮载荷与主线逐项一致，原有共享键的付费按钮仍沿用原显示路径。
>
> 排除随机资源包 UUID 后，Fresh 与主线一致。历史产物只改动 `casino/games/slots.js` 及两条旧键的占位符表示。所有语言键序和非目标值与同模式主线一致，缺译分支保留主线的缺行行为。原包保持只读。
>
> **测试**
>
> 专项及银行金额回归、分级登记和 `git diff --check origin/main` 通过。分级验收 18/18，其中 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，另有强制验收 3/3。GitHub CI 公共套件 **416 通过、0 失败**，跳过 19 项私人存档。本地公开套件生成合成存档时，启动 Node 子进程遇到 `EPERM`，全量结果以同一 Head 的 GitHub CI 为准。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47273557498)
>
> **UNCOVERED** 包括 Minecraft 基岩版实机表单与交易持久化、其他 BTA6 版本、未采样客户端语言和 19 项私人存档用例。

</details>

### B-M-257 199 修复 BTA6 幸运轮盘付费旋转按钮漏译

- [产品 PR #257](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/257) · Head `af585f894cb2045226c2465b41e7f23a5049f342` · 合并 `dd6a801e197dd4e7fd6c533d39f8b929c3fd6ce9`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> 关联 #199。适配范围为 BTA6 2.7.0 `playLucky()` 第 0 枚按钮的付费分支。
>
> `src/script.js` 和 `src/pipeline.js` 复用 #256 的共享键检查和语言回退。根据作者语言选用 `script.lang.str_225` 或 `script.lang.str_678`，将现有 `fmt(bet)` 作为独立参数传给最终表单按钮。免费再转和每日领取继续沿用原路径。
>
> `test/bta-slot-spin-regressions.js` 和 `test/run-tests.js` 扩充共享金额按钮专项。中英文日志、页脚与网页资源版本同步为 `2026.12.04-122`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实 BTA6 2.7.0 样本**
>
> 开发基线 `0600ef261f9a91cefdf6f861e24079e45ac4adf2`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。原世界 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`，原包和历史附件保持原样。
>
> **13 组转换、1,274 组 Node 回放**，其中 819 组幸运轮盘和 455 组老虎机对照。覆盖 Fresh、双语、仅中文、分别缺 `str_225` 和 `str_678`，四种历史输入各两轮原字节回填。每组 100/100 个生成 JS 模块通过 Acorn 解析。
>
> 最终 `ActionFormData.button()` 的简中结果为「旋转 ($5)」→「免费再转一次！」→「旋转 ($5)」，只调用一次扣款。每日领取保持按钮 3 及星形图标，先写入领取日期，再调用发放筹码。领取后该按钮消失。按钮 0 图标、免费载荷、其他按钮、调价、余额不足和会话顺序均与主线一致。调用顺序使用 Node 替身记录。
>
> 用 Script API 2.6.0 无 `locale` 的字段形态和实际语言表渲染，西语作者配英语客户端显示 `GIRAR ($5)`，英语作者配西语客户端显示 `SPIN ($5)`。简中默认英语作者设置显示「旋转 ($5)」。单条缺译独立回退。
>
> Fresh 与主线一致。排除转换生成的资源包 UUID 后，历史产物的差异限于 `casino/games/dice.js` 中的付费消费点与新增导入。全部语言文件与同模式主线逐字节一致，五种老虎机按钮的载荷和业务记录与 #256 对照一致。
>
> **回归**
>
> 专项、分级登记及 `git diff --check origin/main` 通过。历史分级 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，另有强制验收 3/3，共 18/18。GitHub CI 公共套件 416 通过、0 失败，跳过 19 项私人存档。当前审核 Head 为 `af585f894cb2045226c2465b41e7f23a5049f342`。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47302122855)
>
> **UNCOVERED** 包括 Minecraft 实机表单、实际结算、重载后的持久化、其他 BTA6 版本、未采样的客户端语言，以及跳过的 19 项私人存档用例。

</details>

### B-M-258 199 修复 BTA6 幸运轮盘正文余额漏译

- [产品 PR #258](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/258) · Head `e176f6753fd4f3400278fad25895c661accd26fd` · 合并 `a623399b583c557cc0b0db13f88b9d2732b329fc`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> 关联 #199。适配范围为 BTA6 2.7.0 `playLucky()` 的正文首行。
>
> `src/script.js` 和 `src/pipeline.js` 确认赌场词典和现有 `balanceLine()` 入口，按作者语言复用 `script.lang.str_161` 或 `script.lang.str_620`。筹码与现金分别使用原 `fmt` 格式化结果。颜色、间距、两个换行符和后续结果文案的现有映射均保留。
>
> `test/bta-lucky-balance-regressions.js` 增加最终 `ActionFormData.body()` 专项，并接入 `test/run-tests.js`。中英文更新日志、页脚与网页资源版本同步为 `2026.12.04-123`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实样本**
>
> 开发基线 `dd6a801e197dd4e7fd6c533d39f8b929c3fd6ce9`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。保留原包和历史附件，缺行探针从主线的仅中文产物分别移除一条余额译文。
>
> **13 组转换、1,547 组 Node 回放**，其中 910 组幸运轮盘及 637 组其他赌场表单对照。覆盖 Fresh、双语、仅中文和分别缺两条余额译文的场景，四种历史输入各进行两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。
>
> 付费后筹码从 `$1,000` 降为 `$995`，免费再转保持 `$995`。每日领取 `$50` 后筹码从 `$1,000` 升为 `$1,050`。现金始终为 `$200`。正文首行使用两个独立金额参数，结果文案渲染与同模式主线一致。扣款、发奖、领取日期和会话时序通过替身回放对照。
>
> Script API 2.6.0 无 `locale` 的英西交叉组合保留对应作者文案，简中有译文时显示中文。分别缺一条译文时只回退对应语言，另一条旧键及其译文经两轮回填保持稳定。
>
> #257 旋转按钮的载荷、共享 `balanceLine()` 的老虎机、幸运骰子和抛硬币表单均与主线一致。其他骰子脚本函数逐字节一致。排除随机资源包 UUID 后，Fresh 与主线一致，历史产物差异限于 `dice.js` 目标消费点与导入、两条旧键的占位符表示。语言键序和非目标译文与同模式主线一致。
>
> **测试**
>
> 幸运轮盘余额、共享旋转按钮专项、分级登记及 `git diff --check origin/main` 通过。分级验收共 18/18，其中 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，另有强制验收 3/3。GitHub CI 公开套件 417 通过、0 失败，跳过 19 项私人存档。当前审核 Head 为 `e176f6753fd4f3400278fad25895c661accd26fd`。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47304880861)
>
> **UNCOVERED** 包括 Minecraft 实机表单、实际结算及重载后的余额持久化，其他 BTA6 版本、未采样的客户端语言，以及跳过的 19 项私人存档用例。

</details>

### B-M-259 199 修复 BTA6 赌场统计净盈亏行漏译

- [产品 PR #259](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/259) · Head `3df685aba56c69913734114363a265f29406ca8b` · 合并 `784125756b192ee1eb8705ee6dbe4cb50f83492b`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> 关联 #199。适配范围为 BTA6 2.7.0 `showStats()` 的 `st.net` 行。
>
> `src/script.js` 与 `src/pipeline.js` 核对作者词典及旧登记，按作者语言复用 `script.lang.str_218` 或 `script.lang.str_671`。原金额连同符号、颜色和重置码组成一个参数。保留原有正文映射，只替换可确认的净盈亏节点。缺译沿用原载荷。
>
> `test/bta-casino-net-regressions.js` 增加最终表单正文专项，并接入 `test/run-tests.js`。中英文更新日志、页脚与资源版本同步为 `2026.12.04-124`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实 BTA6 2.7.0 样本**
>
> 开发基线 `a623399b583c557cc0b0db13f88b9d2732b329fc`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。原包和历史附件保持原样。
>
> **13 组转换、455 组 Node 回放**。覆盖 Fresh、双语、仅中文、分别缺 `str_218` 或 `str_671`。四种历史输入各两轮原字节回填。每组 100/100 个生成 JS 模块通过 Acorn 解析。
>
> 最终 `ActionFormData.body()` 使用单个参数，例如 `§a+$2,500§r` 或 `§c-$1,200§r`。零值、无记录和无法解析 JSON 显示绿色 `+$0`。其余正文节点、换行、标题、返回按钮及图标与同模式主线一致。统计记录只读取一次，历史路由增加一次作者语言读取。
>
> 无 `locale` 的 Script API 2.6.0 字段形态下，英语作者配西语客户端仍显示 `Net result`，西语作者配英语客户端仍显示 `Resultado`。简中继续复用旧译文，单条缺译仅影响对应作者语言。两轮回填的保留键及译文稳定。
>
> 排除随机资源包 UUID 后，Fresh 与主线一致。历史产物的差异限于 `casino/stats.js` 的目标消费点与导入，以及两条目标旧键的占位符。其余语言条目及键序一致，其他统计函数和 #257／#258 的生成脚本与主线逐字节一致。
>
> **回归**
>
> 净盈亏、幸运轮盘余额与共享旋转按钮专项、分级登记及 `git diff --check origin/main` 通过。分级验收 18/18，包括 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3 及额外强制验收 3/3。GitHub CI 公开套件 418 通过、0 失败，跳过 19 项私人存档。审核 Head 为 `3df685aba56c69913734114363a265f29406ca8b`。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47310740458)
>
> **UNCOVERED** 包括 Minecraft 实机表单排版、真实存档的长期统计、其他 BTA6 版本及跳过的 19 项私人存档用例。

</details>

### B-M-260 199 修复 BTA6 赌场个人统计局数漏译

- [产品 PR #260](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/260) · Head `99e9cdf716357ebaa338c65cb0c16527b9ed6691` · 合并 `1ee4f4abc568b001daa9f6861c722e12e44fb904`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> 关联 #199。范围限于 BTA6 2.7.0 `showStats()` 的游玩局数、胜场、负场和平局。
>
> `src/script.js` 与 `src/pipeline.js` 将四行纳入 #259 的正文适配。按字段和作者语言认领 `script.lang.str_212–215` 或 `script.lang.str_665–668`，将对应的原计数作为唯一参数。保留原模板配色，逐行判断缺译。
>
> `test/bta-casino-net-regressions.js` 和 `test/run-tests.js` 扩充现有统计专项。中英文更新日志、页脚及资源版本同步为 `2026.12.04-125`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实样本**
>
> 开发基线 `784125756b192ee1eb8705ee6dbe4cb50f83492b`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。保留原包和历史附件，单条缺译从主线仅中文产物分别去掉英语胜场或西语负场译文。
>
> **13 组转换、546 组 Node 回放**。覆盖 Fresh、双语、仅中文、分别缺 `str_213` 或 `str_667`。四种历史输入各连续两轮原字节回填，每组 100/100 个生成 JS 模块通过解析。
>
> 检查最终 `ActionFormData.body()`。简中 8／3／4／1 分别显示游玩局数 8、胜场 3、负场 4、平局 1。部分、无记录或损坏记录的缺省值沿用原逻辑。无 `locale` 的 Script API 2.6.0 两个英西交叉方向保留作者文案，单条缺译只回退该行。
>
> #259 净盈亏载荷、其余正文节点、换行、标题、返回按钮及统计读取记录与主线一致。排除随机资源包 UUID 后，Fresh 与主线一致，历史产物的差异限于 `casino/stats.js` 的目标表单适配与导入、八条旧键的占位符表示。保留键序与译文，其他统计函数及 #257／#258 生成脚本与主线逐字节一致。
>
> 开发中回归发现余额适配配置被误移除，提交 `99e9cdf` 已恢复。余额和共享旋转按钮专项在最终 Head 重新通过。
>
> **回归**
>
> 赌场统计、余额、旋转按钮专项、分级登记及 `git diff --check origin/main` 通过。分级验收 18/18，包括 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3 和额外强制验收 3/3。GitHub CI 公开套件 418 通过、0 失败，跳过 19 项私人存档。审核 Head 为 `99e9cdf716357ebaa338c65cb0c16527b9ed6691`。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47316129610)
>
> **UNCOVERED** 包括 Minecraft 实机表单排版、真实存档的长期统计、其他 BTA6 版本和跳过的 19 项私人存档用例。

</details>

### B-M-261 修复 BTA6 赌场统计的三条金额行（199）

- [产品 PR #261](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/261) · Head `745a5347ccfbf02a4c4c7fcc6087be76b09ca824` · 合并 `492880d952777fcb1298e415bb1d616c040ea426`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修复范围**
>
> 沿用 `showStats()` 的正文适配器，复用 `str_216/669`、`str_217/670`、`str_219/672`，依次传入 `fmt(s.wagered ?? 0)`、`fmt(s.returned ?? 0)`、`fmt(s.best ?? 0)`。
>
> 真实仅中文历史文件缺 `str_217` 时，旧键对齐会把下注的键交给派彩原文。用既有局部保留机制核对三项字段的英西词典身份和其余五条历史译文，保留六条键各自的归属。有译文的行继续使用旧键，缺译的一行沿用作者原文。
>
> 扩充原有统计回归，包括无作者语言文件的单条缺译回填。中英文更新日志、页脚和资源版本同步至 `2026.12.04-126`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线为 `1ee4f4abc568b001daa9f6861c722e12e44fb904`，固定行为基线为 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组真实样本转换和 546 次候选 Node 回放，每组 100/100 个 JS 模块通过解析。覆盖 Fresh、双语、仅中文、缺英语派彩和缺西语最高奖金。四种历史输入各做两轮原字节回填。
>
> 简中胜局显示「累计下注：$1,000」「累计派彩：$3,500」「单局最高奖金：$2,500」。缺英语派彩时这一行显示 `Total paid to you: $3,500`，下注和最高奖金仍显示中文。缺西语最高奖金时只回退为 `Mejor premio: $2,500`。无 `locale` 的英西交叉场景沿用作者语言。
>
> 对照最终 `ActionFormData.body()` 的色码、行序、计数、净盈亏和按游戏明细，确认返回按钮、图标和只读行为与主线一致。完整历史包沿用原有键序和其他译文。缺行输入恢复目标键归属，其余键值和顺序与同模式主线一致。
>
> 本地统计专项、`git diff --check` 和 `node test/review-tier-check.js` 通过。公开套件 418 通过、0 失败。Mandatory 6/6、额外强制验收 3/3、Compatibility 6/6、Exploratory 3/3。[最终 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47326846840)
>
> **UNCOVERED** 包括 Minecraft 实机表单排版、真实存档的长期统计、其他 BTA6 版本及跳过的 19 项私人存档用例。

</details>

### B-M-262 修复 BTA6 赌场加注按钮漏译（199）

- [产品 PR #262](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/262) · Head `c4800dac8e3722a32939adb4fab762ce39163800` · 合并 `f0065d50b7502dcf299d27a096b8b6e46904f2a3`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> `betButtons()` 的加注项按作者语言复用 `script.lang.str_109` 或 `script.lang.str_575`，把原 `fmt(cur)` 作为独立参数传入。加注与旋转按钮共用原赌场按钮适配逻辑。保留金额格式、色码、图标及作者语言回退。
>
> 扩展公开套件，覆盖最终按钮载荷、减注、英西交叉回退、缺译和原字节回填。中英文更新日志、页脚与资源版本同步为 `2026.12.04-127`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `492880d952777fcb1298e415bb1d616c040ea426`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`，原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> BTA6 2.7.0 共 13 组真实转换和 4,095 组候选 Node 回放，每组 100/100 个生成 JS 模块可解析。Fresh、双语、仅中文以及英西各缺一条译文均通过。四种历史输入各做两轮原字节回填。
>
> 九种游戏入口对照最终 `ActionFormData.button()`。抛硬币加注保持索引 2，其他均为 1。减注、图标、金额上下限，以及调价后的扣款、派奖和记录调用均与同模式主线一致。筹码不足的路径只有扣款尝试。实际底层库存及奖励发放由调用替身观察。
>
> 简中显示「下注：$10（加注）」等金额。无 `locale` 时英西交叉组合保留作者语言。缺行时仅对应语言回退，另一条旧键继续使用译文；缺失原文按主线既有行为落到 `str_41`。
>
> 排除随机资源包 UUID 后，Fresh 产物与主线一致。历史转换的脚本差分仅见于 `casino/ui.js` 的加注项及导入。语言键与键序一致，词条差分限于目标占位符格式。固定基线复用七组幸运轮盘已有回放作为业务对照。
>
> 专项、差异空白检查和分级登记通过。公开套件 419 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，另有强制验收 3/3。[同一 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47335590900)
>
> **UNCOVERED**：Minecraft 基岩版实机表单、实际筹码交易和持久化，其他 BTA6 版本，以及跳过的 19 项私人存档用例。

</details>

### B-M-263 本地化 BTA6 三滚轮老虎机赔率表图案（199）

- [产品 PR #263](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/263) · Head `7012baf88a619a220aa9b5e7cff4a05e0391cee1` · 合并 `9daf86e9e8919887861412727d2bd88afc19f065`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **修改**
>
> 只在经典、水果、头奖和生物老虎机的三滚轮赔率行中，按 `sym.<id>` 复用 18 种已确认图案的旧键。Creeper、Enderman 分别复用英西共用键。利用 `info()` 的已映射正文在提交前替换图案名，保留其他文字节点，避免 `Naranja` 再次查表变成「橙色」。
>
> 真实仅中文历史缺少一条图案译文时，主线会把相邻原文登记到错误的旧键。确认完整的英西词典身份后，沿用既有局部键保留机制。缺译项回退作者原名，其余图案继续使用各自译文。
>
> 新增永久回归。中英文更新日志、页脚和资源统一为 `2026.12.04-128`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `f0065d50b7502dcf299d27a096b8b6e46904f2a3`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组真实转换和 1,001 次候选 Node 回放，覆盖 Fresh、双语、仅中文、缺英语樱桃及缺西语僵尸。四种历史输入各完成两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。
>
> 核对最终 `ActionFormData.body()`。简中水果行可显示「樱桃」，同表的 `Orange`／`Naranja`、`BAR` 和 `7` 保留原样。颜色、行序、倍率、奖池 `$12,345`、已译首行、说明文案和返回按钮与主线一致。无 `locale` 的英西交叉方向保留作者语言。
>
> 完整历史产物的语言文件逐字节一致，视频赔率表与旋转结果的实际载荷与主线一致。缺行输入恢复共用词典的正确登记，视频或旋转结果原有的错名也随键归属恢复，例如 `Cherry` 缺译时回退原文，`Lemon` 恢复「柠檬」。视频与旋转分支的脚本、倍率和业务调用一致，非目标语言条目与键序一致。
>
> 固定基线比较限于赌场回放。其 `ball/items.js` 仍有 #188 已知的语法错误。
>
> 本地公开套件 420 通过、0 失败，赔率表专项与差异空白检查通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，另有强制验收 3/3。[同一 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47361080847)
>
> **UNCOVERED** 包括 Minecraft 基岩版实机排版、多个图案键同时缺译、其他 BTA6 版本，以及跳过的 19 项私人存档用例。

</details>

### B-M-264 本地化 BTA6 三滚轮赔率表奖励说明（199）

- [产品 PR #264](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/264) · Head `c80bd73d08e3c4122229037e00f0a6b492037050` · 合并 `c1d8d1639d3293788031c4ec9edf0db798075236`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 四种三滚轮赔率表在最终 `ActionFormData.body()` 中复用 `script.lang.str_229`、`script.lang.str_681`，按图案名、两个图案的倍率、一个图案的倍率传入结构化参数。使用 #263 已确认的图案键，缺图案译文时仅名称回退。
>
> 仅对这两条键校验并兼容 `{0}/{1}/{2}` 与 `%1$s/%2$s/%3$s`。核对词典节点后，在缺一条或参数顺序改变时使用既有局部键保留方案。缺模板时整句回退；普通回填沿用原键序。
>
> 扩充赔率表永久回归。中英文日志、页脚和资源同步为 `2026.12.04-129`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `9daf86e9e8919887861412727d2bd88afc19f065`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 25 组真实样本转换、1,925 组候选 Node 回放。覆盖 Fresh、双语、仅中文、从原始仅中文附件和上一版导出分别删英西模板、缺英语图案名、重排语序。历史输入各两轮原字节回填。每组 100/100 个 JS 模块通过解析。
>
> 水果显示「任意位置出现 樱桃：2 个 = x5，1 个 = x1」。重排译文显示「一图案 x1，二图案 x5，目标 樱桃」，缺图案仅回退 `Cherry`。无 `locale` 的英西交叉回放保留作者原文。赔率行、视频百搭、头奖说明、旋转、结算调用和返回按钮通过对照。
>
> 原始仅中文附件分别删两条旧键后，主线将被删的键分给击杀通知，奖励与相邻通知重新分配。候选恢复完整输入的词典登记，缺模板一侧保留作者原句。完整历史回填的语言产物差异限于两条目标键的占位符；非目标键值和顺序通过对照。
>
> 最终公开套件单独重跑 420 通过、0 失败。此前本地性能用例一次耗时 377 ms，超过既有 300 ms 阈值。该用例的生成脚本与主线逐字节一致。专项、差异空白检查及分级验收 18/18 通过。[同一 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47366818489)
>
> **UNCOVERED** 包括 Minecraft 基岩版实机排版、实际筹码交易、两条模板同时缺译、其他 BTA6 版本，以及跳过的 19 项私人存档用例。固定基线对照限于赌场入口。

</details>

### B-M-265 本地化 BTA6 视频老虎机百搭说明（199）

- [产品 PR #265](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/265) · Head `a3b15c4eaf65f5830e2c645d801c81256179514a` · 合并 `a192899fd2c21f36e6beb39835e6d6960f671852`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 视频老虎机赔率表首行按作者语言复用 `script.lang.str_231` 和 `script.lang.str_683`，将 `cfg.wild` 指向的图案名称作为独立参数传入。只对这两条模板兼容 `{0}` 和 `%1$s`。
>
> 复用 #263、#264 的赔率表适配器及局部旧键保留机制。缺模板时保持作者原句，缺图案译文时只回退名称。更新统计回归、中英文日志、页脚和资源版本 `2026.12.05-130`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `c1d8d1639d3293788031c4ec9edf0db798075236`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 16 组真实转换和 1,568 次候选 Node 回放，每组 100/100 个生成 JS 模块通过解析。覆盖 Fresh、双语、仅中文、从原始仅中文附件分别删除英西旧模板，以及缺英语星星词条。各历史输入完成两轮原字节再回填。
>
> 核对最终 `ActionFormData.body()`，显示「从左起匹配 3、4 或 5 个图案。星星 为百搭图案。」并保留原色码。缺星星译文时仍使用简中说明，名称显示 `Star`。英西无 `locale` 的交叉场景沿用作者语言。
>
> 两种缺模板输入的主线复现击杀提示占用空出的旧键。候选恢复正确归属，两轮后排除该缺译词条的语言键、值、顺序与完整输入的候选一致。倍率表、返回按钮和三滚轮奖励说明通过对照。使用固定滚轮回放实际判定，3、4、5 连线和首位阻断时的赔率、扣款、派奖及记录调用与两条基线一致。实物交易由调用替身观察。
>
> 本地公开套件 420 通过、0 失败。永久专项、差异空白及分级登记通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。[最终 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47494964955)
>
> **UNCOVERED** 包括 Minecraft 实机排版和实际筹码交易、两条模板同时缺译、其他 BTA6 版本和跳过的 19 项私人存档用例。固定基线对照限于赌场入口。

</details>

### B-M-266 本地化 BTA6 头奖赔率表分成说明（199）

- [产品 PR #266](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/266) · Head `6b571e981fa4dd39ef76bfa85a89618ea16f0001` · 合并 `566a6cdc684f01bbf9b67d3a975e5fa8e41d1c29`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 头奖赔率表的分成说明复用英西旧键 `script.lang.str_230`、`script.lang.str_682`。仅这两条模板兼容 `{0}%` 和 `%1$s%%`，将原逻辑算出的数字作为独立参数传入。
>
> 使用既有定点旧键保留机制，保护历史缺行时的归属。缺对应模板时仍显示整句作者原文。
>
> 扩展赔率表永久回归，中英文日志、页脚和资源版本同步为 `2026.12.05-131`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线为 `a192899fd2c21f36e6beb39835e6d6960f671852`，固定行为基线为 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组真实转换与 455 次候选 Node 回放。Fresh、双语、仅中文及原始仅中文附件中英西分别缺一条模板均通过。四种历史输入各做两轮原字节回填，每组 100/100 个生成 JS 模块通过解析。
>
> 捕获最终 `ActionFormData.body()`，传入的参数为 `10`，渲染后只显示一个百分号，保留三顶皇冠赢取全部奖池的含义。无 `locale` 的英西交叉场景沿用对应作者语言。缺行两轮回填维持两条旧键，邻近登记与完整输入一致。
>
> 赔率行、奖励说明、按钮和 `$12,345` 奖池行通过对照。使用实际算法和固定滚轮验证三皇冠、普通中奖和未中奖，扣款、奖池写入、派奖及统计记录与两条基线一致。三皇冠先扣 `$10`，奖池从 `$12,345` 增至 `$12,346`，重置为 `$5,000`，记录并派奖 `$12,345`。
>
> 赔率表专项、差异空白检查及分级登记通过。公开套件 420 通过、0 失败。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。[同一 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47497245292)
>
> **UNCOVERED** 包括 Minecraft 实机排版、实际筹码交易、两条模板同时缺译、其他 BTA6 版本及 19 项私人存档用例。固定基线对照限于赌场入口。

</details>

### B-M-267 本地化 BTA6 头奖赔率表奖池标签（199）

- [产品 PR #267](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/267) · Head `ecf47a96ad964fe00c52f2c09ae9799e39eeb07e` · 合并 `6c579d1345c9fe7db1ac6d48c00d14e7719cf90e`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **修改**
>
> 在头奖赔率表奖池金额行按 `slot.mega` 复用英西共用旧键 `script.lang.str_226`。皇冠与头奖标签分别选择译文，保留原色码、`x3` 和格式化奖池金额。
>
> 以英西词典字段和同表历史译文确认旧键归属，缺行时用既有局部键保留机制防止击杀提示占用 `str_226`。
>
> 扩充赔率表专项。中英文日志、页脚及资源版本同步为 `2026.12.05-132`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `566a6cdc684f01bbf9b67d3a975e5fa8e41d1c29`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 为 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组真实转换、455 次候选 Node 回放。覆盖 Fresh、双语、仅中文、原始仅中文附件删除共用头奖键或英语皇冠键。四种历史输入各做两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。
>
> 最终表单显示「皇冠 x3 = 超级头奖 ($12,345)」。仅缺头奖译文时显示「皇冠 x3 = MEGA JACKPOT ($12,345)」，仅缺英语皇冠译文时显示「Crown x3 = 超级头奖 ($12,345)」。无 `locale` 的英西交叉场景保留作者语言。色码、倍率、分成说明、按钮及非目标正文通过对照。
>
> 标题和副标题经实际生成的 HUD 标题入口回放。固定滚轮核对实际判定、奖池读写、扣款、统计和派奖顺序，结果与两条基线一致。普通回填语言文件与主线逐字节一致。缺 `str_226` 时恢复该键的赌场归属，邻近键值及顺序与完整样本一致。
>
> 公开套件 420 通过、0 失败，永久专项、分级登记和补丁空白检查通过。Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。[同一 Head 的 GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47501933251) 通过。
>
> **UNCOVERED** 包括 Minecraft 实机排版与实际筹码交易、皇冠和头奖标签同时缺译、其他 BTA6 版本及跳过的 19 项私人存档用例。固定基线对照限于赌场入口。

</details>

### B-M-268 Localize current bet in BTA6 slot menus (199)

- [产品 PR #268](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/268) · Head `aad5cbb498ea16a32548c0b8c64c3fd53907a6fd` · 合并 `80aac8fcf3cc57c1c088c450288872745e5fce23`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 五种 BTA6 2.7.0老虎机的 `playSlot()` 在最终表单正文仅替换当前下注行。按 `casino/lang.js` 的英西 `bet.current` 字段验证 `script.lang.str_169`、`script.lang.str_629` 的归属，单独传入原 `fmt(bet)`。缺译时对应语言沿用原作者文案。缺单行历史译文时预留经确认的两条旧键，防止击杀提示认领。
>
> 更新中英文日志和网页版本至 `2026.12.05-133`。开发基线 `6c579d1345c9fe7db1ac6d48c00d14e7719cf90e`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。Fresh、双语、仅中文、英西各缺一条历史译文，共 13 组转换，每组 100/100 生成模块解析通过。四种历史输入均使用原始脚本及上一轮原字节语言文件再回填两轮。
>
> 1,820 份最终正文回放覆盖五种老虎机、无 locale 的英西交叉显示、调价和扣款。另验证 455 个头奖赔率表、旋转与中奖标题场景。完整历史产物差异限于 `casino/games/slots.js`、`casino/ui.js` 和两条旧键的占位符，生成 UUID 已从比较中排除。
>
> 两种缺行输入的中文回填保持目标键和相邻词条的值及顺序。仅中文缺行输入导出的英西文件重新生成，相邻通告行的位置会在回填时变化，其键及值保持稳定。
>
> `node test/bta-slot-current-bet-regressions.js`、`node test/review-tier-check.js`、`git diff --check` 通过。本地首次遇到子进程 `spawnSync EPERM`，隔离重跑为 **421 通过、0 失败**，跳过 19 项私人存档。`node test/review-regressions.js --acceptance` 共 **18/18**，其中 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。同一 Head 的 [GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47520425263) 成功。
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版、实际交易及重载持久化、其他 BTA6 版本、未采样客户端语言和两条目标译文同时缺失。

</details>

### B-M-269 Localize BTA6 slot menu balances (199)

- [产品 PR #269](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/269) · Head `2d163c0f3da8327d60a87dd0e1f346a9b19a1694` · 合并 `6fd414bc0cc7e1171438effe8ff4fc5e05acac14`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅在五种老虎机 `playSlot()` 的表单正文首行本地化筹码与现金，按作者语言复用 `script.lang.str_161` 或 `script.lang.str_620`，传入原有两个格式化金额。
>
> 先确定键归属，再判断译文能否使用。缺少一条历史译文时保护两条已确认的赌场字典键，避免击杀提示占用空出的旧键。使用原有表单映射结果，处理挪到换行处的 `§r`。下注行独立选路。
>
> 扩充老虎机表单回归。中英文日志和网页版本同步至 `2026.12.05-134`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `80aac8fcf3cc57c1c088c450288872745e5fce23`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组约定转换覆盖 Fresh、双语、仅中文、英西分别缺余额译文。四种历史输入各执行两轮原字节再回填。补做 1 组英语下注缺行，14 组各有 100/100 个生成 JS 模块通过解析。
>
> 1,960 份老虎机最终表单回放、980 组幸运轮盘回放，另完成 490 组头奖赔率、中奖标题和结算对照。固定滚轮普通中奖时筹码从 `$1,000` 增至 `$1,090`，现金仍为 `$200`。完整历史回填的语言文件与同模式主线逐字节一致。缺行后的中文目标及相邻词条两轮稳定。
>
> 专项、分级登记和补丁空白检查通过。隔离运行公开测试 **421 通过、0 失败**，跳过 19 项私人存档。分级验收 **18/18**，其中 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47524936470)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机表单、交易和重载持久化，其他 BTA6 版本，未采样的客户端语言，两条余额译文同时缺失。余额译文缺少末尾重置码时，本适配保守回退至原显示。

</details>

### B-M-270 Localize BTA6 slot payout result rows (199)

- [产品 PR #270](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/270) · Head `2c58fb13c9491b601a628dd8a07df9b2ead98c2f` · 合并 `b3e044b81cd5a1e971c208e5442711272f7f1584`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 限定在五种老虎机 `playSlot()` 最终表单的中奖结果行。按作者语言复用 `script.lang.str_171` 或 `script.lang.str_631`，使用本次 `spin()` 的实际实派金额，包含已结算的奖池。
>
> 调价保留上次结果，下一转开始清除旧载荷。未中奖及筹码不足继续走原结果路径。保留其余正文、色码、空行和图案。
>
> 先核对赌场词典键归属，再决定是否使用翻译。分别缺单行译文时，旧键仍归 `you_win`，只有对应语言回退。
>
> 扩充现有老虎机专项，中英文日志与网页版号同步至 `2026.12.06-135`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `6fd414bc0cc7e1171438effe8ff4fc5e05acac14`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组真实转换覆盖 Fresh、双语、仅中文及英西分别缺一条中奖译文。四种历史输入各做两轮原字节回填。每组 100/100 个生成 JS 模块通过解析。
>
> 910 组老虎机步骤与 3,640 份最终表单对照，覆盖调价、未中奖和筹码不足。头奖使用实派 `$12,345`。余额、下注、头奖标题、扣款、统计和派奖均通过对照。另有 234 项骰子及纸牌共享 `outcome()` 结果对照。
>
> 专项、分级登记及差异空白通过。公开套件 **421 通过、0 失败**，跳过 19 项私人存档。分级验收 **18/18**，其中 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。同一 Head 的 [GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47545708095) 通过。
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版与交易、其他 BTA6 版本、未抽查的客户端语言及两条中奖译文同时缺失。

</details>

### B-M-271 Localize BTA6 Lucky Wheel payout results (199)

- [产品 PR #271](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/271) · Head `00fd54d2f6a8c9e68bbd503fc3c2a05397ed22aa` · 合并 `675076889960daeaee0f150eb37f2fc1a5aaa10f`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅适配 `playLucky()` 最终表单的 `you_win` 行，复用 `script.lang.str_171` 和 `script.lang.str_631`，传入实际派奖的原格式化金额。
>
> 调价或筹码不足跳过旋转时保留上一笔结果。执行新旋转或领取每日奖励时按现有路径更新结果。表单的余额有译文或回退时，中奖行均独立选路。倍率、每日奖励文案、按钮及结算调用保留原行为。
>
> 扩充幸运轮盘专项，中英文日志和网页版号同步到 `2026.12.06-136`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `b3e044b81cd5a1e971c208e5442711272f7f1584`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`，BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组约定转换覆盖 Fresh、双语、仅中文和英西分别缺中奖译文。四种历史输入均做两轮原字节回填。补做两组英西分别缺余额译文，共 15 组，每组 100/100 个生成 JS 模块通过解析。
>
> 420 组幸运轮盘场景、1,470 份最终表单，以及 910 组 #270 老虎机场景、3,640 份最终表单对照。常规输入的语言文件、共享菜单和非目标产物与同模式主线一致。付费及免费中奖均按实际派彩 `$20` 显示，免费中奖无新增扣款或统计写入。缺译只影响对应语言的对应行，两条中奖键及击杀提示归属稳定。
>
> 专项、分级登记及补丁空白通过，公开套件 **421 通过、0 失败**，跳过 19 项私人存档。分级验收 **18/18**，其中 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，另有额外强制验收 3/3。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47552154417)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版与交易及重载持久化、其他 BTA6 版本、未抽查客户端语言、两条中奖译文同时缺失。

</details>

### B-M-272 Localize BTA6 Lucky Wheel multiplier rows (199)

- [产品 PR #272](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/272) · Head `d3bef6457a5469f46495ddd2319968b17395f219` · 合并 `fb31100c0271223b864f300b96e634f7a6cc833e`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅在 `playLucky()` 最终表单本地化 `lw.mult`。按作者语言复用 `script.lang.str_389` 或 `script.lang.str_833`，参数直接取转轮选中的 `m`。保留 `§e`、`x`、换行及相邻正文。
>
> 调价和筹码不足时保留上次倍率。新旋转或每日奖励沿用原结果更新流程。倍率、余额与 #271 的中奖金额分别选路与回退。
>
> 单条历史倍率缺译时保护已核实的两条词典键。新增专项断言，中英文日志和网页版号同步至 `2026.12.06-137`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `675076889960daeaee0f150eb37f2fc1a5aaa10f`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组约定转换覆盖 Fresh、双语、仅中文、英西分别缺倍率译文，四种历史输入各做两轮原字节回填。额外各移除一条英西余额或中奖译文检查独立回退。共 17 组，每组 100/100 个生成 JS 模块通过解析。
>
> 两条倍率键在缺行回填后仍归 `lw.mult`，击杀提示继续使用 `str_1002`。专项、分级登记、语法与差异空白检查通过。共核对 476 组幸运轮盘回放与 1,666 份表单，又对照 630 组老虎机回放。公开套件 **421 通过、0 失败**，跳过 19 项私人存档。分级验收 **18/18**，包括 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3 与额外强制验收 3/3。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47559107854)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机表单、实际交易和重载持久化，其他 BTA6 版本，未抽查客户端语言，两条倍率译文同时缺失。

</details>

### B-M-273 Localize BTA6 Lucky Wheel daily prize results (199)

- [产品 PR #273](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/273) · Head `cd49b9fd06b7c780e10f95a9cd4e5bb432112090` · 合并 `ec9bc7ffd8f63bac965b26f7aa159f0bec715eee`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅适配 `playLucky()` 最终表单的 `lw.daily_won` 行，复用英语 `script.lang.str_387` 和西语 `script.lang.str_831`，传入原 `fmt(ret)` 结果。领取日期、实际入账、按钮和色码保持原行为。
>
> 单条历史译文缺失时保护两条已确认的旧键。每日奖励、倍率、普通中奖和余额各自决定是否回退。
>
> 扩充现有幸运轮盘专项。中英文日志和网页版号同步至 `2026.12.06-138`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 以合并 #272 后的 `fb31100c0271223b864f300b96e634f7a6cc833e` 为开发基线，固定行为基线为 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 专项覆盖实发 `$50`、`$100`、缺译独立回退、无 locale 的英西交叉显示及后续结果更新。真实双语回放确认同日重开无额外发奖。
>
> 两项专项、分级登记及补丁空白检查已通过。13 组真实转换中的每组 100/100 个生成 JS 模块通过解析。455 组回放、1,456 份表单及同日重开检查通过。英西分别缺译各做两轮原字节回填，旧键及击杀提示归属稳定。公开套件 **421 通过、0 失败**，跳过 19 项私人存档。分级与额外强制验收 **18/18**。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47617320073)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版、交易与重载持久化，其他 BTA6 版本，未抽查客户端语言，以及两条每日奖励译文同时缺失。

</details>

### B-M-274 Localize BTA6 coin flip results by landing side (199)

- [产品 PR #274](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/274) · Head `edc306ba4e9a6d9cd5934591d4f6da6333c5dce8` · 合并 `e65beecf2d167d5f97b09c4500d922dc7fd804dd`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅适配 `playCoin()` 最终表单的 `cf.result` 行。按实际落面 `res` 使用正反面名称，复用英语 `script.lang.str_383` 和西语 `script.lang.str_827` 及各自的面名称旧键。
>
> 外层缺译时整行沿用作者文案，面名称缺译时保留该名称原文。保留色码、换行、相邻输赢金额行、按钮与结算顺序。
>
> 保护已确认的结果及面名称旧键，避免单条缺行时被击杀提示占用或正反面互相认领。新增永久表单回归。中英文日志和网页版号同步至 `2026.12.07-139`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `ec9bc7ffd8f63bac965b26f7aa159f0bec715eee`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组约定转换覆盖 Fresh、双语、仅中文、英西分别缺外层译文。四种历史输入各做两轮原字节回填。另验证英语正面、西语反面各缺译的首轮回填。共 15 组，每组 100/100 个生成 JS 模块通过解析。
>
> 630 组场景、1,785 份最终表单对照通过。覆盖两面各自胜负、调价、筹码不足、无 locale 的英西交叉显示，以及两层回退。旧键归属、各扣款及派奖和统计调用与基线一致。
>
> 专项、分级登记、补丁空白检查已通过。公开套件 **422 通过、0 失败**，跳过 19 项私人存档。分级和额外强制验收 **18/18**，包括 Mandatory 6/6、Compatibility 6/6、Exploratory 3/3，额外强制验收 3/3。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/47755453459)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版、实际交易与重载持久化，其他 BTA6 版本，未抽查的客户端语言，以及多条相关译文同时缺失。

</details>

### B-M-275 Localize BTA6 coin flip settlement amounts (199)

- [产品 PR #275](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/275) · Head `93121cc31feafc07232037d7f075a2a871070753` · 合并 `c938a91299bdc52ce2a183b4acf944f472e70020`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅适配 `playCoin()` 最终表单的输赢金额行。中奖复用 `str_171` / `str_631` 并传入 `fmt(ret)`，输局复用 `str_172` / `str_632` 并传入 `fmt(bet - ret)`。
>
> 保留原 `outcome()` 判定。#274 落面与输赢金额各自决定译文和回退，调价或筹码不足时沿用上一笔实际结果。
>
> 扩充专项。中英文日志及网页版号同步至 `2026.12.08-140`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `e65beecf2d167d5f97b09c4500d922dc7fd804dd`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 专项、分级登记和首轮真实双语回放通过。真实样本共 20 组转换、840 组场景、2,380 份最终表单，每组 100/100 个生成 JS 模块通过解析。四种单条缺译均各经两轮原字节回填；另测试英语落面模板缺译时金额可独立显示。360 组骰子和纸牌共享结果对照通过。公开套件 **422 通过、0 失败**，跳过 19 项私人存档。分级与额外强制验收 **18/18**。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/48039513393)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版、实际交易与重载持久化，其他 BTA6 版本，未抽查客户端语言，多条相关译文同时缺失。

</details>

### B-M-276 Localize BTA6 coin flip payout multiplier (199)

- [产品 PR #276](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/276) · Head `db4e935956d867adc98fc60829c9ec6affa1c171` · 合并 `cf6f5668356b5933320f0c8f748ef1e9556946de`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅适配 `playCoin()` 最终表单的 `pays_x` 行，复用英语 `str_176` 或西语 `str_636`，传入原游戏配置 `CFG.coin.pay` 的倍率。
>
> 赔率行独立回退。保护相邻 `pays` 键、击杀提示、#274 落面、#275 输赢金额、按钮及结算顺序。
>
> 扩充现有抛硬币专项。中英文日志和网页版号同步至 `2026.12.08-141`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `c938a91299bdc52ce2a183b4acf944f472e70020`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组转换，每组 100/100 个生成 JS 模块通过解析。546 组抛硬币回放、1,547 份最终表单及 91 份赛马选项表单通过对照。专项另以 `x3` 验证倍率取自配置。
>
> 英西分别缺译各经两轮原字节回填，`str_176`、`str_636` 仍归 `pays_x`，`str_175`、`str_635` 仍归 `pays`，击杀提示沿用原键。无 locale 的英西交叉显示保留作者语言。
>
> 专项、分级登记及补丁空白检查通过。公开套件 **422 通过、0 失败**，跳过 19 项私人存档。分级与额外强制验收 **18/18**。同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/48061856129)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版、实际交易与重载持久化，其他 BTA6 版本，未抽查客户端语言，同时缺两条赔率译文。

</details>

### B-M-277 Localize BTA6 coin flip balance line (199)

- [产品 PR #277](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/277) · Head `ff7bb88727ff26f1bca071ad5cc98c20aae991dc` · 合并 `026121a071d9bace37e44cf0f9ad6428ad484972`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **改动**
>
> 仅适配 `playCoin()` 最终表单的余额首行，复用英语 `script.lang.str_161` 和西语 `script.lang.str_620`，分别传入原格式化后的筹码和现金。
>
> 保留两种原始 RawMessage 分段的末尾重置码与换行。缺译时仅对应作者语言的余额行回退。赔率、落面、输赢金额和按钮均通过对照。
>
> 扩充抛硬币专项，中英文日志和网页版号同步至 `2026.12.10-142`。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 开发基线 `cf6f5668356b5933320f0c8f748ef1e9556946de`，固定行为基线 `8aa0324d63b4f747d08d00510a66d74deec51ed3`。真实 BTA6 2.7.0 原包 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。
>
> 13 组真实转换，每组 100/100 生成 JS 模块通过解析。覆盖 Fresh、双语、仅中文、英西分别缺一条余额译文，四种历史输入各执行两轮原字节回填。
>
> 546 组抛硬币回放、1,547 份最终表单及 182 份老虎机和幸运轮盘共享余额表单通过对照，另核对 91 份赛马选项。首屏筹码 `$1,000`，胜局后 `$1,005`，现金均为 `$200`。旧键及击杀提示 `str_1002` 归属稳定。完整历史输入的语言文件逐字节一致。
>
> 专项、分级登记和补丁空白检查通过。公开套件 **422 通过、0 失败**，跳过 19 项私人存档。分级和额外强制验收 **18/18**，同一 Head 的 GitHub CI 通过。[GitHub CI](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/48527448224)
>
> **UNCOVERED**
>
> Minecraft 基岩版实机排版、实际交易与重载持久化，其他 BTA6 版本，未抽查客户端语言，两条余额译文同时缺失。译文缺少末尾重置码时，余额沿用原显示。

</details>

### B-M-278 修复精通指南动态射程和伤害主题漏译 (176)

- [产品 PR #278](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/278) · Head `413d59e73b6d95fb3f429b56c2580b8001b80031` · 合并 `b87b2e255c2456388c1e219d558a6902f73b6710`
- 直接修复 [#176](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/176)（已关闭）

> 基线：4d1acf048980f0c91c1547b2839f88ec91b381bc；开发前 main 026121a071d9bace37e44cf0f9ad6428ad484972。
>
> 升级工厂只接受字面量标签，导致 statContext 截取的模板主题留在 fmt_31 的 text 中。限定单参数顶层 profile、直接字面量调用、upgrades 返回结构及参数与 stat 对应的模板；沿用首项和跨文件延迟登记，不改升级表达式。
>
> Compound V 19.1.819 原包 202f534c16a8235a3819a451b3947fd5ee4bb6c2b20544664de1866d6c64f7af；历史包 68fb73d733d0d52d3017c019b55780a5ff570061b196c58b07c9cf6d0b45b4f4。固定基线、main、候选各运行 fresh、双语、仅中文；9 × 470 个 JS 通过 Acorn。按模式剔除两个新增 topic 键后，BP/RP 中英文行内容与顺序一致。Node 回放真实 laserFuelProfile、statContext 及 M，射程/伤害从纯文本变为嵌套翻译，数值及外层键不变。
>
> 公开 425 通过、0 失败、19 私人存档跳过；分级检查和验收 18/18；diff --check 通过。UNCOVERED：Minecraft 实机。独立只读复审 PASS，Head 413d59e73b6d95fb3f429b56c2580b8001b80031，同头 Tests 48996182889 成功。反向加载回放通过，fuelUse 不变，无 P0/P1。P2：同名参数遮蔽造成多个候选时可能保守漏提，实际包未触发。

### B-M-279 修复精通指南动态属性标签漏译 (175)

- [产品 PR #279](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/279) · Head `4a73e00628bbc09486adc35feabae266b65893a9` · 合并 `4d9ab8a7765a5353d9ea4af8431d7313aafb58de`
- 直接修复 [#175](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/175)（已关闭）

> 固定基线 4d1acf048980f0c91c1547b2839f88ec91b381bc；开发主线 b87b2e255c2456388c1e219d558a6902f73b6710。展示标签由同包 guide 的 names[key] ?? words(key) 生成，不是说明表的 suffix。只登记已确认的 directions 属性，要求同目录展示路径、数值 base 以及升级项，原始 stat/idStat、计算和脚本均不改写。
>
> Compound V 19.1.819 原包 202f534c16a8235a3819a451b3947fd5ee4bb6c2b20544664de1866d6c64f7af；历史包 68fb73d733d0d52d3017c019b55780a5ff570061b196c58b07c9cf6d0b45b4f4。Fresh、双语、仅中文各 470 JS 解析通过。对照固定基线、主线（#278 同树）与候选，除上轮两个 topic 及本轮新 statLabel 外，BP/RP 语言文件无字节变化。真实 settingLine、原始升级配置及生成 M 回放：1/3/5 数值不变，真实相邻说明和换行保留。合成未登记的相邻英文可能被既有折行逻辑拼接，非本包真实说明。
>
> 公开 428 通过、0 失败、19 私人存档跳过；分级检查、18/18 验收和 diff --check 通过。Minecraft 实机 UNCOVERED。独立复审 PASS，Head 4a73e00628bbc09486adc35feabae266b65893a9，同头 Tests 48996846628 成功。9 次实际数值回放、7 类非目标载荷与三模式语言字节验证通过。P3：单独同文 Directions 可命中新键，未见真实冲突。

### B-M-280 修复分页后最大能力提示回退英文 (177)

- [产品 PR #280](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/280) · Head `38bfedf21f7e29cfbab6ef859c68b2957ef292fe` · 合并 `39726a89e9a2d4c0311ee8c5ed5f7e7cce7a50f9`
- 直接修复 [#177](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/177)（已关闭）

> 固定行为基线 4d1acf048980f0c91c1547b2839f88ec91b381bc；开发主线 4d9ab8a7765a5353d9ea4af8431d7313aafb58de。62 列分页后，姓名被计为残留导致拒绝整句。仅对已登记的完整来源模板保护姓名，检查双参数、列宽、断点及反向还原一致；无全局阈值变更。新增同文姓名与非目标反例。
>
> Compound V 19.1.819 原包 202f534c16a8235a3819a451b3947fd5ee4bb6c2b20544664de1866d6c64f7af；历史包 68fb73d733d0d52d3017c019b55780a5ff570061b196c58b07c9cf6d0b45b4f4。固定基线和开发主线均复现。Fresh、双语、仅中文各 470 JS 解析，BP/RP 语言字节及留存 6 个 JS 运行时以外内容与开发主线一致。真实 notice 模板、buildBody、powerUiPages、M 回放共 36 项，包含英中、空格、数字、与已有词条同名等；保留姓名和上限两个参数。
>
> 公开 433 通过、0 失败、19 私人存档跳过；分级检查、18/18 验收和 diff --check 通过。Minecraft 实机 UNCOVERED。独立复审 PASS，Head 38bfedf21f7e29cfbab6ef859c68b2957ef292fe，Tests 48997557095 成功。独立 13 姓名 × 3 上限从 3/39 提升到 39/39。P3：其他排版和不同模板保守回退。

### B-M-281 提取成就弹窗组合表达式中的静态标题 (174)

- [产品 PR #281](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/281) · Head `a05513077cba3cbf2daee5637b2366839c4b150a` · 合并 `57b455fd0c399e7314e19a3262e674568047a8b9`
- 直接修复 [#174](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/174)（已关闭）

> 固定基线 4d1acf048980f0c91c1547b2839f88ec91b381bc；开发主线 39726a89e9a2d4c0311ee8c5ed5f7e7cce7a50f9。普通 UI 表达式过滤会跳过含变量的整个标签。仅识别 HUD 成就卡片 head 的静态带格式标题，通过带空格边界的 %key 和 localize 引用；不改 $tcat、其他表达式、ACHT/ACHM 或定宽切片。
>
> JJK 1.0.0 原包 474f39ee85bdf71a50858d9a1e8c67c192bfeb2e44780ac7a2721213b0efda9e。固定基线、开发主线及候选各 fresh/双语/仅中文（历史为固定基线产物加标记译文，非用户历史包），每组 75 JS 解析。与主线相比只改 HUD 两个字段和 RP 英中各一新键，双语模式自动追加标准分段头，所有旧行原样。Node 校验类别拼接边界、其他 JSON 和 JS 哈希。Minecraft 实机 %key 渲染、排版和多人时序 UNCOVERED。
>
> 公开 437 通过、0 失败、19 私人存档跳过；分级检查、18/18 验收和 diff --check 通过。独立复审 PASS，Head a05513077cba3cbf2daee5637b2366839c4b150a，Tests 48998220910 成功。独立生成 pack 回放 1/2/3 槽为 78/226/226 字节，各分类 24 字节，无新增 P0/P1/P2。

### B-M-282 修复学生证 EXP、成就分类与截断摘要漏译 (172)

- [产品 PR #282](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/282) · Head `8f8e1d32413baf06c9cb2cddbcb3d16b25f579d7` · 合并 `bd5b9fa558ef56ffdedc4080770f8aa032d4fa8e`
- 直接修复 [#172](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/172)（已关闭）

> 固定基线 4d1acf048980f0c91c1547b2839f88ec91b381bc；开发主线 57b455fd0c399e7314e19a3262e674568047a8b9。G:/C: 路由整体过滤，A:/L: 先截英文导致无法命中完整译文。限定脚本和已识别的 ActionFormData 模板，在原提取完成后按槽拼接；沿用 EXP、等级、分类和标题键。RawMessage 不能在客户端裁剪译文，所以 41 个静态成就按 ID 新建独立摘要键。首次按各语言完整提示或首行生成，超过 30 字符截 29 加省略号，保留用户已有摘要。后续改单独的详情不会覆盖已有摘要，需同步编辑摘要；动态角色仍走原回退。
>
> JJK 1.0.0 原包 474f39ee85bdf71a50858d9a1e8c67c192bfeb2e44780ac7a2721213b0efda9e。固定基线和开发主线复现；fresh/双语/仅中文（历史是固定基线生成的标记译文，非用户真实译文）每组 75 JS 解析。真实按钮参数 VM 回放每组 135：21 分类计数、82 静态完成/锁定、18 动态角色、14 等级边界及图标；仅目标脚本与 RP 英中语言文件改变，已有键值和顺序不变。双语、仅中文连续回填两轮，41 个摘要稳定；仅中文再生成英文时原有 Progress 顺序变化在开发前同样复现，剔除新键后与主线再回填一致。
>
> 公开 442 通过、0 失败、19 私人存档跳过；分级检查、18/18 验收和 diff --check 通过。Minecraft 客户端槽位、字体及布局 UNCOVERED。独立只读复审 PASS。Head 8f8e1d32413baf06c9cb2cddbcb3d16b25f579d7，Tests 48999488627 成功；独立 VM 对照 288/288，两个历史模式各 41/41 摘要正确，未发现新增 P0/P1/P2。P3：作者改变表达式形态后保守回退，手改摘要优先。

### B-M-283 Cover grouped conditional prefixes in form bodies (214)

- [产品 PR #283](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/283) · Head `1803f877db21540723a27157c7240d8458866d89` · 合并 `6ede7efc2776a1fa39d8994b397cf16ad9377767`
- 直接修复 [#214](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/214)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现及范围**
>
> 独立进程转换 Brainrot Heist 原包（SHA-256 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`），自动源语言，en_US / zh_CN，不拆行，tellraw。固定基线及 `ee90b47^` 均在收藏详情的 ui.js 834:286 解析失败。Acorn 的条件表达式区间不含外括号，用末尾操作数的 end 会丢掉右括号。`ee90b47`（#188 的修复）、报告引用的 `a33c17c` 和本次主线均可解析，未能在隔离的 a33c17c 复现旧报告的失败。
>
> 本次只补回归，无生产、版本和缓存变化。#188 测试覆盖带括号的首项，本测试补齐末项，验证生成模块、表单实际调用、两条分支、颜色、换行、金额参数及顺序。新测试在固定基线报语法错。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> 公开 443 通过、0 失败，19 个私人存档跳过。分级检查及扩展验收 9/6/3 均通过，git diff --check 通过。
>
> 原包 fresh、双语及仅中文回填各三轮，共 7 组，Acorn 解析 84/84。使用固定基线导出并为正文与出售按钮设置中文标记，没有冒充用户历史译文。每轮只把导出 lang 放回原包。fresh 的四份 lang 与固定基线逐字节相同，215 份产物与开发前主线一致。
>
> Node 使用真实配置、价格、加成、出售函数及生成的 openItem，对照未转换脚本，20 种收藏 × 4 种变异状态 × 2 档加成 × 2 种占用状态 × 7 组 = 2240。正文五参数、按钮、金额、颜色、状态及副作用调用一致，标记译文命中。该表单没有独立税率字段。
>
> UNCOVERED：Minecraft 排版、真实交易和存档持久化。
>
> 开发前主线 `bd5b9fa558ef56ffdedc4080770f8aa032d4fa8e`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `1803f877db21540723a27157c7240d8458866d89`
>
> **复核**
>
> **PASS**。复读完整差异，只有既有测试入口和拼接测试模块发生变化，原断言保留。复跑 #188、#214，并用独立 V8 模块解析复核 84 个输出，检查两类回填三轮语言文件逐字节稳定。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49000982632) 已通过，候选树 `4c404af5cff9e6cae6dc932c16f7ccf4a0a7cb6f` 与本地核验版本一致。

</details>

### B-M-284 Respect per-pack Script API versions and reuse quest lore keys (195)

- [产品 PR #284](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/284) · Head `5705369be8debbe05e25b8331c044de80fc2adb7` · 合并 `022e588522e6f41fd63db05fb50640c8d92c64b1`
- 直接修复 [#195](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/195)（已关闭）

> **修复**
>
> `@minecraft/server` 版本数组此前被字符串化成逗号分隔值，导致新版 setLore 与 getLore 走旧版处理。按行为包单独解析三段非负整数版本，保留已有字符串及 beta 路径。数组版本的模板先按旧顺序登记，再复用已有格式键改写显示处，避免直接启用时把 `script.quest_events.fmt` 换成 `.lore` 而遗失旧中文。未改通用匹配规则、任务条件或原包数据。版本 2026.12.13-148。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> Ultimate Pale Garden 1.0.5，SHA-256 `f5d9f5120abdcae55628d7afa6103e7c653fd7f8d1736e49a28bbbbb0f535d84`。世界入口，在固定基线和主线复现。实际有 11 个导入房间和一个未导入模板，另在隔离环境加载模板登记。
>
> 原模板 fresh 加双语、仅中文两种回填各三轮。标记译文取自固定基线导出的 12 个房间键和 1 个格式键，每轮将上一轮 lang 原样放回原包。385/385 模块通过 Acorn，fresh 六份 lang 与固定基线和主线逐字节一致。对照主线只改变任务和掉落脚本，另有生成世界 RP 的随机 UUID。物品原有 lore 和 Quest Log 路由保持。
>
> 数组 [2,10,0] 和内存等价 2.10.0 都生成 RawMessage，保留各自原键。两条版本路径合计 8 组，Node 直接执行实际发放、两种重置及两种实体掉落写入和四个离房/重置读回条件。480 次写入、1920 次读回、1536 次旧物品及负对照检查通过。
>
> 灵魂工艺 1.15.0 样本 `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75` 的 3842 份输出逐字节不变。新增门槛、混合行为包、无效版本及旧物品回归。公开 446 通过、0 失败，19 个私人存档跳过，分级与扩展验收 9/6/3 全通过，git diff --check 通过。
>
> UNCOVERED：Minecraft 实际渲染、物品落盘与重载、多人交互。
>
> 开发前主线 `6ede7efc2776a1fa39d8994b397cf16ad9377767`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `5705369be8debbe05e25b8331c044de80fc2adb7`
>
> **复核**
>
> **PASS**。只读复查全部 7 个文件及脚本调用链。独立按正反顺序组合三个不同行为包并切换运行时，12 种情形均保留版本边界和原文身份。用 V8 解析开发前输出与 8 组对照的全部 495 个模块。核对自动生成 RP 的 UUID 与存档登记一一匹配，去除随机 UUID 后清单相同。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49001859762) 已通过，候选树 `021f3ebff15511b4cc93d0445f28738c37ca49c5` 与本地核验版本一致。

</details>

### B-M-285 Preserve dynamic translation keys pushed into raw text arrays (189)

- [产品 PR #285](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/285) · Head `c2c5c76a86a515cb69eab2ec616a404742a980db` · 合并 `c8ca943e6748ba20ab2e9d0be0924682365bfa47`
- 直接修复 [#189](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/189)（已关闭）

> **根因与改动**
>
> 单属性对象在 push / unshift 时被统一按显示语句拆分，键模板由此变成 text 与运行时参数。对 translate 字段沿用既有键模板判定，保持完整节点及源表达式。普通显示语句仍使用原分支。无全局匹配或行号调整。版本 2026.12.13-149。
>
> **样本与验收**
>
> Stonefactory 模板 `4632d6be2f4c721e3461ac9ebb21d610fb625ea392cbfe2aa070c6233c6e79e2`，完整世界入口。Adrift 模板 `8d94bd879df8fb83b63c04df878f71e073997d7c401c2fbba27d674b262cffae` 缺少 db，固定基线和主线均无法打开整份存档，按 Issue 合同核对实际内嵌 BP/RP。
>
> 在固定基线及当前主线复现。各跑原始输入、双语与仅中文标记回填各两轮，原脚本不替换，合计 10 组、25 个生成模块均可解析。标记覆盖 117 + 65 条既有 RP 正文。Fresh 语言文件逐字节保持，逐处逆向核对差异，7 处 push 之外的正文、标题、screen.quest_book 路由、非目标文件不变。
>
> Node 回放三类书在独立及合并脚本内的实际循环，共 1495 条。原有分隔符、顺序、参数求值次数、每条唯一 translate、对应原文和回填译文符合预期。新增 push/unshift 和伪 translate 负对照。
>
> 公开 448 通过，0 失败，19 项私人存档跳过。分级与扩展验收 9/6/3。git diff --check 通过。另跑 Bedrock Reimagined 真实回归，词典 4744/4744、event-entity、短变量、译文回填通过。ASCII HUD 未识别到包文字，按测试定义 UNCOVERED，退出码 2。
>
> UNCOVERED：Minecraft 书本排版、翻页及 Adrift 完整存档。
>
> 开发前主线 `022e588522e6f41fd63db05fb50640c8d92c64b1`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c2c5c76a86a515cb69eab2ec616a404742a980db`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。逐文件复查补丁。另用 V8 和 AST 独立检查 25 个模块，35 个目标位置均是单参数 translate 节点且各保留两个动态表达式。5 个 screen.quest_book 分类后缀在主线和候选 5 组运行时均保持原值。Bedrock Reimagined 专项与主线五项检查结果逐项相同，ASCII HUD 两侧均为 0 个可识别包，保留 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49002406184) 已通过，候选树 `1501ed712f997b7a9053bc3781ce5248ce92528e` 与本地核验版本一致。

</details>

### B-M-286 Keep active indexed language tables out of generated translations (222)

- [产品 PR #286](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/286) · Head `c43afadadcf594aff49a280ce11993c35f69bf38` · 合并 `3430327cd7620fda11f169d37e660de16ab90439`
- 直接修复 [#222](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/222)（已关闭）

> **范围与兼容性**
>
> 纯数据语言模块曾作为普通脚本逐行提取。仅在 manifest 入口、六个导入、tr / xl 的调用、索引关系、纯数组类型与行数均匹配时隔离。保留六份数据原字节和原分配顺序，仅删去本轮无其他使用方的待导出项，旧文件内的既有行保留。共享行跟随使用脚本进入工作表。双语按同系列原文匹配，只有译文时按完整数组位置恢复，跳过空位且不猜相邻行。该包内修复已认领系列首键后同名实体抢占以及换行再认领。
>
> **实际验证**
>
> DeathNote v6.0，SHA-256 `1f005450f646dd6f44a3f3c7a0e65b71e252eda56930b60d34194c16a540bac4`。固定基线和开发前主线均有 52,706 条词库键。fresh 主 RP 英文 70,049 → 18,608，各语种保留有外部使用者的 1,265 条，工作表 70,067 → 18,626 行（9,557,615 → 3,118,385 字节）。原有 13 份 lang 值保留，五个独立语言 RP 均无新增词库键。24 个非词库脚本与开发前 fresh 相同。
>
> 原包、旧全量与精简输出各双语 / 仅中文，以及两种缺行输入，合计 7 组真实原脚本转换，210 个 JS 解析通过。回填采用导出文件加测试标记，非用户译文。旧全量 51,441 条专用行保留在已有文件，不复制给新语种。共享译文、同名角色、两条带换行的泰文和引用保持归属，删去一条共享译文仅该行回退。
>
> Node 逐组回放原始及生成的 tr、5 组实际切换脚本、超时与非法语言回退。加入常规脚本及不完整词库反例。公开 452 通过 / 0 失败 / 19 私人存档跳过，分级与强制验收 9+6+3，diff --check 通过。
>
> 版本 2026.12.13-150。UNCOVERED 为 Minecraft 实机切换、多客户端显示、跨版本且仅有译文时作者重新排列词库。
>
> 开发前主线 `c8ca943e6748ba20ab2e9d0be0924682365bfa47`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c43afadadcf594aff49a280ce11993c35f69bf38`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。重新从远端取回并逐文件检查，入口与六份纯数组必须同时匹配，截短、无消费及错位双语输入的反例均守住边界。独立 V8 解析 7 × 30 个模块，逐个与归档中的 6 份数据原件及修改前 24 个非词库脚本校验字节。各组工作表键集合与外部脚本实际引用的 1,265 项相等，逐行核对旧中文和缺行回退，无新增阻断问题。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49004311504) 已通过，候选树 `3770815887fb74389ba7b3ab6dbd2528c0b2cdf1` 与本地核验版本一致。

</details>

### B-M-288 Localize the skill tail and fixed-width roulette in the title HUD (173)

- [产品 PR #288](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/288) · Head `573441f06fce6de92179309e8f884e164fcbb276` · 合并 `7948a8caceb1f8c19f2dd07a6b58ec499a701382`
- 直接修复 [#173](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/173)（已关闭） · 关联追踪 [#222](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/222)（已关闭）、[#287](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/287)（已关闭）

> **根因与范围**
>
> JKHUD 整条协议被保护，技能与轮盘也就没能使用已提取的译文。仅在生产脚本、setTitle 及配对 RP 的 310/346/605 切片同时匹配时处理。缓存仍存原文，发送处用已登记名称、冷却原串和两个独立的消耗模板渲染技能尾段，补提临时状态前缀。轮盘从原有名称译文生成每种语言的 36 字节居中显示行，缺译保留原槽，不依赖玩家 locale。保留技能、体术及上游共享名称的原系列，避免回填时错认同名物品和相邻译文。
>
> **样本与验证**
>
> 咒术回战 1.0.0 原包 SHA-256 `474f39ee85bdf71a50858d9a1e8c67c192bfeb2e44780ac7a2721213b0efda9e`。另对照 Issue 指定 `4d1acf048980f0c91c1547b2839f88ec91b381bc`，以其导出的语言文件加 154 条测试标记（非用户译文）回填原脚本。原主线 setTitle 发出整段英文。fresh 的 2,818 个 RP 旧键值不变，仅新增动态前缀；除 ce_gauge 和 RP 两个 lang 外所有文件字节相同。
>
> fresh、双语和仅中文及各两轮原字节再回填、两组删除 4 条目标行，9 × 75 JS 解析。完整回填标记 154/154，缺行各 150/150。16 个轮盘名称与特殊提示，长中文和四字节字符均按原字段裁切。双语及仅中文最终两轮整包哈希表稳定。
>
> 实际生命周期分支、rouletteFields、jfix、标题循环与定时器 Node 回放，4,986 次中英文显示对照。覆盖 101 种技能名、3 种体术、10 种召唤名、临时改名、零值与非数值消耗、未知名、状态附文、重复抑制和重发。实测偏移 310–346、605 后，前后控制串及缓存保持一致。
>
> 公开 456 通过 / 0 失败，19 私人存档跳过；分级及强制验收 9+6+3 通过，diff --check 通过。版本 2026.12.13-151。
>
> 另有 18 个非目标键在开发前与候选中均会改认物品或实体，已分开登记 #287。UNCOVERED 为 Minecraft 实机标题排版、客户端字体、实际多人刷新与切换。
>
> 开发前主线 `3430327cd7620fda11f169d37e660de16ab90439`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `573441f06fce6de92179309e8f884e164fcbb276`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。从远端重新取回并核对代码、前置条件和回退路径。独立 V8 解析 675 个模块，反查固定旧版的 1,062 个名称绑定，使用样本自身的 rbytes 重新计算 132 个译文槽，字节完全一致。剥离运行时后 ce_gauge 的差异仅在 setTitle 的显示入参，缓存、刷新和技能逻辑未改，末两轮所有文件哈希一致。另复测 #222 的仅中文回填，822 个输出文件与修复前一致。未发现新增阻断项。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49005858395) 已通过，候选树 `e20bdcc362d459d451167aebc703b5ebf4781cdc` 与本地核验版本一致。

</details>

### B-M-289 Preserve independent HUD and script keys when reusing name tables (287)

- [产品 PR #289](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/289) · Head `50e70cb654ab96036896270c57d919b6fcf99c43` · 合并 `80172cbdba5f994d701112639b508115cacd6b2a`
- 直接修复 [#287](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/287)（已关闭） · 关联追踪 [#173](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/173)（已关闭）、[#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **归属与范围**
>
> 回填时首次生成的物品和实体名称成为候选，同时复用系列首键没有占用 entries，后续脚本名称会转认物品键。仅对已识别 JKHUD 的 BP 脚本及对应的 hud_screen 恢复原包名称查找边界，保留作者原有别名；两组角色词按原序列对照，缺行时不抢相邻角色的译文。无游戏逻辑改动。关联 #205 的独立案例。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 咒术回战 1.0.0，SHA-256 `474f39ee85bdf71a50858d9a1e8c67c192bfeb2e44780ac7a2721213b0efda9e`。基于 `4d1acf048980f0c91c1547b2839f88ec91b381bc` 的 fresh 语言文件附加测试标记。该版本、固定对照和开发前主线均在双语和仅中文下丢失 18/18 个标记，候选 18/18 恢复，保留 24 个同名物品、实体及方块的独立译文。
>
> 19 组真实原脚本转换，fresh、双语与仅中文各三次（后两次原字节重填）及两种语言模式各六组删行。共 1,425 个模块解析，46,550 个逐文件运行时文字登记与 fresh 相同。实际执行 slot_swap 的两个动作栏分支，114 次显示与切换，对照道具同步、状态、音效、按住不重复触发、错误槽位和权限条件。38 个 UI 标签对应原键，末两轮输出文件全部哈希一致。独立删行覆盖全部 18 个历史身份。另用 #173 的 154 个标记双语与仅中文复测 1,108 次。
>
> 旧主线新增专项可复现，候选公开 460/0、19 私人存档跳过，9+6+3 分级与验收通过，diff --check 通过。fresh 整包哈希表与父版本相同。版本 2026.12.13-152。
>
> UNCOVERED 为真实 Minecraft 客户端渲染、设备输入与多人同步。
>
> 开发前主线 `7948a8caceb1f8c19f2dd07a6b58ec499a701382`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `50e70cb654ab96036896270c57d919b6fcf99c43`
>
> **复核**
>
> **PASS**。从远端重取差异，确认名称索引仅在匹配 HUD 的 BP 脚本与该 UI 上过滤上次生成的名称，作者别名及其他包不受影响。V8 独立复核 1,425 份 JS，全部与修复前 fresh 对应脚本逐字节相同。按实际删行输入逐条核对 756 个语言键值，含预期原文回退。另以相同 42 条标记复跑父版，确认仅中文输入相对 fresh 的方块、物品和 BP 语言声明差异原已存在。无新增阻断项。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49006540626) 已通过，候选树 `3f5361d8c284d56599c1fdc2f3f880a8ae4d680f` 与本地核验版本一致。

</details>

### B-M-291 Fill localized metadata for behavior packs and world templates (193)

- [产品 PR #291](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/291) · Head `ab8e4815f6cfdaa531088372e85460c35e4c2752` · 合并 `78a0332cb9f202a2609408a3a6b8aae99cbd0cb5`
- 直接修复 [#193](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/193)（已关闭）、[#215](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/215)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#290](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/290)（已关闭）

> **范围**
>
> 已有引用被 processManifest 保留，但 BP 没有新条目时整个语言写入被跳过，完整存档的模板根也在内嵌包集合之外。现在只从本包解析两个头部引用，为缺失的目标语言附加行和声明，保留已有值、注释、标识与内容密钥。模板根单独处理，不在世界 pack 集合内重排。支持自定义键及关闭补全。原文仅作为缺译时的待译值。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实验证**
>
> 资源蜜蜂、冒险工艺、灵魂工艺、地穴王国、更多生物、安防工艺、星际穿越；石界与终焉之苍园走完整存档入口，漂泊世界缺 db，按应用实际判断走附加包入口。十份原包 13 处 BP/模板根在固定和开发前基线均无中文，候选全部补齐。两种语言模式分别给 BP、RP、模板根整份或仅名称标记回填，65 处包级核验通过，原清单、UUID、源文件及 contentKey 原字节未改。星际穿越原包 SHA-256 `796e8a1f963b1d914296e5a2cab1d9b14f011b33d21466e872db97234c20cee2`。
>
> 加上 BTA6 Original.BTA.mcworld 与脑腐劫案，共 12 次 fresh、44 次真实回填、1,280 个 JS 解析。数据库、level.dat 及非目标脚本与父版一致；新建翻译包随机 UUID 与登记配套核查。BTA6 的 71 个 BP 游戏键全在 RP 中，31 项原值不同，保持 RP 自己的值。固定版 BTA6 ball/items.js 与脑腐劫案 ui.js 存在 #188 语法错误，仅作数据对照。
>
> 公开测试 465 通过 / 0 失败，19 项私人存档跳过。9+6+3 分级及验收、diff --check 通过。版本 2026.12.13-153。
>
> **215 观察结论**
>
> 脑腐劫案（SHA-256 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`）的 5 个明确物品引用与 21 组两端同 ID 实体全部对应 RP 既有键，BP 独占数为零。另用 26 条独立标记重跑双语和仅中文各两轮，104/104 保留且 RP 声明中文。参照 [物品显示名](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/itemreference/examples/itemcomponents/minecraft_display_name?view=minecraft-bedrock-stable) 与 [实体语言文件](https://learn.microsoft.com/en-us/minecraft/creator/documents/introductiontoaddentity?view=minecraft-bedrock-stable) 的消费方式，保留 BP 只写元数据，不重复复制。收藏菜单 20 个脚本旧键的另一个问题已独立复现并登记 #290。
>
> UNCOVERED 包括 Minecraft 客户端包列表、实体与物品实机显示、世界重载及跨设备表现。
>
> 开发前主线 `80172cbdba5f994d701112639b508115cacd6b2a`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `ab8e4815f6cfdaa531088372e85460c35e4c2752`
>
> **复核**
>
> **PASS**。按远端提交重新核对本包查找、元数据边界、已有译文、开关和模板入口。独立 V8 解析 1,280 个模块，127 份既有清单、45 个首次转换世界级数据文件与父版输出一致，71 份 BP/根目标文件只含规定字段且已声明中文。#215 另以 RP 实体名标记执行生成 openItem，4 组 1,280 次标题正确取到对应译文，未发现 BP 独占路径。#290 的脚本独立译文是不同输入。无新增阻断问题。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49007755937) 已通过，候选树 `afdc1a5ddb5b1d8ff8a68e6e72fb8b0e0a165c5e` 与本地核验版本一致。

</details>

### B-M-292 Preserve independent collection labels on history imports (290)

- [产品 PR #292](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/292) · Head `fcf58f9bea692c8433e66033c2bd1a151ef2ecf0` · 合并 `2fc887249c15693322a0276e57e3bafbb014e96c`
- 直接修复 [#290](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/290)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）、[#215](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/215)（已关闭）、[#216](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/216)（已关闭）、[#217](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/217)（已关闭）

> **原因与范围**
>
> 关联 #205、#215。角色表中的稀有度、名称与说明共享脚本系列，回填时已有首行的认领路径改变，后续名称被同文实体截走。原始脚本中配置表、ID 顺序、生成实体与收藏详情三个入口都匹配且能确定 RP 时，复用带空位的顺序认领。只有对应 ID 的实体英文也匹配、脚本无独立译文且实体有译名时，转用该实体显示键。原游戏表、销售分支和通用名称匹配逻辑不改。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **证据**
>
> 脑腐劫案 SHA-256 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`。开发前双语及仅中文各 0/320 个标题保留独立标记。固定基线也丢失 20 行，但 #188 导致 ui.js 无法执行，未计作回放。
>
> 原包首次转换全 215 文件与开发前相同。仅脚本、仅实体、两者均译、缺 3 个脚本键、混合缺行、旧版只有实体各做双语和仅中文三轮，以原始脚本加前轮实际输出回填。37 组、444 个 JS 解析通过，12 条回填路径各轮输出文件哈希一致。标记均为本地构造。
>
> Node 执行生成 openItem 与原包对照，20 角色、4 变体、2 加成、忙碌/出售共 11,840 次。7,104 次显示独立标记，4,128 次沿用实体译名，608 次为原文，全部匹配预期。按钮、收入、售价、余额、移除与提示顺序一致，3,760 次已有配置及名称行核对通过。
>
> 3 项永久回归，旧主线失败 2 项。公开 468 通过，0 失败，19 项私人存档跳过。9+6+3 分级与验收及 diff --check 通过。版本 2026.12.13-154。
>
> UNCOVERED 包括 Minecraft 表单布局、多人并发和实际交易入账。#216 与 #217 独立跟踪。
>
> 开发前主线 `78a0332cb9f202a2609408a3a6b8aae99cbd0cb5`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `fcf58f9bea692c8433e66033c2bd1a151ef2ecf0`
>
> **复核**
>
> **PASS**。按远端提交重新检查表结构、脚本键顺序、实体回退、非目标分支和测试增量。独立用 V8 解析 444 个模块，链接原生 ES 模块并通过 openCollection 执行稀疏槽位第二个按钮、进入详情、返回列表，37 组共 2,960 条路径逐条核对名称、图标、索引和状态，全部与预期一致。名称选择针对已识别结构和原包加语言文件的工作流，未发现新增阻断项。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49008602233) 已通过，候选树 `22431b29e9bfc3063067af6ff745d006cff9814d` 与本地核验版本一致。

</details>

### B-M-293 Translate lock states and event names at the action bar call (217)

- [产品 PR #293](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/293) · Head `4a5c6a4a3ab5c7a07acc36533493a38d871d63d0` · 合并 `dc50ec15ddd80e9f8f44fc9dc6405f237117dd4a`
- 直接修复 [#217](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/217)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）、[#216](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/216)（已关闭）

> **消费点**
>
> 脑腐劫案在 hud 内把金额、收益、栏位、锁定状态、活动拼成一个字符串，U.bar 只能拿整行查词。单独交给它的三个状态都能命中，拼完后一个也命不中。现在核实同目录 util.js 的 bar 确实直传 setActionBar、原 hud 结构和活动字段均匹配，才将状态、活动名分别交给运行时。数字前半段仍用作者原表达式，活动仍按原条件计算，不改共享运行时、译文分配、冻结或携带分支。需要字符串的包装器以及关闭注入不改写。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实验证**
>
> 原包 SHA-256 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`。固定版本和开发前主线均有三个状态键及四个活动名，固定版 ui.js 因 #188 不能链接整个包，固定版仅作静态对照。
>
> 两版各 23 组。原包，双语、仅中文各三轮，另分别删除锁定、冷却、就绪、一个活动名，对两种输入各两轮。每轮从原脚本及上轮实际语言文件转换。译文为本地标记。候选 276 个 JS 均能解析，每组全部文件仅 main.js 与对应父版不同。
>
> 用 Node 链接真实模块执行 hud，经 U.bar 捕获 setActionBar。4,830 个状态、3,864 个活动名、1,008 个缺行字段全部符合预期，英文还原与原包一致。对照含不同数量、收益倍率、倒计时边界、大额余额、携带分支和范围外玩家。92 个携带/单独状态载荷未变。
>
> 3 项永久回归，父版失败 2 项。公开 471 通过、0 失败，19 项私人存档跳过。分级及额外验收 9+6+3 与 diff --check 通过。版本 2026.12.13-155。
>
> UNCOVERED 包括 Minecraft 实机颜色、刷新时序、多人和不同客户端表现。#216 聊天前缀及 #203 纯文本另行处理。
>
> 开发前主线 `2fc887249c15693322a0276e57e3bafbb014e96c`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `4a5c6a4a3ab5c7a07acc36533493a38d871d63d0`
>
> **复核**
>
> **PASS**。按远端版本重新核对完整差异、实参结构、脚本注入开关和表单外调用。独立链接实际模块，启用内存中的就绪状态，走 system.runInterval 注册的 loop。23 组各 6 个玩家桩，345 次相邻 tick 回调、460 次发送（其中冻结 115 次）均沿用原时点和接收者，范围外或无数据不发送。三个状态与冻结键正确，英文、活动结束与原包一致。无新增阻断项。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49009280352) 已通过，候选树 `7bc871a4f9fdacfa4c5e857b3c322be8a6ae62dc` 与本地核验版本一致。

</details>

### B-M-295 Keep branded chat colors and protect player name arguments (216, 294)

- [产品 PR #295](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/295) · Head `51b4329a54312cce137e827d327c4e6b501f4bdb` · 合并 `e2be5d8f661682df22bb716c3a9169ba78d0b85c`
- 直接修复 [#216](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/216)（已关闭）、[#294](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/294)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **范围与取舍**
>
> 原脚本的静态 § 常量曾被当成四个独立参数。旧参数齐全时单独显示正确，但聊天拼接后，解锁、现金等完整消息在两种回填输入下都未命中。识别对应导出常量和成对的 say/tell 发送函数。首次转换沿用原键 script.util.fmt 并保留完整颜色段，检测到旧格式继续发送四个 §。原整句优先，未命中才拆前缀和正文。
>
> #294 为本轮新复现的同一路径。玩家名若与变体或活动同名，旧版会递归翻译玩家名。根据原表达式把 p.name、victim.n 与释放基地回复的规范化姓名作为纯文本传参，仍复用整句键及其他参数。仅在已核实对应本地包装器的三个脚本启用，不改公共运行时、金额、玩家查找和事件逻辑。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实验证**
>
> 脑腐劫案 SHA-256 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`。固定基线有相同四参数模板，#188 阻止整包链接，未当作运行通过。开发前生成物复现欢迎、加入与再次进入三条重名错误。
>
> 主线与候选各 31 组。首次转换，旧四参数、新静态、两者分别缺前缀及缺正文共 5 种输入，双语/仅中文各三轮原脚本加前轮语言文件回填。标记为本地构造，672 个已有标记行保留。候选 372 个 JS 解析通过，完整旧版回填的语言文件与父版相同。
>
> Node ES 模块回放 496 条聊天消息、1,488 条进入/命令回复，以及 7,440 次买入/交付/失主离开/退回场景的 13,392 条聊天。原文、品牌、颜色、间隔、四种变体、双方姓名、角色和回退均与预期一致。12 类姓名含 Gold、GOLD RUSH、lock ready。另核对状态、移除、声音和事件顺序等 34,999 条记录。
>
> 新增 5 项回归，父版均失败。公开 476 通过、0 失败，19 项私人存档跳过。分级和验收 9+6+3 通过，diff --check 通过。版本 2026.12.13-156。
>
> UNCOVERED 包括 Minecraft 聊天颜色渲染、实际交易入账、存档和多人同步。纯文本 nameTag 由 #203 跟踪。
>
> 开发前主线 `dc50ec15ddd80e9f8f44fc9dc6405f237117dd4a`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `51b4329a54312cce137e827d327c4e6b501f4bdb`
>
> **复核**
>
> **PASS**。按远端版本复读前缀常量、包装函数、角色实参和规范化回复，两项修复未改共享运行时。另从礼物领取/冷却和四项活动的 start/stop 入口回放 310 条消息和 186 项状态或声音，颜色、动态参数和发送次数正确。62 份语言表逐项核验，前缀之外顺序和值不变，12 份完整旧格式文件与父版原字节一致。父版读入新静态格式时会另配 fmt_1，候选始终保留原 fmt。没有新增阻断问题。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49010521355) 已通过，候选树 `78369f0b990ec8b6e2ce39ee46df95af28566e9a` 与本地核验版本一致。

</details>

### B-M-297 Register the colored On option in saved settings messages (231)

- [产品 PR #297](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/297) · Head `fbb5a1e8061c84fa4034c854ac2ee3e16bc903c7` · 合并 `d9f4e1c5f07c6ca87456eb5c320f3a0e8c0cbcce`
- 直接修复 [#231](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/231)（已关闭） · 关联追踪 [#296](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/296)（已关闭）

> **原因与范围**
>
> 颜色码剥离后 On 不满足普通短词的长度筛选。只在已改写的 sendMessage 显示模板中识别 enabled 的 §aOn / §cOff 对，完成原有扫描后再补登记开启标签。原关闭键 script.settings.str_4 不变，未放宽通用短文本过滤。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实验证**
>
> Ultimate Vein Miner 1.0.1，SHA-256 `6e29155f42de302cdc04f3590c463226cc242c66c3390524c0cae05e0a18b37c`。固定版本和父版实际执行原设置表单，保存消息首参数为纯文本 §aOn，关闭分支有键。候选只新增 script.settings.word。未改布尔判断、保存或表单逻辑。
>
> 首次转换加两种同级目录布局（翻译 RP 带清单或只放语言文件）。每种均以原脚本加旧版标记、新版标记、分别缺开启或关闭四种输入，双语与仅中文各两轮，使用前轮实际输出。共 33 组、165 个 JS 解析，标记为本地构造。
>
> Node 运行 openSettingsForm 的回调、设置存储和触发判定。两种开关、三种模式、六个数值边界和四组其他选项，4,752 次保存的中英文消息、实际键、布尔及数值状态、表单顺序、音效与预期一致。1,152 次译后开启、1,728 次译后关闭，另 1,872 次无标记按原文回退。
>
> 2 项永久回归，父版缺开启键，未带颜色 On 继续使用原有规则。公开 478 通过、0 失败，19 项私人存档跳过。9+6+3 分级及验收、diff --check 通过。版本 2026.12.13-157。
>
> 单 BP 根目录回填另有 #296 的资源归属问题，未合并进本次范围。Minecraft 客户端表单、实机持久化和交互为 UNCOVERED。
>
> 开发前主线 `e2be5d8f661682df22bb716c3a9169ba78d0b85c`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `fbb5a1e8061c84fa4034c854ac2ee3e16bc903c7`
>
> **复核**
>
> **PASS**。基于远端逐项检查限定条件、键分配顺序和短词反例。独立 V8 解析 165 个模块，9 对首次及旧版回填脚本只多了一个 On 登记。33 组均执行无效玩家、取消、短响应和忙碌重试上限，另有 792 次保存后继续两次快速切换，回读状态、英文消息、音效及顺序均与原包相同。没有新增阻断项，#296 属不同目录布局的既有问题。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49011064877) 已通过，候选树 `f0704cb2c72de3f8b6766f787b86264de6b9e536` 与本地核验版本一致。

</details>

### B-M-299 Restore claimed script translations to a lone behavior pack’s companion RP (296)

- [产品 PR #299](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/299) · Head `e869db45f5d852b9352e714821767735b367642e` · 合并 `a8a6ca8bea00dcedcc01c4fcbaaddc20d5bb4b63`
- 直接修复 [#296](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/296)（已关闭） · 关联追踪 [#298](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/298)（已关闭）

> **问题与范围**
>
> 单 BP 原包把上轮语言文件放回 texts 时，原文命中后旧键只记入 claimed，不再进入新增 entries。全命中时甚至没有 RP，有新增时也只在 RP 写入部分行。只放回同名翻译目录而不带清单时，原流程既不参与原文对齐，重组时又把文件一起移进 BP。固定基线与开发前主线均复现。
>
> 本次只识别根部单 BP、默认翻译包路径、工具标记后的脚本行和实际改写脚本认领的键。原包中作者行、废弃键、内容密钥不随译文复制。无清单的导出目录参与已有历史匹配并在重组时保留。双语重排按原文命中，已有译文顺序保留。完整的双清单布局只作对照，原有依赖和目录问题另见 #298。版本 2026.12.13-158。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **证据**
>
> 旧主线新专项 3 失败、1 通过，候选 4 通过。公开 482 通过，0 失败，19 项私人存档跳过。分级检查和 9/6/3 验收通过，git diff --check 通过。
>
> 真实 Ultimate Vein Miner 1.0.1（6e29155f…）与随机品质 2.0.1（9914b7ba…）。原脚本，实际导出的历史 lang 加本地独立标记。新包、根 texts、翻译目录、同级目录及两种完整 RP 对照，含双语和中文连续三轮，另测旧版、开关各自缺行两轮，共 86 组、1,081 个 JS 模块 Acorn 和 V8 解析。172 张中英文表中脚本引用和值逐项比对 17,054 次，642 项标记保留、24 项单独回退。随机品质日文 31 份对照不变。
>
> Node 回放实际设置保存 7,920 次，对照原始参数、状态写入和音效。随机品质在候选列表及手持物使用桩，执行生成的 UI 与消息函数，93 份表单、62 条消息，6 处标记各 30 轮。14 组新包与非目标布局对照，329 个非清单文件哈希不变。
>
> 74 组配对依赖成立，12 组完整双清单同级对照在主线和候选均不自动补依赖，已登记 #298。仅中文输入时新生成的英文行顺序容许遵循原补全顺序，已有中文行顺序逐轮核实。
>
> UNCOVERED：Minecraft 客户端导入启用、材质包优先级、实际表单显示、19 份私人存档。
>
> 开发前主线 `d9f4e1c5f07c6ca87456eb5c320f3a0e8c0cbcce`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `e869db45f5d852b9352e714821767735b367642e`
>
> **复核**
>
> **PASS**。按远端 Head 和 Base 重新读取六个文件及历史分配、重组、写回链路。另以发行附件原名直接使用 app.js 的 ZipFS，带回 CRLF 译文和语言声明，三轮压缩、解压、CRC、清单检查。目标两种布局 24/24 均为同级双目录且依赖 UUID 和版本一致，372 模块通过，180 个标记及 24 个未修改资产均核对一致。完整 RP 对照复现 #298，非本次引入。未见新增 P0/P1。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49012109537) 已通过，候选树 `dfa62dadf2f9fe5c5827e0f85a0a39c295ac8d33` 与本地核验版本一致。

</details>

### B-M-300 Restore layout and dependency for returned translation packs (298)

- [产品 PR #300](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/300) · Head `706cdf2972ad09065bc1e13772f9da3a69591e83` · 合并 `774c7ac655792a25f54de323f23f3bcfc17de355`
- 直接修复 [#298](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/298)（已关闭） · 关联追踪 [#231](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/231)（已关闭）、[#296](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/296)（已关闭）

> **范围与原因**
>
> #296 处理无 RP 清单的旧语言文件。带完整清单时，原包在根会绕开新建 RP 阶段的搬移，同级目录则因 <base>_BP 的后缀未命中已有翻译包路径，只建立了内部配对，没有恢复依赖。
>
> 本次在确定脚本与人工编辑路径前识别完整翻译包。仅两个包、典型生成目录、语言键清单、无额外资源、工具标记后的包名及简介和本 BP 同名脚本键同时满足时，沿用既有依赖处理；根包先移成同级双目录。目标目录已有内容时不搬移。不改语言键分配、作者脚本、RP UUID 或版本。版本 2026.12.13-159。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **测试**
>
> 固定 8aa0324、前主线 a8a6ca8 均在发行原名 ZipFS 重打包的 8 组完整 RP 输入中，仅 4 组同级且另 4 组有依赖。固定基线尚无 #231 的开启键，另核对其余 56 个标记。候选 24 组全部同级且存在唯一匹配依赖，RP UUID 沿用，重新解压校验 CRC，372 个模块和 180 个本地标记通过。
>
> 真实 Ultimate Vein Miner 1.0.1（6e29155f…）与随机品质 2.0.1（9914b7ba…），原脚本，工具实际导出的历史 lang 加本地标记。新包及五种布局，双语和中文独立三轮，共 62 组。961 个 JS 经 Acorn 与 V8 解析，14,942 个引用和值、450 个标记及 60 组已有中文行顺序一致。与前主线按搬移路径对应，1,493 个文件字节一致（含生成脚本和语言文件）。设置保存 4,464 次、随机品质 93 份表单和 62 条消息 Node 回放通过。
>
> 永久用例覆盖两种布局、依赖幂等、独立多包、相似作者资源与同名原件，开发前主线复现两项失败。公开 486 通过，0 失败，19 项私人存档跳过，分级检查和 9/6/3 验收通过，差异无空白错误。
>
> UNCOVERED：Minecraft 实际导入、自动启用和客户端显示。缺少可识别生成标记、混入其他资源或目标路径占用的包保留原流程。
>
> 开发前主线 `a8a6ca8bea00dcedcc01c4fcbaaddc20d5bb4b63`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `706cdf2972ad09065bc1e13772f9da3a69591e83`
>
> **复核**
>
> **PASS**。按远端提交复读 6 个文件与复用、清单写回和目录搬移链。另将两份原包分别作为内嵌 mcpack，与导出的翻译 mcpack 经 app.js 的 extractInnerPacks 和 ZipFS 往返 16 组，外层文件名不同。自定义包名及版本的正例共 4 组，均复用 UUID、2.5.8 版本和 30 个标记。无标记、脚本不匹配、额外资源、作者包名、额外模块或自身依赖的 12 组均未新增配对依赖。16 份 RP manifest 原样保留。未见新增 P0/P1。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49012567624) 已通过，候选树 `76b910232ac4574d41bcec53ac333b915141df26` 与本地核验版本一致。

</details>

### B-M-302 Translate visible equipment lore before encoding item data (230)

- [产品 PR #302](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/302) · Head `8ffa5d51a283d4a5a3acc9ac54bb60d88c810286` · 合并 `9c97df33904d24a175d39d494efc078ea9d7d3c0`
- 直接修复 [#230](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/230)（已关闭） · 关联追踪 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）、[#301](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/301)（已关闭）

> **范围与基线**
>
> 随机品质 2.0.1（random-quality.mcpack，9914b7bac0499b3ca2fb9bf014a8fdb684a7aa8f2a28e19feddc36c7eb0486b8）。核对 [@minecraft/server 2.0.0 的发布类型](https://www.npmjs.com/package/@minecraft/server/v/2.0.0) 及 [ItemStack 文档](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server/itemstack?view=minecraft-bedrock-stable)。按原包 2.0.0 契约传字符串数组，沿用工具的「固定写入简体中文」选项。默认关闭仍为原文，普通翻译键不能直接传给该版 setLore。
>
> 固定 8aa0324 与开发前主线用实际原脚本和固定基线导出的语言文件加独立标记回放。已有整行固定写入能够命中部分译文，但 252 件装备中有 369 行效果丢失格式和图标，无清单的独立翻译目录也未被固定写入读取。双语 / 仅中文分别删掉六个字段之一，固定与主线各有 74 处词典登记错位。
>
> 按 stampItem、两个实际导入和导出、词典结构及嵌套调用识别，先翻译 buildLore 可见行，再交给原始 attachPayload。保留行首格式与符号，空白、跨行字段及过长行安全回退。
>
> 复用有序词典分配，按当前字段顺序保留缺行，有原文按原文核对。无清单译文仅供已定位的装备字典使用。单独上传优先。原文精确命中保留原补全顺序。版本 2026.12.13-160。
>
> 检视命令的复合名称、模板参数和图标另见 #301。nameTag 的人工翻译入口另见 #203。没有改写现存装备或为本地化强制重新鉴定。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 专项原主线 5 失败，候选 5 通过。公开 491 通过，0 失败，私人存档 19 项跳过，分级检查、9/6/3 验收和差异检查通过。
>
> 158 组真实原包输入，含五种布局、双语及仅中文连续三轮、固定中文开关、六处独立缺译各两轮以及单独上传。4,108 个 JS 经 Acorn 和 V8 解析，19,750 处词典登记一致。13 组前主线对照的 78 份语言文件逐字节一致。
>
> Node 模块联调真实的装备分类、抽取、序列化、写入和读回。13,272 次写入，5,688 次旧版读回，10,668 行稀有度与品质、44,577 行属性、17,526 行效果、20,447 行宝石及 5,080 行空槽的可见值逐一核对，1,888 处缺译独立回退。写入顺序、业务对象、负载和再次鉴定行为对照原包一致。
>
> 另按实际编码协议构造三代旧装备，12 个物品种类与五组宝石，1,440 次读回。432 件未刷新，1,008 件按原包规则迁移/重绘，再次鉴定不重复改写。名称另对照主线既有固定中文选项，未把单词物品名称已可翻译的行为归于本次。
>
> UNCOVERED：Minecraft 实际字体、背包说明可读性、客户端限制和保存世界后重新加载的持久性。
>
> 开发前主线 `774c7ac655792a25f54de323f23f3bcfc17de355`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `8ffa5d51a283d4a5a3acc9ac54bb60d88c810286`
>
> **复核**
>
> **PASS**。复读远端 8 文件差异，核对分配、脚本运行时更新及编码边界。另用实际脚本的清单副本对照六种 API 声明和固定中文开关共 12 组，312 模块解析，关闭时保留旧版原文，新版 6 组都沿用 RawMessage，二次导入已生成模块不丢辅助函数。独立构造 V1/V2/V3 旧格式，在五个补充布局回放 1,800 件；1,260 件按原规则刷新、540 件保留，编码逐字节一致，二次鉴定未重写。#195 专项通过。未见新增 P0/P1。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49014120305) 已通过，候选树 `fdd5669259934f5c0e59fc6868315fac1b9a4141` 与本地核验版本一致。

</details>

### B-M-303 Preserve equipment inspection arguments, names and legacy templates (301)

- [产品 PR #303](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/303) · Head `c97468c756637085c851abcf846d4ed817ac3718` · 合并 `205ee75b7fe5b99e40755eb2e5e7ad4de64a7a64`
- 直接修复 [#301](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/301)（已关闭） · 关联追踪 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **根因与修复**
>
> 装备检视先拼成多行纯文本再整段匹配，颜色、数值和词条落在模板外，部分效果还会丢失图标。限定到已识别的装备渲染链、分类表、手持装备读取和唯一发送用途。沿用原模板并逐字段传入参数，只有确认为作者生成的复合名才拆成材料和类别，新增一个组合模板。特殊名称按分类表核对，未知效果 ID 和自定义名保持原值。保存、装备、种子和命令分支不改。
>
> 仅中文回填时按原提取位置保留检视表。对已被旧版另建的模板，仅在当前槽空缺、原译键由工具产生、未被使用且格式特征双向唯一时认回。并排放回缺失清单的旧语言目录时提前读取相应检视模板。未调整普通系列的对齐优先级。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> [原始样本](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) random-quality.mcpack 2.0.1，SHA-256 `9914b7bac0499b3ca2fb9bf014a8fdb684a7aa8f2a28e19feddc36c7eb0486b8`。固定基线和开发前主线各测 140 件装备，稀有度参数均有误，原文行与原包差异 216 处、带本地标记的目标行差异 553 处。历史输入用真实导出文件加本地逐键标记和参数重排，后续轮次只用原包脚本及上轮原字节语言文件。
>
> 125 组覆盖首次转换、新旧导出、五种目录布局、双语和仅中文各三轮及八类独立缺译。3,250 个生成模块可解析，按依赖运行实际装备生成、读回、检视和再鉴定。26,250 条消息共 370,125 行对照，含 3,500 行宝石加成、39,250 行效果，原文、目标、参数和装备状态均吻合。186 份回填文件的原有脚本键顺序和值一致。196 份可对照的非目标文件哈希一致。
>
> 另取旧版真实移位导出，给四条模板填写标记。54 组包括逐项删译和三轮回填，1,404 个模块可解析，192 项移位旧译保留、24 项缺译单独回退。7,776 条实际消息及 26,880 处旧模板引用核对通过。
>
> 公开永久回归新增 8 项。公开测试 499 通过、0 失败、19 项私人存档跳过。分级检查通过，验收 9 / 6 / 3 全通过，工作区和暂存差异检查通过。版本 `2026.12.13-161`。
>
> **边界**
>
> 不识别用途混合的行数组，不凭孤立数字推测缺译归属。静态结构变化、译文格式无法区分时保守回退。#203 名字标签另行处理。Minecraft 客户端及真实用户历史半汉化包 UNCOVERED。
>
> 开发前主线 `9c97df33904d24a175d39d494efc078ea9d7d3c0`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c97468c756637085c851abcf846d4ed817ac3718`
>
> **复核**
>
> **PASS**。只读拉取远端候选核对主线、8 个文件、完整补丁、历史模板认领和 20 处版本变更。独立从 registerCommands 注册入口触发事件，另在候选上重新转换 13 组原包及移位旧文件，连同 10 组开发产物复测。9,108 条检视按原始消息逐条对照，玩家来源或回退、无玩家、无装备、未知事件、12,144 条非目标消息、253 组命令参数和 3,036 次装备状态与参照一致。未弱化现有测试。未发现新增 P0/P1/P2。Minecraft 实机 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49015969930) 已通过，候选树 `b3dbbb2f3733b59d114f674f567630fa48ca0b40` 与本地核验版本一致。

</details>

### B-M-304 Edit display-only entity tables and player name templates safely (203)

- [产品 PR #304](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/304) · Head `88dc6e7a85e77501eb2cdfb73c27012ed2f5562c` · 合并 `9316a1ee4d1a95a5790b7df53f2772e6e89ecf24`
- 直接修复 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **本轮边界**
>
> 完成冒险工艺 1.2 的 NPC 名字表、召唤物和背包。原流程只报告直接赋值，动态赋值只有警告，人工编辑按整份脚本的同文字符串替换。现在只登记受限的实体类型表和包含玩家名的单变量模板，导出文件、位置、原文和可用的编辑引用。写回时重新查找语法节点，保留颜色、换行及玩家名，转义特殊字符。缺少参数、引用错误、用途混合时保守处理。不会把显示文字改成 RawMessage。
>
> 另有固定中文时玩家与词典同名被二次翻译的实际回归。按模板填入原始玩家名，手工改过的实体名不再走第二次翻译。处理单 BP 移动后的名字标签文件路径。静态名字同步和一般语言键分配沿用原逻辑。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> [原包](https://github.com/zanesu154-rgb/BUG-Test-addon-world/tree/6f31ba13f0a2dc49307813915fc285f0cfc338b0/BUG-Test-addon-world/ADD-ON/AdventureCraft) SHA-256 `6795f8f032bc98f075d11e641ed3f67232af8a5b1fdd22494cfb61ba45827b42`。固定基线和开发前主线缺少 11 项，候选保留原 13 项并增加 8 个 NPC、2 个召唤物和 1 个背包模板。历史输入为真实导出加 12 条本地标记，后续轮次使用上轮实际导出的语言文件与原始脚本。
>
> 16 组首次转换、双语及仅中文各三轮，固定中文开关和同文别名。1,280 个脚本和 192 个编辑阶段的脚本版本可解析。两次导入、撤销、非法输入、旧序号和不同加载顺序。352 个有效编辑，224 个无效输入未影响源文件，撤销后逐文件核对 83,392 次哈希。
>
> Node 回放真实生成脚本中的实体生成回调、背包放置和两个召唤方法。13,440 个纯文本标签、67,200 个事件及 19,200 处状态对照通过，包括玩家名与词典原文相同、转义、多行、无效实体和未知类型。开发前主线在对应的固定中文回放有 432 处玩家名差异。另核对脑腐劫案、安防工艺、随机品质、载具工坊和 BTA6，145 个生成模块可解析，除配套资源包随机 UUID 及其对应注册外文件哈希一致。
>
> 9 项永久回归。公开 508 通过、0 失败、19 项私人存档跳过，分级检查通过，验收 9 / 6 / 3 全通过。差异检查通过。版本 `2026.12.13-162`。
>
> **余项**
>
> 本轮不关闭 #203。跨脚本拼接、特殊分隔符和装备名称另行回放。只处理可识别的名字来源，未做通用跨过程数据流分析。真实用户历史半汉化包及 Minecraft 客户端 UNCOVERED。
>
> 开发前主线 `205ee75b7fe5b99e40755eb2e5e7ad4de64a7a64`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `88dc6e7a85e77501eb2cdfb73c27012ed2f5562c`
>
> **复核**
>
> **PASS**。只读确认远端 Head、Base、七文件完整差异、版本和回归接入。独立走 app.js 的 ZipFS，分别用原包、仅中文、双语和固定中文开关做 6 次实际导出。以旧序号、CRLF 多行 CSV 导入 66 条，DEFLATE 重新打包并校验 CRC 和 31,272 个文件内容，480 个模块可解析，66 条修改均只出现于对应字面量或模板。核对身份比较和撤销后原始文件哈希。未见新增 P0/P1/P2。其他样本仍按 #203 跟进，客户端 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49017851587) 已通过，候选树 `5785bed8b96a5fd830b9aca0a0f831b5c0d10d98` 与本地核验版本一致。

</details>

### B-M-306 Restore item IDs when reading translated lore across linked modules (305)

- [产品 PR #306](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/306) · Head `8c82826c3e1852a997479fa03394aba225f94fdf` · 合并 `a9dd271372889e4a129200468544a2b638b29009`
- 直接修复 [#305](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/305)（已关闭） · 关联追踪 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **根因与改动**
>
> 原有还原逻辑只看当前文件是否写入物品说明。安防工艺 1.0.3 的工具脚本写入并读回带编号的说明，其他脚本导入这些接口后也直接判读第一行。语言文件和 RawMessage 已有正确的显示内容，跨模块的编号读取仍可能失败。
>
> 同一行为包中只在直接导入的读写函数、首行模板和读回前缀相符时，给关联的读取调用复用 GL。保留普通显示读取、调用位置、原始写入、译文和条件分支。没有注册新的原文模式，沿用原有 Script API 版本判断。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> [样本来源](https://github.com/zanesu154-rgb/BUG-Test-addon-world) SHA-256 `7d56019ee5daef19b09e8c2c41b50ce37981deca0210e980b4f0fbf8f17426e4`。固定基线和开发前主线均复现，公开专项在两者均失败。[ItemStack](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server/itemstack?view=minecraft-bedrock-stable) 提供字符串和原始消息两种读取方式。按已有测试中空串视图和目标语言渲染视图分别做 Node 兼容探针，未假定客户端一定返回某种字符串。
>
> 原包、双语及仅中文三轮、两条编号独立缺译两轮、固定中文开关共 30 组。历史为实际导出加本地标记，下一轮仍由原始脚本读取上轮原字节语言文件。180 个生成模块可解析。每组只改变主脚本 8 个目标调用，4,770 个非目标文件哈希相同，124 项标记保留、16 项缺译独立回退。
>
> 两条实际写入路径、41 种编号和三种加载顺序，开发前一组加载顺序有 8,200 次跨模块读回不符。候选 29,520 次跨模块、14,760 次同文件读取、22,140 次使用开发前模块实际写出消息的读回对照均吻合。7,380 份写入载荷保持原样。
>
> 另核对 8 个真实包与地图，355 个脚本及 44 份语言文件哈希一致。新增 3 项公开回归，公开 511 通过、0 失败、19 项私人存档跳过。分级检查通过，验收 9 / 6 / 3 全通过，差异检查通过。版本 `2026.12.13-163`。
>
> **边界**
>
> 未扩大至动态导入、任意未知物品或插值来源无法确认的模块。#203 名字标签继续单独跟踪。Minecraft 客户端与用户旧存档 UNCOVERED。
>
> 开发前主线 `9316a1ee4d1a95a5790b7df53f2772e6e89ecf24`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `8c82826c3e1852a997479fa03394aba225f94fdf`
>
> **复核**
>
> **PASS**。拉取远端 Draft 后复核七个文件、分支父级、完整补丁及 20 处版本引用。独立重转 7 组，并加入 4 组缺译。取固定基线写出的旧消息，从两个加载顺序回放直接读、同文件读和两个局部数组表达式。39,732 处读回值、52,976 个匹配与不匹配对照通过，含 7,568 次未知键、无原始接口、接口抛错或无原始记录的回退。脚本及公开测试无弱化，未发现新增 P0/P1/P2。实机仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49018622417) 已通过，候选树 `aee8c1938d9d547cd130f315fcb678a99466975b` 与本地核验版本一致。

</details>

### B-M-307 Separate manual item labels from their identifier prefix (203)

- [产品 PR #307](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/307) · Head `8f4cad982c2a7f1a90e3be4aa20e857c2cb5317a` · 合并 `fdfe4c82b12635954ae967534a6807dc4281e520`
- 直接修复 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **安防工艺的纯文本物品名**
>
> 旧脚本按分隔符拆开物品 ID 和名称，旧版工具登记整串，但写入名字时只看到右段。固定基线与开发前主线均复现人工表缺项，旧整行译文也没有用到名字上。本阶段处理该样本，其他样本继续在 #203 跟踪。
>
> 依据同目录默认导入、类型分支、静态方法中拆分后的两个使用点定位。只在 CSV 暴露名称。保留纯字符串、物品 ID 和元数据，按分支定位重导入和撤销。参数另有用途、遮蔽、身份比较和重复分支不接受手改。
>
> 两个旧键兼容整串和名称。双语核对原文，仅中文保留空位。固定中文在调用处应用一次，手工译文优先，格式不兼容时回退。没有修改其他包的匹配优先级。
>
> 同步双语日志、页脚和缓存版本 v2026.12.13-164。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 公开 516 通过，0 失败，19 个私人存档跳过。新增 5 个永久检查，开发前可复现。分级校验及扩展验收 9 + 6 + 3 全过，两种 diff 检查通过。
>
> 安防工艺 1.0.3 原包 SHA-256 `7d56019ee5daef19b09e8c2c41b50ce37981deca0210e980b4f0fbf8f17426e4`。固定基线 5 组，主线与候选各 46 组。含原包、双语和仅中文最多三轮回填、两侧独立缺行、只含名称与含多余分隔符的输入、固定中文开关。使用本地标记，未取得玩家旧包。候选 276 个脚本、184 次编辑后解析通过，7,176 份非目标文件与开发前一致。
>
> 三种加载顺序回放 109,296 次。36,432 个名称含 18,216 个手工改名，另有 72,864 个普通分支。对照元数据、物品数量、调用及状态次序，655,776 个编号读回一致。8 个非目标样本共 330 个脚本，排除 6 份含生成标识的清单和引用后 14,841 份文件一致。
>
> Minecraft 实机显示、存档重载与多客户端行为为 UNCOVERED。
>
> 开发前主线 `a9dd271372889e4a129200468544a2b638b29009`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `8f4cad982c2a7f1a90e3be4aa20e857c2cb5317a`
>
> **复核**
>
> **PASS**。从远端重新取得 Draft，核对 8 个文件、父级、语言键认领条件、写回范围及 20 个版本引用。另走网页 ZipFS 导入原包与五种本地标记历史，切换固定中文，每次只改一个分支后撤销。24 个导出包 CRC、3,840 份文件哈希、144 个脚本解析、4,848 个实际显示名和 9,696 处编号读回一致。未见新增 P0/P1/P2。Minecraft 实机尚未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49019554216) 已通过，候选树 `a1fabd763e0062eaa11b0b544c842aea091b0a8c` 与本地核验版本一致。

</details>

### B-M-308 Localize plain equipment labels without changing classifier data (203)

- [产品 PR #308](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/308) · Head `9b214f9ba6c969549ee0291cbbaa58b09c986f6c` · 合并 `c504c091c894446da3a9ba6af3b2ec802f9627ac`
- 直接修复 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **随机品质的名称显示**
>
> 固定基线和开发前主线都缺少人工名称字段。单独的名称能被通用整串查表命中，按材质和类别组合的名字却保留原文。原分类结果还参与装备计算、缓存和检视。本阶段仅处理随机品质，#203 保留跟踪后续样本。
>
> 复核渲染函数、导入、相邻名称与说明写入。只在最终显示处按内置分类与原名核对。人工表新增 10 个材质、10 个类别、5 个单名和 1 个可换序格式。写回支持独立修改、撤销及旧序号导入。
>
> 固定简中沿用分类和检视的已有键，缺字段只回退对应部分，手动编辑优先。颜色和定制名称留在原路径。发现额外读取时保留原名并警告。没有更改分类表、检视说明、编码、刷新判据或语言文件。
>
> 双语更新日志、缓存和页脚为 v2026.12.13-165。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 公开测试 524 通过、0 失败，19 份私人存档跳过，含 8 个新增检查，旧版复现。分级与扩展验收 9 + 6 + 3，工作区与暂存差异检查通过。
>
> 随机品质 2.0.1 原包 `9914b7bac0499b3ca2fb9bf014a8fdb684a7aa8f2a28e19feddc36c7eb0486b8`。固定对照 3 组，开发前及候选各 106 组。原包、五种目录结构、双语与仅中文连续两轮、旧格式、缺行、非法格式、固定开关。历史输入是本地标记。候选 2,756 个 JS 和 424 次编辑后重解析通过，重复处理未重复注入。636 份语言文件逐字节一致。
>
> ESM 回放 24 个物品 ID，22,896 次写入中含 15,264 次手工修改。按字段对照名称、颜色、分类、属性、检视消息、隐藏数据和刷新，45,792 个写入动作顺序不变。另有 7 个非目标样本、280 个脚本，排除 4 份受生成 ID 影响的清单和引用，14,143 份文件一致。
>
> Minecraft 实机显示、真实旧物品和世界重载为 UNCOVERED。
>
> 开发前主线 `fdfe4c82b12635954ae967534a6807dc4281e520`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `9b214f9ba6c969549ee0291cbbaa58b09c986f6c`
>
> **修订记录**
>
> 首轮只读审核在一元加号变体验证中发现访问不存在的左操作数会中断转换。限制为两层二元拼接，并核对刷新函数内每一次名称读取。新增两项永久检查，原草稿复现，修订版通过。重新运行三套公开测试与 106 组候选对照（原提交 `163fe7c5bc28f7db840d21dcdf363c256b8d2fd3`）。
>
> **复核**
>
> **PASS**。从远端重新取得修订版，逐处复核两层加号、刷新函数的读路径、写回和 20 处版本号。原草稿在旧语法变体失败，修订版 8 项专项全过。独立经 ZipFS 实际导入和导出 6 次，核查 222 个文件与 156 个 JS。遍历分类器可接受的 105 种组合，含合成输入。1,260 次模拟旧格式刷新后再读不重复刷新，2,520 个自定义名、2,520 个显示名、6,300 项分类及负载等对照符合预期。未发现新增 P0/P1/P2。客户端仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49020596604) 已通过，候选树 `f24ca031f31bd8ed97bd6f31769bdf11032bad07` 与本地核验版本一致。

</details>

### B-M-309 Keep player names literal in editable collection and base labels (203)

- [产品 PR #309](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/309) · Head `342d2886b5bbd020a12d4acf14a09efd0db0359a` · 合并 `1c9e7dccbac97f984303fea4a2f8d1065c8177d6`
- 直接修复 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#290](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/290)（已关闭）

> **脑腐劫案的纯文本标签**
>
> 原版 tagFor、携带提示和基地告示都是拼接后才写入 nameTag，人工清单没有相应项目。固定简中会把同名玩家当成词条。开发前主线可复现名字为 Common 或与角色同名时玩家被替换。#203 继续跟踪 BTA6 对照。
>
> 沿用 #290 的配置、角色 ID、实体名归属和配对检查。进一步核对名称表、展示分支、携带及缓存写入。只在展示处读取 20 个角色、7 个稀有度、3 个非空变异、收益单位、携带提示与 6 个告示字段。人工清单按位置分别写回。
>
> 固定简中先读对应脚本译文，角色可用同 ID 且原文一致的实体翻译。整段与按行译文均保留参数，玩家名、状态和数值只作为参数传入。保留未转换的判断、存档和缓存。发现额外读取时回退原文并提示。
>
> 同步中英日志、页脚和缓存版本 v2026.12.13-166。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 公开 530 通过、0 失败，19 私人存档跳过，新增 6 项检查，旧版可复现。分级检查和扩展验收 9 + 6 + 3 通过。两种 diff 检查通过。
>
> 原包 SHA-256 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`。固定基线 3 组确认缺项，ui.js 均受 #188 阻断，不计可执行。主线与候选各 82 组。原包、双语、仅中文连续回填，固定开关、独立脚本名、实体名、两者均有、缺行、非法格式、分行旧表和按换行拆分。历史标记为本地生成。候选 984 个脚本、984 次编辑后解析通过，328 份语言文件逐字节一致。
>
> 原包和生成脚本经 ESM 加载。102,336 次显示对照，28,536 个玩家名，11,808 次重复刷新无额外写入。核对展示、移动完成、携带、空地、离线、锁定、开放、公告和缓存。929,634 个调用与状态事件、92,988 次标签写入顺序与开发前一致。
>
> 7 个非目标样本、294 个脚本。除 6 份生成 ID 相关清单和引用，13,963 文件一致。Minecraft 实机排版、多人刷新和重载仍为 UNCOVERED。
>
> 开发前主线 `c504c091c894446da3a9ba6af3b2ec802f9627ac`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `342d2886b5bbd020a12d4acf14a09efd0db0359a`
>
> **复核**
>
> **PASS**。拉取远端草稿，检查七文件变更、名称与角色 ID 的归属、参数求值、额外读取回退和 20 个版本引用。另用 ZipFS 从原始包与多种标记历史导入导出 8 次，CRC 校验 1,720 文件、96 个 JS。88 个旧序号位置导入通过，88 个错误文件匹配被拒绝。经实际导出的脚本回放 3,328 个标签、928 个玩家名和 30,232 个调用，384 次缓存复查均无新增写入，撤销后恢复原脚本。未发现新增 P0/P1/P2。Minecraft 实机为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49021543348) 已通过，候选树 `17993134a9c0cb29eeceb05694be4c16bb849914` 与本地核验版本一致。

</details>

### B-M-311 Import and write bundled pack translations from the world editor (310)

- [产品 PR #311](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/311) · Head `1d0148642a3005cabe65e6c4b62d14cbdf1fe4a8` · 合并 `17e24b8a6aa5f1a757addcef1f44bc509c4d2094`
- 直接修复 [#310](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/310)（已关闭） · 关联追踪 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）

> **存档中的内嵌包**
>
> #203 的 BTA6 对照发现，固定对照与开发前主线都导出了 city2.js、traffic.js 的两条 TAXI 记录，但从世界会话导回只得到应用 0、跳过 2。下载也没有调用内嵌包的写回。另有数字引用与存档记录冲突的风险。
>
> 独立的内嵌包导出按钮沿用现有导入入口。表头先区分 file 和 location，再核对文件、位置和原文。文件序号移动时按身份找回，结构必须匹配原引用。逐文件再导出保持同名项独立。写回路径限定在内嵌包所在目录。
>
> 下载前应用修改，支持再次修改和改回原文。保存过的同名实体仍由存档表单独处理。同步六语界面、中英说明、日志及缓存版本 v2026.12.13-167。没有增加自动翻译或新的动态标签规则。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 新增七项公开检查，旧主线和首轮复核均有复现，修订后全过。共 537 通过、0 失败，19 项私人存档跳过。分级、扩展验收 9 + 6 + 3 通过，工作区与暂存 diff 检查通过。
>
> 原始世界 SHA-256 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f` 以及双语、仅中文历史世界。根目录与嵌套路径、固定中文开关共 12 组，72 项修改及撤销，四次生成期间 126,168 个文件哈希对照含 528 次 DB 文件检查，1,272 次脚本解析。两个脚本各自可改，72 个同名存档实体未被顺带修改。重导出和再次下载均核对。
>
> 8 个样本未编辑对照，12,999 文件一致，另有 13 份随机 ID 所在清单及引用。492 个脚本中 491 个解析通过，Skyblock 的 structure_spawns.js 在第 108 行已有语法错误，原包与两个版本字节一致，列为 UNCOVERED。Minecraft 实机导入、显示和存档重载为 UNCOVERED。
>
> 开发前主线 `1c9e7dccbac97f984303fea4a2f8d1065c8177d6`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `1d0148642a3005cabe65e6c4b62d14cbdf1fe4a8`
>
> **复核修订**
>
> 第一轮通过编辑器的导入回调移动了 ref 与 translation 两列。原有的无引号多行兼容逻辑把同名的两个记录连在一起，导致 0 项应用、1 项跳过。将该兼容模式限于引用在首列、译文在末列的原布局。重排两列及交换顺序的公开检查已从失败变为通过，无引号多行的既有用例继续通过。独立导入、重新打包和回读三轮均成功。
>
> 上一轮候选 `00e3049de02c9a8fcbd028bfa2ed8da376e12dd3`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。重新拉取修订候选，逐项核验 11 个文件、20 处版本引用、内嵌包文件视图、结构记录与存档边界、下载时写回和缓存失效。7 列全部 5,040 种顺序用两条同名、带引号和换行的记录验证。修订后重跑 12 组真实世界检查。另用双语历史世界经 Node 模拟 DOM 触发六语导出、文件导入回调，三种列序、UTF-8 和 GB18030 经 app.js 的 ZipFS 和 buildWorldOutputs 重新打包并读回，验证 7,902 文件、300 次脚本解析、33 次 DB 文件检查以及完全撤销。未削弱既有回归。没有新增阻断项。浏览器实操及 Minecraft 实机为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49062617930) 已通过，候选树 `43e2e8f3f69e37dadbac1de11f0c6536ded39d3f` 与本地核验版本一致。

</details>

### B-M-313 Make BTA6 group labels editable without rewriting stored names (203, 312)

- [产品 PR #313](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/313) · Head `72bacf3ea118b97b9390d7027f1484efd405e1d3` · 合并 `73c33877a5400e776486a2df2fb9d4df7f7e4095`
- 直接修复 [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203)（已关闭）、[#312](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/312)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 明确未解决 [#171](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/171)（OPEN）

> **BTA6 2.7.0 人工标签**
>
> #203 的前四组展示点分别在 #304、#307、#308 和 #309 处理。#311 接通了整世界的内嵌包表。此次完成剩余的 BTA6 对照，载具教程仍按 #171 追踪。
>
> 两条静态 TAXI 原本已在表中。动态标签的三个组名、英语和西语各两个称谓没有人工入口。只匹配词典、返回式和三个显示位置齐备的原版协议，传给 nameTag 的始终是纯字符串。直接赋值、定期刷新和重新生成查同一份表，保留颜色、星标、导出字典和保存的 bta:label。自定义名称分支、其他标签和无关输入不使用人工表。
>
> 手改优先，固定简中从实际词典文件对应的键读取。多出身份读取或读写的存档字段不匹配时保持旧行为。原世界中的保存值仍独立编辑。
>
> #312 的缺译变体在开发前主线上已复现。仅中文回填删除一个称谓时，其他字段可能占用其历史键。沿用已有的 BTA 特定字段保留机制，限 2.7.0 词典、准确脚本路径与角色值、单缺项、无源文冲突的配对包。没有修改全局分配、匹配顺序和其他词典。中英日志和缓存 v2026.12.13-168。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 新增 10 项公开检查，未修复版本可复现缺项。公开 547 通过、0 失败，19 项私人存档跳过。分级检查、扩展验收 9 + 6 + 3，工作区和暂存差异检查通过。
>
> 使用 [Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 Original.BTA、ZH+EN.BTA、ZHOnly.BTA，分别核对 SHA-256 前缀 355c13aa、79ff4bcf、00388f73。FULL.BTA6 9e9f09b1 只作已转换产品对照。固定基线三份仍有 #188 的 ball/items.js 语法错误，不计入执行通过。
>
> 主线与候选各 15 组。固定开关分别测 fresh、双语、仅中文、两种模式各两轮回填原脚本和原字节语言文件，再测 FULL。候选 1,500 次脚本解析、150 个语言文件与主线逐字节一致，未编辑时 39,440 个文件相同，其他是三个目标脚本以及 28 个随机 ID 相关文件。额外执行人工编辑及撤销，检查 TAXI 和世界表未被误写。
>
> 再以本地标记历史做 36 组。依次缺失四个角色中的一个、一个组名、完整历史，两种语言输入各三轮。3,600 次脚本解析，252 次目标键、176,208 个非目标键值和顺序对照。原文回退、另一种作者语言和其他名称独立。全部 50 组可编辑输入调用实际 labelFor、setLabel、刷新函数和重建时的标签赋值。7,200 次显示、7,200 次保存值、42,700 个调用或状态事件，700 次编辑及撤销、350 次非法改动拒绝。无 locale，覆盖英语、西语、作者默认与不相关值。
>
> 另测 7 个附加包，208 个脚本与 30 份语言文件，除两份随机 ID 相关清单外 9,286 文件一致。Minecraft 实体显示、联机刷新和存档重载为 UNCOVERED。
>
> 开发前主线 `17e24b8a6aa5f1a757addcef1f44bc509c4d2094`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `72bacf3ea118b97b9390d7027f1484efd405e1d3`
>
> **复核**
>
> **PASS**。逐段复核词典来源、名称写入位置、保存和刷新分支、回填缺键保护及拒绝条件，复查中英日志和 20 个缓存版本。GitHub 的 7 文件补丁在独立索引重放后与测试树完全一致。另对 3 份真实世界做独立只读复验，走内嵌包表单、ZipFS 重打包和 ESM 模块，校验 7,902 个文件、300 个脚本，直接调用及保存、刷新、恢复路径共 312 次标签核对和 1,281 个状态事件。已复查原名未改、非法导入拒绝和其他字段同时编辑。客户端实体渲染与联机重载仍待体验验证。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49076086920) 已通过，候选树 `a1195f0db4f6674a591f3e8df88df651a289ff6e` 与本地核验版本一致。

</details>

### B-M-314 Localize BTA6 balances in dice, cards, shared games and counter menus (199)

- [产品 PR #314](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/314) · Head `5d8c7cb822143526698275657365e68ce2f48027` · 合并 `9e40811b9d14a81b85ea18aca550d92fdc0527d3`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现与范围**
>
> BTA6 2.7.0 的余额在组成多行表单后是已经填好两笔金额的字符串。实际 ActionFormData.body 在十个游戏入口、扑克局中界面及七处柜台和指南界面保留作者原文，原有轮盘、抛硬币及老虎机已有专用适配。原包、固定基线、开发前主线、候选的 153 组真实入口对照复现相同调用顺序。
>
> 只识别受支持模块内导入的 menu、balanceLine 和相应函数内的正文。记录本次调用的原字符串与两笔格式化金额，交给这一张表单已有的正文回调。不再次读取经济状态，不缓存玩家数据。复用原词典字段、历史键 161 / 620 和语言有效性检查。原作者分支、换行、颜色、其他翻译节点及缺译回退各自保持。
>
> 当前仅处理余额，其他动态按钮与结果继续按 #199 调查。中英文变更记录与缓存 v2026.12.13-169。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 新增 8 项公开回归，旧主线有 5 项失败，可重现漏译。公开测试 555 通过、0 失败、19 份私人存档跳过。分级、扩展验收 9 + 6 + 3、工作区与暂存差异检查通过。
>
> [Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) Original.BTA、ZH+EN.BTA 和 ZHOnly.BTA 的 SHA-256 前缀分别为 355c13aa、79ff4bcf、00388f73。固定基线只复放可执行的赌场模块，ball/items.js 仍有已知 #188 语法错误，不算整包通过。
>
> 开发前主线和候选各 25 组，含新包、真实双语、仅中文及两轮原字节回填的 7 组，以及另造独立英西标记、逆序金额、分别缺一个译文的 18 组。每轮都回到原始脚本，未改回占位符。2,500 次 JS 解析，250 个语言文件逐字节一致。65,656 个文件相同，144 次目标脚本变更，50 个随机 ID 相关文件。
>
> Node ESM 直接调用生成的游戏和柜台模块、菜单及原作者词典，外部游戏 API 和经济依赖使用受控替身。4,800 组双侧回放，8,800 张表单，3,132 次目标替换，4,068 次不适用或缺译保留，1,600 次已修入口对照。43,875 个选择、金额读取、支付、统计和其他状态事件一致。覆盖无 locale、英西与默认作者、客户端语言交叉、主动退出与再进。
>
> 另测 7 个非目标包，202 个脚本、30 个语言文件，13,088 个文件一致，2 份清单仅随机 ID 相关。Minecraft 实机换行、渲染和联机交互仍为 UNCOVERED。
>
> 开发前主线 `73c33877a5400e776486a2df2fb9d4df7f7e4095`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `5d8c7cb822143526698275657365e68ce2f48027`
>
> **复核**
>
> **PASS**。核对了候选全部 7 个文件、历史键检查及菜单回调写入顺序。额外走三个真实世界的 ZipFS、openWorld、固定简中构建和导出后重读，核对 CRC、7,902 个文件及 300 个生成脚本的语法。从导出的 ui.js、core.js 及词典运行 72 次交错调用，先读取金额再改变余额，逆序显示，验证不同玩家互不覆盖、无 locale 或读取抛错时仍取原作者语言，重复文字只替换一处，已翻译节点保留，未出现额外金额读取（共 144 次）。旧有抛硬币、转盘和老虎机路径的比对一致。Minecraft 渲染及真实联机仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49077707097) 已通过，候选树 `77ee9d537cba159d534ef3c199bc2bb23a4da4df` 与本地核验版本一致。

</details>

### B-M-317 Preserve BTA6 amount button identities and call/fold history (199, 315)

- [产品 PR #317](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/317) · Head `0d380faebe1484e19f57f467d0dd7fef8638053d` · 合并 `79c45bdddd85330f3fec8650b5dc3cba6b0691b4`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）、[#315](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/315)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#316](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/316)（已关闭）

> **复现与修改**
>
> 真实 BTA6 2.7.0 的发牌、加倍、分牌、平局继续、重复下注、扑克盲注和跟注 / 加注、柜台购买等按钮已经填入金额，普通整句匹配无法复用历史词条。两个发牌字段实测共用同一键。对照原包、固定基线、主线和候选的 108 组 ESM 调用，逐项核对 333 次金额标签和 1,827 个其他事件。
>
> 只匹配导入来源、函数、金额实参、图标和两项按钮结构均吻合的 13 处。调用原 t() 一次，金额表达式保留原位。按原词典字段及登记验证每种作者语言，发牌要求两个字段同时匹配。两档盲注各传两个值。没有修改选择、扣款、游戏状态或全局匹配规则。
>
> #315 的本地复现使用真实脚本和另造的编号参数译文。仅中文回填时 pk.call 会占据 pk.fold 的 299。现沿用原有编号样式与局部缺译保护，源文冲突或其他包已占用时不强认。已核对 298、299 和 744 的归属。变更日志及缓存 v2026.12.13-170。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 新增 8 项，开发前主线 6 项失败，候选全部通过。总计 563 通过、0 失败、私人存档跳过 19。分级、扩展 9 + 6 + 3 和差异检查通过。
>
> [Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 真实世界 355c13aa、79ff4bcf、00388f73。固定基线 8aa0324 的 ball/items.js 仍有 #188 已知错误，仅对可执行的赌场模块作对照。正式 7 组的上轮产品已核对输入 SHA、配置及合并树 77ee9d53。
>
> 候选共 34 组，包括标准 7 组，另按双语、仅中文、双语输出只取中文分别构建完整标记、去掉英语按钮译文、去掉西语按钮译文，均复用原始脚本及两轮未改动字节的语言文件。对照相同模式和轮次的主线或去掉标记的干净对照，3,400 次 JS 解析、340 份语言文件，核对 136 份 RP 语言文件中 668,610 项非目标键值与次序、680 次词典字段归属。
>
> Node ESM 运行真实游戏模块与表单，外部服务用替身。4,352 组前后回放，10,064 张表单。5,328 次目标显示、4,736 次缺译或语言回退、28,832 次非目标按钮、65,824 个其他事件。含无 locale、英西交叉、客户端语言不匹配、默认作者、双金额逆序、分牌及平局追加入局。另测 7 个非目标附加包，202 脚本、30 份语言文件，13,088 文件相同，2 个随机 ID 清单除外。
>
> 另发现双语导出的中文文件单独回填时，现有主线菜单标题错配，见 #316。该输入仍有原问题，本次只保证按钮字段及无新增污染。其他动态正文继续按 #199 跟踪。Minecraft 实机、联机交互均为 UNCOVERED。
>
> 开发前主线 `9e40811b9d14a81b85ea18aca550d92fdc0527d3`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `0d380faebe1484e19f57f467d0dd7fef8638053d`
>
> **复核**
>
> **PASS**。重新核对 7 文件、13 个金额入口、词典字段、共用发牌键、回填保护和最终表单调用。独立从两个真实世界经 ZipFS、openWorld、固定简中、构建和 CRC 重读，5,268 个文件、200 个模块。对原包和新包重复 84 组对照，模拟余额不足、正常支付、重复下注、分牌、取消等场景，验证 258 次双语言金额显示、930 次图标及 1,578 个状态事件。再单独从原世界内嵌包逐一删除 18 个目标中文行，每组均验证 18 键、词典归属、跟注及弃牌分离、5,002 项非目标中文值和顺序。没有弱化既有测试。#316 为跨模式既有错配，Minecraft 渲染与联机仍待实机。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49078689787) 已通过，候选树 `a998bf3488287439d211acab9e0a935b601b4e4a` 与本地核验版本一致。

</details>

### B-M-319 Keep BTA6 menu titles aligned across bilingual and Chinese-only history (316, 318)

- [产品 PR #319](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/319) · Head `ecc366288451770fb026582bf54e5b0feca57231` · 合并 `db2ce6bd76b1369ada62543d10e67241050cfd3a`
- 直接修复 [#316](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/316)（已关闭）、[#318](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/318)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> Refs #318, #205
>
> **问题和边界**
>
> BTA6 2.7.0 脚本词典的第一行已复用历史键时，后续菜单项还会被同文资源名抢走。双语输出少了 25 个独立脚本键，再把原样中文放回原世界，英语来源消失，原来被跳过的行重新参与对齐。主线的扑克、赛马、统计和规则出现串键。英语 Red 还会拿到西语中同文的另一实体名。
>
> 限定启用运行时、不拆多行、已配对的 2.7.0 BP/RP 以及两份词典。用原作者的字段、语言、资源 ID 和历史来源核对身份。独立脚本译文优先。依据旧输出中成对出现的表单键识别原始名称归属。缺少该元数据时，只有整个旧名称集合全部缺失才走旧格式。只对缺项复用同 ID 的已有名称。颜色不复用无关实体。保护同系列标题、统计、规则及格式不同的旧键，冲突来源和跨包占用不启用。
>
> 额外发现旧成品 FULL 的部分中文行在输入时已经错位。第一版候选会破坏这类文件的部分正确显示。现在发现两个独立标签区域存在矛盾的多行结构时沿用原行为。没有直接改写这份历史译文。
>
> 这里只处理 #318 的登记和历史保留。真实轮盘的选项数组还绕过了显示映射，后续单独修复，#318 保持开放。其他模块的 #205 历史兼容性继续独立跟踪。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 版本 2026.12.13-171。13 项新增永久断言。修复前主线和固定基线可复现名称与缺行错误。第一版候选能复现多行冲突回归。公开测试 576 通过，0 失败，19 私人存档跳过。分级检查通过，强制 9、兼容 6、探索 3 均通过。git diff 及暂存区检查通过。
>
> 真实世界 Original.BTA（355c13aa）、ZH+EN.BTA（79ff4bcf）、ZHOnly.BTA（00388f73）。完整世界入口，英中、自动源语言、运行时开启、不拆多行、不固定中文。每轮回到原始脚本，使用实际输出语言文件，未重排或修改占位符。70 组含标准七组、两版旧导出及新版的跨模式回填、连续两轮、15 个本地自定义名称和单侧缺行、资源名缺失等。实测 7,000 次脚本解析，76,440 处登记比对，非目标语言的顺序与值对照。
>
> 实际生成 ESM 加模拟 Script API。24 条表单入口，8 种作者语言和客户端组合，含无 locale、默认、交叉及未支持语言。13,440 组原包对照，24,640 张表单。核对标题和直接按钮载荷、89,040 个按钮位置及图标、122,080 个状态与事件记录。另检查金额、选择、超时和提示类型。没有改菜单业务逻辑。
>
> FULL.BTA6（9e9f09b1）直接重转另测一次，仅取其 RP 原始语言文件放回原世界的双语和仅中文各测三轮。7 组对照，700 次脚本解析，18,426 个文件字节一致，除随机生成的包清单和世界资源引用外没有差异。另测 7 个非目标包，255 份脚本，12,352 个文件相同，4 个生成清单除外。原包、旧档和本地标记未上传。
>
> **风险与未覆盖**
>
> 旧成品本身已有的错配没有在此修复。不把测试标记当作玩家历史。Minecraft 客户端、联机、真实游戏内的字体与表单换行仍为 UNCOVERED。
>
> 开发前主线 `79c45bdddd85330f3fec8650b5dc3cba6b0691b4`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `ecc366288451770fb026582bf54e5b0feca57231`
>
> **复核修订**
>
> 首轮复核 FAIL。ZipFS 回写并重新解包后，同时删去两组英西标题时，自定义实体名在 18 处被当作标题。已改用已生成的表单键核对旧版归属，不再按缺失两组标题推断。补上缺四行与再次回填的永久回归，旧候选复现两项失败，新版通过。新增真实双语及仅中文各三轮，1,152 次回放。以上开发验证均已在修订树上重跑。
>
> 上一轮候选 `b6ea591f74577bbfc7db2146c550c840130cf33b`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。复读修订后的完整差异，复核版本、词典和跨包边界、旧名称选择及回填测试。另用 ZipFS 走世界编辑入口，构建后校验 CRC 并重读。覆盖正式双语、原版脚本加原问题中 SHA-256 为 6af54d9d 的旧中文、恢复部分标题、同时缺 4 行和 20 行，以及仓库另一份世界（5c95a9d1）的自定义译文。6 组共重读 14,627 个文件，600 次脚本解析，324 次独立入口回放、612 项名称与规则校验、1,404 个按钮及 1,242 个事件。上一版 18 处错误已全部恢复。与上一版 64 个已有场景比较，除生成清单和世界包引用之外的 168,320 份文件完全一致。无断言弱化，#318 下拉框和 #205 另跟踪，实机仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49083410737) 已通过，候选树 `8627add23e092c70c53ee62b969bb12a857f054b` 与本地核验版本一致。

</details>

### B-M-320 Localize verified BTA6 roulette dropdown choices and isolate missing translations (318, 199)

- [产品 PR #320](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/320) · Head `89ac6d37d611b7ac71f909ee34db471ad0474b03` · 合并 `f527dcb91cee8a096e98495eab2f5beda6faf4d1`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）、[#318](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/318)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）、[#316](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/316)（已关闭）

> Refs #199，接续 #319。
>
> **根因与范围**
>
> #319 已处理英语 Red 与西语同文实体、菜单标题的登记归属。真实 2.7.0 的 playRoulette 表单仍只有第一项走映射，数组展开的 10 个可译选项和 2 个数字区间都是普通字符串。仅中文回填再缺一侧时还会误认领相邻键。
>
> 限定 BP 2.7.0、运行时开启、指定模块、原始导入、构造函数、分组及唯一数组消费点。核实英西字段与别名、实际登记和脚本归属后，只对选项数组调用现有 MA。无完整英文对照时保护已确认的 20 项键，沿用 #319 的冲突、旧产品与资源归属检查。数字区间保持字符串，普通 t、选择值、扣款、结算和广播逻辑不变。结果文字仍由 #199 追踪。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 版本 2026.12.13-172。公开用例 585 通过、0 失败、19 私人存档跳过。分级自检 15 项，验收 9/6/3 全过，两个 diff --check 通过。新增专项在开发前与固定基线均有 8 项失败，候选 9 项通过。另测禁用注入、版本不符、替换模块、同名参数、自定义构造及别名冲突。
>
> [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 原包 355c13aa、双语 79ff4bcf、仅中文 00388f73。完整世界 7 组，加本地标记、英西各缺一组、双语转仅中文及旧导出历史，共 40 组。每轮使用原脚本与上轮导出语言字节。逐个解析 4,000 份模块，核对 800 处登记、4 种语言及非目标脚本。另在内嵌包跑 23 组含每项单独缺失，1,046 个相邻字段无串位。
>
> 实际 ESM 载荷对照原版和开发前主线。2,560 次回放，8 种作者语言与客户端组合含无 locale、默认语言和交叉，28,800 项可译选项、5,760 项数字区间、34,560 个默认配置。48,240 个调用记录、1,920 次扣款调用、1,600 次结算、1,560 次支付调用和图标、取消路径一致。
>
> 另核对历史 FULL 产品直接处理及原包语言回填 7 组，700 份模块、70 份语言文件无额外变化。该产品已有错配照旧隔离，#205 继续跟踪。10 个非目标样本共 14,506 个文件哈希相同，差异仅 4 份生成清单。未提交商业资源。
>
> **UNCOVERED** Minecraft 客户端实际的 ModalFormData 呈现、混合语言选择及联机交互。
>
> 开发前主线 `db2ce6bd76b1369ada62543d10e67241050cfd3a`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `89ac6d37d611b7ac71f909ee34db471ad0474b03`
>
> **复核**
>
> **PASS**。已只读核对 8 个文件、表单上下文和登记链，确认 #316 原断言仍执行。另用应用 ZipFS 经 openWorld、构建、CRC 重开和解析，复核官方仅中文包、另一份原世界、英西交错缺 7 项、双语缺译、20 项全缺和局部同名遮蔽共 6 组。独立标记实体与红黑选项。实际 ESM 在不同作者语言、缺 locale 与交叉环境回放 300 次，3,750 个可译选项、750 个数字区间、4,500 个默认值及 5,040 个事件与原逻辑对照通过。遮蔽变量的变体未改写。客户端验证仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49084874628) 已通过，候选树 `80f0cdc3d1edcc6026a93190d8077af849883167` 与本地核验版本一致。

</details>

### B-M-321 Preserve the current executor when converting command block say to tellraw (229)

- [产品 PR #321](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/321) · Head `23d48703b6401221c940dc82411d8fa6e9171fb0` · 合并 `a1a4a1290b6a9cad4e144f590423325d34315bb1`
- 直接修复 [#229](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/229)（已关闭）

> **根因与边界**
>
> 命令方块以延迟回调提供名字，直接覆盖了 execute as 选中的当前执行者，未命名时固定写成 @。按 [Bedrock execute 语法](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/execute?view=minecraft-bedrock-stable) 和[目标选择器](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/commandsreference/examples/commandtypes/type_selection)，仅在带命令方块发送者的 say 转 tellraw 且前缀明确切换执行者时，沿用现有 @s 生成逻辑。
>
> 按子命令跳过目标、位置、旋转、条件和计分板参数，区分 positioned as、rotated as、条件中的名字和目标。未知子句保留原路径。正文、选择器、接收范围、嵌套前缀、颜色和已有键不改。未迁移其他版本已经写成固定 @ 的旧命令。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 2026.12.13-173。公开 608 通过，0 失败，19 私人样本跳过。专项 23 通过，开发前和固定基线各复现 9 项失败。分级自检 15，验收 9/6/3 全通过，两个 diff --check 通过。
>
> [The-8th-Exit.mcworld](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) SHA-256 `5161714e108f38a1d704bbcb22bd08abf0dbfc86020a0a42830a4366e4fabc39`。完整世界入口重开 LevelDB，逐组核对 3,281 条记录、3,584 个方块实体和 1,303 个命令方块。4 条真实 say 的发言人改为 @s，其他命令、同一记录的非目标 NBT、语言内容和脚本一致。分别模拟范围内 2 人和范围外 1 人，接收仍为 @a。
>
> 11 组含原包、双语与仅中文自制译文各三轮（第 2、3 轮只用原存档和上轮语言字节），另测故意删除格式码并加入数字的历史输入，确认旧行与新回退键均按基线保留。keep、title、actionbar 各一组不变。
>
> 8 个其他样本共 20,556 个文件哈希相同，259 份脚本解析通过。另测 Skyblock，534 个文件相同，structure_spawns.js 第 108 行为原始语法错误，源字节未变，未计为通过。两批共 5 处清单差异仅随机 UUID 与引用。商业样本未入库。
>
> **UNCOVERED** Minecraft 内命令实际执行、聊天中发言者实体名和多人触发，需从原存档重新转换后实机复核。
>
> 开发前主线 `f527dcb91cee8a096e98495eab2f5beda6faf4d1`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `23d48703b6401221c940dc82411d8fa6e9171fb0`
>
> **复核**
>
> **PASS**。已重新核对 6 个文件及从世界命令方块延迟取名到 convertSay 的分支。用应用 ZipFS 完成压缩、CRC 重开和实际 LevelDB/NBT 读取。原版及 3 组本地变体（命名方块、执行者与位置条件混用、双层路径）每组均读回 1,303 个命令方块，12 条 @s、4 条方块名分别正确，保留正文选择器与百分号转义。独立遍历 1,734 个子命令组合，未把条件、名字、方向或计分项中的 as 当成身份切换。普通命令模式与旧用例未弱化。实机仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49085397890) 已通过，候选树 `f37b882e662c0bc5789dd1d75665053f297addf5` 与本地核验版本一致。

</details>

### B-M-322 Edit verified summon display names without changing spawn arguments (225)

- [产品 PR #322](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/322) · Head `0db8a3ffcad2e5ef82642140045fe59b1058f2b9` · 合并 `78531e6d441597282a0acff15e10c165f6453fcb`
- 直接修复 [#225](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/225)（已关闭）

> **范围**
>
> [地穴王国样本](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) SHA-256 `e8c0b7a1ae226c93b3b6a0503617daf915bb9eb44d89ffebdca2e11f1ac93286`。两个生成回调把名字作为 [summon 末位字符串参数](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/summon?view=minecraft-bedrock-stable) 发送。即使资源包已有实体译名，原先也不会到达这两个位置。
>
> 限定为脚本 runCommand 的静态实体 ID、五个坐标及旋转成员、固定生成事件和唯一的末尾名字。只编辑最后一个模板片段，保持执行次序，保留原有颜色与引号。未加引号的名字改成含空格时才补引号。动态名、重名歧义、引用身份和不支持的结构不改。
>
> 复用人工翻译表和编辑器，可重排导入、修改和恢复。只有开启运行时与固定中文，实体键归属唯一且英文名匹配时才从同一实体键填入译文。不会给纯文本命令写入 RawMessage，也不另建同文脚本键。含引号、反斜线、换行或颜色码不匹配的输入不写入。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 2026.12.13-174。公开测试 627 通过、0 失败，私人存档跳过 19 项。专项候选 19 通过，开发前与固定基线各有 11 项失败，另 3 项依赖新增字段未执行。分级自检 15 项，验收 9/6/3 通过。git diff --check 和暂存区检查通过。
>
> 原包、固定中文无译文、关闭运行时，以及双语和仅中文标记、缺一行、固定开关、各两轮原字节再回填，共 27 组。54 条人工记录，18 处按开关和历史实际写入，108 份语言文件相同，27 份模块语法正常，105,126 份文件哈希一致。核实与主线的脚本差异仅在目标模板末尾。本地标记不代表用户历史存档。
>
> 使用真实生成回调及 Node 桩核对原版与转换结果。432 次命令及 4,320 个事件覆盖多种位置与旋转、重复触发、标记、类型、移除、延时和空查询。另 5 组人工写回含 CSV 重排、错位与非法输入、已有译文、上传覆盖、编辑和恢复，共 400 次命令。12 个其他样本的 371 份脚本与 60 份语言文件已对照，17,422 份文件哈希相同，6 份清单仅 UUID 及关联引用变化。
>
> **UNCOVERED** 在 Minecraft 内实际生成、交互和存档重载后的显示。未提交商业文件。
>
> 开发前主线 `a1a4a1290b6a9cad4e144f590423325d34315bb1`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `0db8a3ffcad2e5ef82642140045fe59b1058f2b9`
>
> **复核**
>
> **PASS**。独立核对 7 个文件及运行时关闭、固定中文、保护名字读取、手工回写三条调用链，原有用例未删改。使用应用 ZipFS 解嵌并重压原包、双语标记包和仅中文缺行包，CRC 重开核实全部 11,682 个文件与 3 份生成模块。重排表格并交叉引用序号后，6 个名称仍按所属实体写入。跟踪属性访问顺序的独立执行对照中，36 条命令的 180 次坐标与旋转读取顺序、次数、生成事件、末位参数和真实颜色均吻合。误加换行、引号、反斜杠的表未覆盖原值，模板字符作为纯文本，恢复后引号与原逻辑相同。实际游戏中的生成与重载保留 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49086152554) 已通过，候选树 `6eb7828c73f37c899c7548174b82a44ea9ca66d1` 与本地核验版本一致。

</details>

### B-M-323 Keep paired decorative arrows in tellraw credits translatable (194)

- [产品 PR #323](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/323) · Head `c3551c5510ba2c0bd880a043e6833336457e5b57` · 合并 `36a328852afdfa1105bf37c51b7e25a5a1975241`
- 直接修复 [#194](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/194)（已关闭）

> **根因与范围**
>
> [Adrift 原模板](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) SHA-256 `8d94bd879df8fb83b63c04df878f71e073997d7c401c2fbba27d674b262cffae`。署名页 JSON 可以解析，真正挡住整段的是脚本箭头的代码过滤。原版及压紧 JSON 在两条基线上均为 0 项，单独将装饰符替换为箭头字符后，默认 1 项、按行 17 项。
>
> 仅为成功解析的 tellraw 标记上下文，在显示判定副本中去掉完整一行首尾的成对装饰，再用既有代码及文字规则检查内容。实际分配、写入与回放都保留原来的字符。没有修改全局 looksLikeText、titleraw 或无效 JSON 的处理。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 2026.12.13-175。公开测试 632 通过、0 失败，私人存档跳过 19 项。专项在开发前和固定基线各复现 3 项失败，候选 5 项通过。分级自检 15 项，验收 9/6/3 通过，暂存区和工作区 diff --check 通过。
>
> 完整模板（无世界数据库）与内嵌包入口都核对了原样本，所有目标产物一致，只有 credits.mcfunction 和主 RP 的 en_US、zh_CN 改动。原格式和压紧 JSON 均为默认 1 项、按行 17 项，回放逐字还原符号、颜色、换行和署名。
>
> 内嵌包 32 组，包括双语、仅中文、两处缺行、开发前版本原样导出，以及各两轮再回填。使用原脚本和导出的语言字节。逐组对照开发前同一输入，120,000 份文件哈希不变，128 份语言文件核对，336 处命令引用和 198 次本地标记命中，其他键与顺序保留。未使用用户私人存档。
>
> 10 个非目标样本，340 份脚本解析正常、52 份语言文件比对、19,784 份文件哈希不变。4 份清单仅随机 UUID 与关联引用变化。回归另含选择器、score、已有 translate、嵌套执行、代码箭头、缺半边装饰及键引用。
>
> **UNCOVERED** Minecraft 客户端实际署名页排版与字体显示。
>
> 开发前主线 `78531e6d441597282a0acff15e10c165f6453fcb`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c3551c5510ba2c0bd880a043e6833336457e5b57`
>
> **复核**
>
> **PASS**。复核了全部 7 份改动及原始 tellraw JSON 到 rawParts 的调用链。装饰符只在判定副本上处理，负样本中的函数、表达式和翻译键引用仍不提取，现有用例无删改。另在应用 ZipFS 中重打完整模板 4 次（原始及紧凑 JSON，含仅中文标记，整体与按行），每次 CRC 重开 3,762 份文件并解析脚本，命令分别命中 1 和 17 个键。54 组嵌套 rawtext 对照维持文字、选择器、计分板与 translate/with 节点。实际游戏显示仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49086827136) 已通过，候选树 `8564e8a66dbf4632389dd244cef11b780e08568b` 与本地核验版本一致。

</details>

### B-M-324 Fill target language files in declared resource subpacks (211)

- [产品 PR #324](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/324) · Head `7eccef32076a7cdccb545f7905c9807e8964e77b` · 合并 `e5da5e46f3adc71b621b77cc908298e6327138a1`
- 直接修复 [#211](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/211)（已关闭） · 关联追踪 [#212](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/212)（已关闭）、[#213](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/213)（已关闭）

> **根因及改动范围**
>
> 补全流程只写主 RP 的 texts。星际穿越的三个已声明子包各自有完整语言资源，作者还专门把同一子包内的五种语言设置为同一份文本。所以需要保留各自原文，直接复制主包的英语会改变选项含义。目录依据见 [Microsoft 子包说明](https://learn.microsoft.com/en-us/minecraft/creator/documents/buildingsubpacks?view=minecraft-bedrock-stable) 及 [语言文件结构](https://learn.microsoft.com/en-us/minecraft/creator/documents/comprehensivepackcontents?view=minecraft-bedrock-stable)。
>
> 仅在开启补全时处理本 RP 声明且自带语言文件的直接子目录。保留已有声明与本地译文、注释、顺序。未声明目录、路径越界、无语言的材质包、损坏语言声明均不处理。
>
> 在主包完成语言生成后，按子包自身原文补空位，共用键可接收主包译文，工具上次补入且仍为原文的行可跟进新译文。子包特有内容和手工改动保留。主包新增脚本键也补至目标文件。子包不参与全局旧键认领，排除 contentKey。
>
> 2026.12.13-176。脚本玩家设置及动态提示留给 #212、#213。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实原包 SHA-256 796e8a1f… 在固定对照及开发主线均缺 3 份中文文件和声明。候选中三组各有原有 114 键与 146 个主包新增键。
>
> 共 43 组同输入前后对照，含原包、未编辑导出、仅主包编辑、迟补主包译文、子包专用译文、缺行和仅子包修改。历史使用本地导出及可辨识标记，双语和仅中文均用原脚本再连续回填两轮。另测关闭补全、单目标、关闭脚本、直接写入和显式葡语源。
>
> 逐键检查 246 组语言覆盖的 63,120 项，含 30,288 项格式或参数检查。两种飞船实体的两个真实交互入口在完整覆盖与逐键叠加模拟中均能解析。1,505 份脚本可解析，18,808 个文件哈希无变化，差异限子包目标语言及声明。16 个其他样本对照只有新包 UUID 及其引用不同。
>
> 专项在两个基线上各暴露 8 项失败，候选 9 项通过。全量 641 通过、0 失败，私人存档 19 跳过。分级检查、验收 9/6/3、git diff --check 通过。
>
> **UNCOVERED** Minecraft 客户端实际切换子包、客户端覆盖顺序、持久化及最终交互标签排版。
>
> 开发前主线 `36a328852afdfa1105bf37c51b7e25a5a1975241`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `7eccef32076a7cdccb545f7905c9807e8964e77b`
>
> **复核**
>
> **PASS**。重新比对 6 份文件、版本缓存、RP 写出顺序与子包归属。另用应用 ZipFS 从原始归档及 5 种实际语言导出生成整包，经 CRC 重开并比对 2,658 份文件，解析 210 份脚本。从 manifest、实体 identifier 和 interact_text 反查 36 组激活模拟中的 288 个显示值，核对 9,360 行和替换参数。另让根目录、相邻两个 RP 和内嵌 RP 共用子包目录名与交互键，四套目标译文及生成的包名、说明各自独立，原有 CRLF 行保持。既有测试无删改。客户端实际渲染与覆盖顺序仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49088174005) 已通过，候选树 `07505a5e03d08ead2ddead662516c0c12aec82e9` 与本地核验版本一致。

</details>

### B-M-326 Separate simultaneous script language choices while keeping the source slot (212)

- [产品 PR #326](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/326) · Head `3515c2046c215d62530c6e56093e69089038a721` · 合并 `fd8ad54b445403485015be31c0e0ade051e4316b`
- 直接修复 [#212](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/212)（已关闭） · 关联追踪 [#213](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/213)（已关闭）、[#325](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/325)（已关闭）

> **根因与范围**
>
> 星际穿越导出的语言列表和名称表是三个同时出现的选项。自动识别把它们当成同一句话的三个版本，实际的设置界面三次取到 script.i18n.str。直接按普通文本新增两行又会挤占后面的编号。
>
> 以成对导出的 IDIOMAS 常量列表、NOME_DO_IDIOMA 静态字段和真实字典节点确认归属。保留原来的英语槽位，另外两个选项按语言 ID 独立分配，不占用原系列。缺字段、重复、动态值和显式指定分组沿用原路径。
>
> 旧整套导出会把葡语、西语文件中的英语选项填为当地选项原文。复用旧键修正时，只处理相应作者语言内仍与自动生成原值完全相符的旧行，保留人工编辑和包作者自带内容。声明、按钮顺序和控制值保持。版本 2026.12.13-177。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **证据**
>
> Sample 原包 SHA-256 796e8a1f… 在 8aa0324 与开发主线的实际 abrirIdioma 回放中，三行都引用同一键。候选分开，原作者状态仍为 pt/en/es。测试用的是原脚本加真实导出和本地可识别的译文标记。
>
> 88 组候选与开发前同输入对照，含旧整包、多种导出、双语、仅中文、各选项分别缺行、主包迟补、子包独立编辑及连续两轮再回填。另测无脚本、无运行时、自定义及关闭合并、语言目标与直写。3,080 份模块解析成功，38,188 个文件相同，差异语言文件中其余 183,273 行的键值及顺序匹配。19 个其他样本对照仅新包的 UUID 和引用不同。
>
> Node 执行真实设置模块 2,520 组，含默认与无效状态、切换、关闭、忙时重试及无选择，核对 3,360 次展示、100,440 个选项显示值和通知中的名称。状态写入、重试间隔和调用顺序与原作一致。
>
> 新专项在两条基线各失败 6 项，候选 7 项通过。全量 648 通过、0 失败、19 项私人存档跳过。分级检查及验收 9/6/3、git diff --check 通过。
>
> **独立失败** 9 组仅中文压缩行数后的菜单说明掉译文，候选与修改前的载荷完全相同。独立三版本、三种行数和两类回填的 18 组复现已在 #325 登记，不计作说明正文通过。通知前缀动态组合留给 #213。
>
> **UNCOVERED** 客户端真实显示、子包渲染和跨重载的玩家状态。
>
> 开发前主线 `e5da5e46f3adc71b621b77cc908298e6327138a1`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `3515c2046c215d62530c6e56093e69089038a721`
>
> **复核**
>
> **PASS**。复核完整 7 文件差异、版本缓存及标记前后的语言键处理，原脚本配置、按钮和状态逻辑未改。另从 startSettings 注册的空中使用、方块交互、实体交互三个事件进入，11 组输出 × 3 个原有状态，含非目标物品、潜行、连续忙 10/11 次、关闭和三个选项。共 1,980 次事件，660 次未打开，9,240 次表单和 693 次成功选择，241,920 行显示值、重试、事件取消及状态写入与预期一致。显式将西语及葡语列为输出目标，重新生成开发前的整套语言后回填，主包和三个子包旧异名的 8 组组合均恢复独立。#325 的独立失败留在单独验收，不影响本次选项归属。Minecraft 实机仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49089464985) 已通过，候选树 `c25c37a8009654f9d19df18134f62986fb4faeda` 与本地核验版本一致。

</details>

### B-M-327 Retain shortened language settings help on translation-only reimport (325)

- [产品 PR #327](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/327) · Head `aa5833496e0d9e7f42c62d8971bd2267ab86c0a9` · 合并 `3863ede283d6247466bef939dca14cde917d48c2`
- 直接修复 [#325](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/325)（已关闭） · 关联追踪 [#212](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/212)（已关闭）

> **根因与范围**
>
> 作者的 idioma.corpo 原文为三行。仅用中文回填时，译为一、二行后换行数和颜色标记不再匹配，原行无法认领，被视为旧的无用译文丢弃。这在 #212 的非目标对照中已经复现。
>
> 只在原有脚本运行时及自动识别路径检查 gh 的设置与语言模块、成对的语言选项、TEXTOS 字段和唯一正文。核对配对 RP 内旧标记段的标题、说明、切换确认中同名标题及 {idioma} 参数。缺一侧时需由原字典的完整欢迎消息补证。英文历史如存在也须和原文一致。
>
> 复用已有的脚本字段保留机制。按真实字段和消息结构确定归属，无固定编号、无放宽全局对齐。缺说明时该项独立回退。非目标场景、歧义、外部包冲突和显式设定不作推断。版本 2026.12.13-178。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> Sample 原包 SHA-256 796e8a1f… 使用原脚本和本地导出的语言文件，三行改为两行或一行，固定基线和开发前主线均在仅回填中文时丢失译文。新增 11 项专项在两条基线各暴露 6 项失败，新版全部通过。原先 #212 暴露的 9 组中文回填已保留说明。
>
> 173 组相同输入前后比较，105 组输出完全相同。其余 68 组差异只涉及该说明及临近通知被错误占位的还原。6,055 份模块解析成功。75,767 个文件相同，差异语言文件中 208,370 行非目标键值与顺序一致，额外核对 15,976 项不相关脚本登记。
>
> 实际导出双语与仅中文回填，经两轮逐字节再回填，覆盖旧版、未改动、三种行数、缺标题或确认或说明、标题和说明同时缺行、换编号、子包自有译文、主包迟补、CRLF、直接写入等。162 组进入真实 settings.js 的 Node 回放，3,240 次选择与取消，16,125 个表单正文值及状态通过。另 11 组仅做关闭选项、冲突及保守路径等价性比较。
>
> 另 19 个样本含 BTA6，57,213 份文件字节相同，差异仅自动生成包的 UUID 及引用。全量 659 项通过，无失败。私人存档 19 项跳过。分级检查、验收 9/6/3 与 git diff --check 通过。
>
> **UNCOVERED** 客户端换行和实际排版。此修复用于保有旧译文的输入，不能从已经丢失译文的导出件还原文本。
>
> 开发前主线 `fd8ad54b445403485015be31c0e0ade051e4316b`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `aa5833496e0d9e7f42c62d8971bd2267ab86c0a9`
>
> **复核修订**
>
> 第一轮逐行复核发现说明行字符范围排除了普通美元符号，却会接纳额外的颜色控制码。独立构造的两种输入在原候选失败，已纠正两处范围并加入永久用例。本地全量与分级均重新通过，173 组真实输入、输出文件哈希、手工表及登记表与修订前一致，并重新核对正式历史和表单。
>
> 上一轮候选 `c84287b92383f8d31def3ce2302efb107783eba7`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。按修订后 Head 重读所有 7 文件，逐项核对两处格式正则、脚本调用、配对与原有的 2.7.0 路径，已有测试无删除。以应用 ZipFS 将真实原包转出后，只编辑主包说明，另测美元符号、缺标题与 CRLF；仅中文与双语都用压缩包内真实语言字节连续回填。37 个归档 CRC、16,391 份文件哈希及 1,295 份脚本解析正常。由压缩包内脚本及表单反查四个玩家语言状态，含忙时重试，288 次展示共核对 1,152 个主包及子包说明，无重复键。实机排版仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49091276747) 已通过，候选树 `80367546f2034ad7891386652af5ba83524e96c7` 与本地核验版本一致。

</details>

### B-M-328 Resolve named script arguments after interpolation in Galactic Horizons (213)

- [产品 PR #328](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/328) · Head `9ed6deef05f1c841ef86dc51d8472b7d08946d67` · 合并 `d16656355856d649de6630954dac75b25b5c24da`
- 直接修复 [#213](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/213)（已关闭） · 关联追踪 [#325](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/325)（已关闭）

> **第一部分 • 具名参数**
>
> 原包 TEXTOS 中预先登记的 16 个有参字段使用 {s}、{corpo}、{n}、{total} 等占位符，作者 t 会在调用显示层前替换成实际内容。原运行时只登记了未展开的整句，造成告警、数量、频道变化、坐标和语言切换确认等原文失配。
>
> 仅为已确认的成对语言表、TEXTOS 访问和 split/join 替换建立参数映射，沿用原 str 系列、按作者字段核对各语言的参数名称和顺序，输出 Bedrock 编号参数。现有编号和百分号正确转义，更新子包内上次生成的参数，保留局部译文和注释。语言菜单同时兼容旧槽位和新编号。
>
> 仅中文回填时，缺一条传送提示或体温警告可能使另一条也串键。按已识别字典重建生成时的系列，检查旧语言字段、现有源文本和参数签名，存在矛盾时不保留推断。复用已有受限的归属机制，不放宽通用匹配器。
>
> 2026.12.13-179。没有改写作者 t、玩家偏好或游戏计算。无参数的短状态、天体名称与方向栏拼接仍在 #213 的后续范围。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> 原包 SHA-256 796e8a1f…，相同输入对照 106 组，含原始脚本、旧版与新导出、仅主包修改、子包自有翻译、百分号、混合槽位、交换参数、两组缺行、实际中文示例、缩短菜单说明、仅中文和双语及两次连续原字节再回填。另测关闭运行时、显式配置、单目标、关闭补全和直接写入。
>
> 3,710 份脚本可解析，43,863 个文件相同，核对差异语言表中 299,232 行非目标键值与顺序；1,017 组语言和子包共 16,272 项字段比对。19 个其他包含 BTA6，差异只涉及新包随机 UUID 和引用。
>
> 用真实 ESM 模块执行作者 pt/en/es 和未设置状态，6,528 组字典实参、65,088 次参数渲染，1,224 组真实追踪表单和 1,224 组语言选择。另以原包 applyAcid 产生剩余秒数，送入动作栏回放 18,768 个模拟 tick，核对数值和节奏。上面包含 Node 模拟显示。
>
> 专项 8 项全部通过，两个基线各失败 7 项。另加 #325 旧式与编号切换确认两项。全量 669 通过，0 失败，19 个私人存档跳过，分级、验收 9/6/3 和 git diff --check 通过。
>
> **UNCOVERED** Minecraft 实机的动作栏刷新、字体、排版、多人显示和存档跨重载。
>
> 开发前主线 `3863ede283d6247466bef939dca14cde917d48c2`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `9ed6deef05f1c841ef86dc51d8472b7d08946d67`
>
> **复核**
>
> **PASS**。只读核对候选提交的完整差异、测试入口、菜单历史兼容、重复占位符顺序、子包局部译文和索引。另从原包 main 的调度器入口复查 32 组状态共 9,760 个模拟 tick，核对 864 条动作栏输出、2,944 次动态参数、32 次偏好切换、64 组冷热警告及 128 项控制结果。倒计时、显示条件及警告优先级一致。未取得 Minecraft 实机结果，短状态和拼接仍由 #213 跟进。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49092651827) 已通过，候选树 `718450c9f25994ac15fc983ed51627bab1804f7f` 与本地核验版本一致。

</details>

### B-M-329 Bind tracker states and compass names at their display sites (213)

- [产品 PR #329](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/329) · Head `2a8c40cd2add49a566ff01e4aff3489958d572dc` · 合并 `49d08d340cce8f175e32272c48b86718fe3669af`
- 直接修复 [#213](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/213)（已关闭）

> **调查结果与范围**
>
> #328 覆盖真正的单条动态告警。原包主循环先选告警或着陆提示，只有罗盘分支实际把多个目标拼成一行。原先这条动作栏的键列表为空，表单内的开关状态、侧边栏频道名没有登记，切换后的通知也退成了整条原文。另一方面，详情页直接读取的 catalog / config / planets 名称及 main 的诊断消息已有自己的显示键，实测可以消费旧译文。
>
> 2026.12.13-180。按作者 TEXTOS 字段和 NOMES、BODIES、SYSTEMS 的 ID 识别目标，检查实际导入和生成后的消费点。频道 ID、按钮顺序、选择分支、状态存取、颜色和原始数据表保持不变。短状态不加入全局匹配，名称只有在对应 ID 和作者变体匹配时才本地化。
>
> 仅中文回填可保住译者去掉颜色码后的目标名称。通知按原 stripColor 语义派生各语言、子包自己的无色名称，已有单独编辑的短名优先。保留原详情页的独立键。
>
> 方向栏依据排好序的目标提取名称，保留原有标记、距离及分隔符。计分板参与者、缓存和排序继续用作者原始字符串。单条警告走原先的动态匹配。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **测试**
>
> 原包 SHA-256 796e8a1f…，115 组完全相同的输入对照，含双语与仅中文、历史导出、缺行、去色、自定义通知名称、主包及子包不同译文、两轮连续原字节再回填，以及配置开关。候选 4,025 份脚本可解析，49,743 个文件相同，核对 972 份差异语言文件，252,636 行非目标值和顺序保持一致。手工项目清单无差异。
>
> 109 组实际 ESM 回放，作者语言 pt / en / es 和未设置。对照原脚本的 5,232 组菜单流程、19,184 个表单、90,688 个按钮及 9,592 条消息。另有 4,360 组方向栏状态，核对 12,208 个方位、距离和对应目标。1,090 张语言表，18,530 项标签校验。
>
> 单独给 26 个已存在字段加入区分标记并再回填，实际执行 768 对脚本事件，核对 3,456 项详情标题与名称。另有 2,304 组诊断事件，显示载荷与修复前一致。标记由本地测试生成。19 个其他样本含 BTA6 仅见随机 UUID 及对应引用差异。
>
> 公开专项 9 项通过，两个基线均失败 8 项。全量 678 通过、0 失败、私人存档跳过 19 项，分级、验收 9/6/3 和 git diff --check 通过。
>
> **UNCOVERED** Minecraft 实机的客户端排版、字体、动作栏刷新、计分板与多人联机表现。上述为 Node 中的真实脚本及模拟显示验证。
>
> 开发前主线 `d16656355856d649de6630954dac75b25b5c24da`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `2a8c40cd2add49a566ff01e4aff3489958d572dc`
>
> **复核修订**
>
> 第一轮只读复核从只提供主包译文的输入发现，主包单独编辑过的无色名称进入子包后会被默认名称覆盖。修订时区分继承的独立译文和通过全名派生的文本，保留子包独立名称及行尾注释。新增两项公开回归，首轮候选可复现。重新跑过原有矩阵，另加主包单独提供短名的双语与仅中文连续三轮，四个目录共 144 项继承检查通过。
>
> 上一轮候选 `6abf08f4b32b56e51334d5be9541cfd53021642f`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。按新提交重新核对完整候选树、增量改动、入口和索引。由原包 gh:tracker 事件进表单做 96 组复核，单独核验只导入主包短名的 1,152 条通知，以及 96 项自定义名称、32 组多段文字。额外 288 组单人、多人和读写失败场景共 4,896 次 HUD 调用，2,336 次计分和 320 次移除的调用与原包一致，3,456 次动作栏回退保留目标、方向及数值。新提交再跑 19 个对照包，无新增非目标差异。审查中发现的继承问题已解决，实机部分仍为 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49094897980) 已通过，候选树 `f2d9c86098345d4a05c1767ec8799f3e1cdd1917` 与本地核验版本一致。

</details>

### B-M-331 Keep HTTP headers out of translation and preserve paging keys (224, 330)

- [产品 PR #331](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/331) · Head `3ed6154906c3767a41b9110f5f42b5e5d9b5b02a` · 合并 `602f16392d97ff94a1f9f2a8bb155f66bf0c9ba4`
- 直接修复 [#224](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/224)（已关闭）、[#330](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/330)（已关闭） · 明确未解决 [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223)（OPEN） · 关联追踪 [#197](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/197)（已关闭）

> **根因和边界**
>
> 播放器 ui.js 有六处把 headers 直接传给 sendHttpRequest 的第二个参数，公共字符串登记把其中两项写入译表。简单跳过会挪动后面的分页与搜索键。另在两个基线上复现 #330，移除“上一页”后，生成注册把 Previous 指向下一页的译文。
>
> 仅识别请求调用第二参数中的内联 headers 字段值，并要求显式 HTTP 方法。照旧经过键号分配，但不登记请求用值。正常界面、回调或其他模块复用同文时保留其译表项。清理纯请求的未改动旧行，用户改过的历史内容留在原语言文件中，不再用作脚本翻译。
>
> 对含请求头及原生 CustomForm、ObservableString 的同模块系列，利用预演的实际来源、历史原文、参数和其他控件核对旧导出。没有证据或同系列存在冲突时使用原流程。保留旧请求头位置的空位，缺译单独回退。
>
> 版本 2026.12.13-181。未修改 HTTP 配置、网络逻辑、可写输入和原按钮回调。动态显示链见 #223，构造器标题见 #197。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原包 SHA-256 3aede969…，默认工作表 129 项变为 127 项。105 组同输入对照，含两个基线、未改动导出、自制区分标记和中文按钮译例、旧新双语和仅中文、缺行、连续两次以上一轮输出原字节再回填及配置开关。候选 840 份脚本可解析，4,005 个文件完全一致，315 份工作包文件核验。另有 19 个非目标样本，除随机 UUID 与对应引用外一致。
>
> 以真实原包脚本和本地模拟接口执行搜索、编号查询、三种排序、翻页、下载及失败等 1,365 组流程，对照 1,575 次 HTTP 调用及 315 次模拟 MIDI 调用，六个带头部的请求位置均覆盖。检查完整参数、进度、控件更新、存储键及回调顺序，没有实际对外请求。
>
> 另从原包的两代导出逐一删除 44 个位置，双语和仅中文各连续三轮，176 组共 528 次转换。核对 22,176 个可见系列字段和 44,880 项登记，零串键。所有标记均为本地测试输入。
>
> 专项 10 项通过，两个基线均失败 3 项。全量 688 通过、0 失败、19 个私人存档跳过，分级、验收 9/6/3、git diff --check 通过。
>
> **UNCOVERED** Minecraft 实机控件排版、客户端行为和真实联机服务。
>
> 开发前主线 `49d08d340cce8f175e32272c48b86718fe3669af`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `3ed6154906c3767a41b9110f5f42b5e5d9b5b02a`
>
> **复核修订**
>
> 初轮只读复核发现，把其他控件也改成中文后，缺失分页项仍可能错误认领。修订时要求同文件、完整的相关控件组、动态显示、参数、格式与换行一致，存在错位或来源矛盾时不套用。新增全中文公开回归可复现上一提交，重跑原有转换与验收，另有全中文多缺行 88 组连续 264 次转换，核对 19,572 条已有译文。
>
> 上一轮候选 `dc4bf45941a339ef6b09e5d900e5abe5c873ee08`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。对修订候选按远端 SHA 与树重新取证。检查请求配置和值的引用位置、键号分配、系列校验及双语与仅中文的回填。上一候选在全中文伴随控件下仍可错位，追加的测试在其上失败，修订候选 24 组共 1,416 个字段均保留正确归属，并从两代导出重放四组完整面板。另从原包物品使用事件重新进入，保留真实请求组装，仅在传输边界模拟响应，672 次路径对照 984 次 HTTP、336 次 MIDI 及 336 组故障输入，完整实参、回调、状态与原包一致。未发现阻塞项，未执行实机或真实联网。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49097368867) 已通过，候选树 `34c0426bf8b7c47204b54c121ef086d2d5a42cc3` 与本地核验版本一致。

</details>

### B-M-333 Translate native CustomForm titles and keep preset history aligned (197, 332)

- [产品 PR #333](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/333) · Head `262193be0ce03836ecd492e32e07a0e1ae0df738` · 合并 `dea2e2f2b4d5a0f04c254dff24dcfa4bdbab5bde`
- 直接修复 [#197](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/197)（已关闭）、[#332](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/332)（已关闭） · 关联追踪 [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223)（OPEN）

> **复现与修复**
>
> 载具工坊 1.0.0（4c2e480a…）在固定基线和开发前主线上，灯光预设与车轮的标签、说明、按钮已能取到翻译，但原生表单标题仍传字面量。音乐播放器 v0.61（3aede969…）的浏览、管理、节奏游戏及地穴王国（e8c0b7a1…）粒子设置同样复现。按 [CustomForm 接口](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/customform?view=minecraft-bedrock-stable) 在构造器第二参数直接传 UIRawMessage，复用该节点已经分配的完整键。只处理能确认导入绑定的直接字符串，不新增键，不替换动态标题或可写输入。
>
> #332 在上述标题及同一组预设上复现，两基线仅中文回填时 34 个标记中错配 21 个，去掉两个位置后错配 22 个。长段精确命中被排除后，通用对齐会把余下的译文当成断开的旧段，另有同名实体占去脚本位置。接入标题前一并修正。对同时包含已确认字面标题和只读显示对象的原生表单，首项已经分配时保持脚本系列归属。预演先核对同文件中的格式、标签、按钮和文本系列，包括历史标记、已有原文、参数、换行、颜色、作者键和引用。没有足够证据时不采用该方案。未修改通用匹配的分值或优先级。
>
> 版本 2026.12.13-182。动态提示及下拉条目另见 #223。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 两个基线专项均失败 5 项，修订版本 9 项通过。全量 697 通过、0 失败、19 个私人存档跳过。分类检查、验收 9/6/3 与 git diff --check 通过。
>
> 125 组相同输入的主线和候选原包转换，包含首次导出、双语、仅中文、缺行、前轮导出原字节再回填两轮、配置开关，以及按旧版和新版导出制作的本地标记。候选 370 份脚本可解析。核对语言表和实际消费。未使用私人译文。载具另含整组 2,780 个中文字段、去色、跨组删行和自然中文对照。原始脚本始终来自样本。首次导出的三个样本只改变 12 个构造器参数，语言文件和工作表不变。
>
> 载具 5,025 条路径，核对 70,350 次实际显示值，含保存、拒绝、异常、方块失效及关闭。蓝图另跑 504 次，72 次保存结果与原包一致。播放器执行 155 条路径，含搜索、暂停、恢复、停止、方块与玩家两种管理入口、节奏游戏及无效歌曲。粒子菜单 78 条路径，含切换和忙碌重试。均为实际脚本加本地模拟接口。
>
> 另核对 19 个非目标样本，60,797 个文件字节相同，其余 8 个仅随机 UUID 及引用不同。
>
> 仅中文缺行回填时，重建的英文表在第二轮中会把补回的行放到末尾。原有行相对顺序、全部键值不变，中文文件和后续轮次稳定。未修改全局排序。
>
> **UNCOVERED** Minecraft 客户端显示、布局及平台原生接口，未连接实际联机服务。
>
> 开发前主线 `602f16392d97ff94a1f9f2a8bb155f66bf0c9ba4`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `262193be0ce03836ecd492e32e07a0e1ae0df738`
>
> **复核**
>
> **PASS**。重新核对线上基线、候选树、全部代码与测试差异，缓存及页脚版本同步。用独立的 ESM 模块对照八个构造器，涵盖第三方绑定、块与异常参数遮蔽、解构形参、动态入参单次求值、空格和消息对象。另从候选首次导出制作 12 个自然中文标记，独立删去四组的首行、同名实体项、预设及末行等。双语和仅中文分别连续三轮共 18 次，核对 55,182 条原有中文表记录和 78 处缺行，完整英文键值、脚本及同名实体归属一致，198 次实际标题及按钮取值与保存顺序正确。未发现阻塞项，未声称实机通过。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49099675762) 已通过，候选树 `4ffc4d13a4c311a0165c2dfb5a00313a50702ab0` 与本地核验版本一致。

</details>

### B-M-336 Localize live native form displays and retain control translations across missing rows (223, 334)

- [产品 PR #336](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/336) · Head `caeee45b5e92731ea94661b93af43f3b927c5ddd` · 合并 `fb76782b477bb2c6605f6c68a6263e9bda1c783d`
- 直接修复 [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223)（OPEN）、[#334](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/334)（已关闭） · 关联追踪 [#330](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/330)（已关闭）

> **变更**
>
> 核对原生 CustomForm、局部对象和实际读写位置。原有 ObservableString 继续用于读写、订阅与下载判断。只给确认只读的显示槽绑定 ObservableUIRawMessage，原回调只算一次。保留可输入对象、下拉数值与用户数据。只在真实下拉选项的显示位置放语言键。
>
> 复用已有原文和模板，新增一个短选项和三个进度变体。按原实参和可选后缀组织统计消息，包含拆行、百分号和 11 个参数。核对 [原生表单](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/customform?view=minecraft-bedrock-stable)、[选项](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/dropdownitemdata?view=minecraft-bedrock-stable)、[可观察消息](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/observableuirawmessage?view=minecraft-bedrock-stable)和[字符串读写](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/observablestring?view=minecraft-bedrock-stable)。
>
> #334 先验证同模块的原生下拉项、模板参数与旧导出，再校验出自实际控件的滑块、提示和开关。不放宽一般序列匹配，保留 #330 请求头的优先处理。旧主线与固定对照均复现下拉、分页错位，另复现五种滑块和开关单行缺译带偏相邻控件的情况。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原始 Music Player v0.61 的 SHA-256 为 `3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022`。旧、新版导出与测试译例均为本地构造，双语和仅中文连续三轮。每轮用原包脚本，复用上轮语言文件。另测旧请求头和选项开关。
>
> 用旧版 98 个和新版 102 个界面条目逐项删译，双语、仅中文、组合缺行共 600 组，每组 3 轮。1,800 次转换对照 183,600 处键值、两个模块的完整脚本和回退项。未发现串键。
>
> 135 组同输入对照，解析 1,080 份脚本，核对 12,954 个界面条目和回填，含 660 处缺失。两组禁用开关无变化。其余 133 组以真实模块在 Node ESM 回放 2,394 条浏览路径、399 条管理及异常路径、1,596 局节奏游戏，检查 114,114 次显示值、数字 ID、输入、HTTP 配置、下载及进度、计分和订阅。
>
> 用原包事件进入设置页，覆盖 7 个开关的所有组合、取消与超时设置。5,490 条路径，41,792 次模拟写入与原包一致。另对照 21 个非目标样本，568 份脚本、200 份语言文件在内共 66,245 个文件逐字节一致，另 8 个文件仅差随机标识与其引用。
>
> 新增公开检查 11 项，两个基线各失败 9 项，候选全部通过。全套 708 通过，0 失败，跳过 19 个私人存档。层级检查和验收 9/6/3、差异检查通过。版本 2026.12.13-183。
>
> **边界**
>
> Node 回放使用本地服务桩和模拟客户端，未连接歌曲服务。Minecraft 实机显示、字体、换行、联机与时序 UNCOVERED。#223 保持开放，另查演奏中拼成整屏的即时命中提示并待实机验证。普通管理页和动作栏的同名歌曲另见 #335。合成四音符全漏时原包只计三次，转换前后相同，未调整计分。
>
> 开发前主线 `dea2e2f2b4d5a0f04c254dff24dcfa4bdbab5bde`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `caeee45b5e92731ea94661b93af43f3b927c5ddd`
>
> **复核**
>
> **PASS**。重新读取线上差异、检查版本及树对象。改从原包物品使用事件和实际 API 模块的请求封装进入，用本地响应回放 14 份产物、784 条路径，含 392 条失败场景、1,148 个 HTTP 请求、392 个 MIDI 请求和 2,296 处头字段。核对原按钮分支和序号。在 15 份产物用原包压缩、分块读档、解压及解析合成谱面，以四种比例完成 60 局，比较 300 个画面快照、240 个音符和 4,470 次显示值。另在玩家及音乐盒两条管理路径核验 240 次滑块回调、音量、速度、暂停恢复及关窗清理。未发现本次范围内的阻塞项。演奏瞬间的整屏命中提示、普通歌名碰撞与客户端核验仍按上述边界跟进。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49102881772) 已通过，候选树 `700d1dea57c01324ae832d6cb261f6d5c47c8c88` 与本地核验版本一致。

</details>

### B-M-338 Preserve track titles in management and playback messages (335)

- [产品 PR #338](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/338) · Head `3717ffc7c837121e1a82523b8c46ba8eed54dc6b` · 合并 `6cbd31ffc798281c011a9be1504171674796bd7d`
- 直接修复 [#335](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/335)（已关闭） · 关联追踪 [#337](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/337)（已关闭）

> **问题与改动**
>
> 旧版把用户、存档和服务返回的歌名交给运行时查词。名为 Newest 的歌曲会显示成排序按钮的译文，Download 会成为下载按钮。原包 Music Player v0.61 的 SHA-256 为 `3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022`。两个基线都在管理页、下载、普通播放、音乐盒和节奏游戏的实际载荷中复现。
>
> 沿用原生界面词法绑定，只认同一播放对象的歌名、事件、计时、播放状态，以及向分块存档写入同一标题的 MIDI 下载回调。给模板的歌名实参传入字面消息，其他实参继续走原路径。只读取一次当前名称，将空值兜底与实际名为 Unknown 的歌曲分开。保留原包对在线曲名首尾空白的处理。
>
> **核验**
>
> 以本地旧版、固定版及候选导出制作翻译、调序和缺行输入，采用原脚本，双语与仅中文各连续三轮，另测八个选项组合。99 组同输入对照、792 份脚本。398 份语言文件、297 份工作表文件逐字节相同。291 份变化的脚本反向还原歌名实参及一次取值后与主线相同。两个禁用选项无变化。
>
> 其余 97 组，以实际模块和本地服务桩从物品事件进入。222 次下载、压缩、分块存档、读档及管理，888 个进度回调，444 次歌曲数据写入。玩家、音乐盒和节奏各 97 次，核对 16,943 个计时步、2,036 条动作栏、582 次空值及同名兜底区分。保留颜色、内部空白、标点、百分号、原始下载分支、音符、计分、时间和清理。
>
> 21 个非目标包和世界的 66,245 个文件逐字节一致，含 568 份脚本和 200 份语言文件。另 8 个文件仅差生成的 UUID 和对应引用。新回归两条基线各 5 项失败，候选 7 项全过。全量 715 通过，0 失败，19 个私人存档跳过。分层及验收 9/6/3、差异检查通过。版本 2026.12.13-184。
>
> **已知边界**
>
> #337 单独跟进历史模板。开拆行后套用旧四参数模板时，回放有 12 条动作栏重复进度。另有一组调换参数且去掉部分格式码的仅中文译例连续三轮回退英文。两条基线均能复现，候选与主线的对应语言文件、进度和参数数目不变，没有把该边界算作通过。Minecraft 实机及联机 UNCOVERED。
>
> 开发前主线 `fb76782b477bb2c6605f6c68a6263e9bda1c783d`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `3717ffc7c837121e1a82523b8c46ba8eed54dc6b`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。核验远端实际 Head、基线、源码树及全部差异。独立从已下载列表进入，重命名两块分段存储的谱面，重新读取、播放并停止。13 份产物、9 种名称含首尾空格、颜色、换行和百分号，共 117 次改名，核对 702 次存档操作、117 个管理标签、234 个附近玩家动作栏。另走玩家及音乐盒的暂停、循环、加速、跳转及禁用附近提示等 156 条路径，11,453 个计时步，429 条可见动作栏和 26 条隐藏路径，语句、名字、音符顺序和计时清理正确。#337 两条基线问题仍单独跟进，未发现当前范围内的阻塞项，实机未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49103945769) 已通过，候选树 `08af6326b0d315b27db9f6c5965ed1d551eab619` 与本地核验版本一致。

</details>

### B-M-339 Match playback message arguments to translated line layouts (337)

- [产品 PR #339](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/339) · Head `66777dd1dddf1aae286ddc12d802bf7c9722317a` · 合并 `ed2449607e42904fc2757fd5ce66a27a119c07fa`
- 直接修复 [#337](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/337)（已关闭） · 关联追踪 [#335](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/335)（已关闭）

> **修复**
>
> 旧版切换按换行拆分时，播放动作栏既可能把四参数译文交给只传歌名的消息，也可能只传出一行而丢掉时间进度。仅中文还会另建编号键，丢失原译文。沿用 #335 的歌名绑定，只在同一播放对象、单个动作栏、两个同类计时调用、受控两行格式下核验。要求资源包归属及历史键唯一，排除作者键、多包重名和签名冲突。
>
> 已有译文继续使用自己的参数布局。包括只保留歌名一行、用四个参数重排进度及省略部分格式码。未翻译或缺失时沿用当前选项，只更新等于旧原文的默认值。两处共享显示复用同一键，原有精确命中的语言补全顺序保留。不修改一般系列对齐优先级。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **证据**
>
> Music Player v0.61，SHA-256 `3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022`。以本地真实导出制备翻译、调序、缺行和未翻译输入。切换前后、原选项及双语、仅中文，固定对照 38 组有 19 组不匹配，主线 62 组有 35 组不匹配。
>
> 候选用原包脚本连续回填，182 组与主线逐份使用相同输入，其中 93 组纠正参数布局或沿用键问题。其余差异限定在两处动作栏消费点及目标语言行、仅含目标行的新增分区。另 16 组连续六次交替开关共 96 次。合计 278 份产物，2,224 份脚本。227 组核对工作表，51 组分别确认双语原文、译文与精确命中记录。原有中文键相对顺序稳定。
>
> 从普通播放、音乐盒和节奏游戏实际模块读入合成谱面，Node 回放 834 次。48,506 个计时步、2,015 条动作栏与预期一致，独立复算每项参数、颜色、换行和时间。21 个非目标包和世界均带历史语言对照。66,246 个文件一致（含 568 份脚本和 201 份语言文件），另 8 个仅随机标识与对应引用变化。
>
> 新增 10 项检查，两条基线各失败 8 项，候选 10 项全部通过。全套 725 通过，0 失败，19 个私人存档跳过。验收 9/6/3、分层和差异检查通过。版本 2026.12.13-185。
>
> **边界**
>
> 多种相互冲突的已译参数布局不强行迁移。旧产物如已丢失原译文，重新导入仍持有该译文的文件才能恢复。客户端实际排版、联机同步、音效及字体 UNCOVERED。
>
> 开发前主线 `6cbd31ffc798281c011a9be1504171674796bd7d`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `66777dd1dddf1aae286ddc12d802bf7c9722317a`
>
> **复核**
>
> **PASS**。逐份检查线上改动、版本和树。另用校验后的真实原包倒置模块顺序，分别保留两个模块名下的旧键，含中文调序、两种形态和格式变化。8 组输入各 4 轮，64 次合成谱面回放、4,752 个计时步及 232 条动作栏，对照原包的每个时间、进度、分行及歌名，包含当前时间和总时长相等的情况。另测同名资源包、作者段、双旧键、跨语言签名冲突、其他英文原文和重复参数六种情形，均未强制改写。未发现阻塞项。实机未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49105426122) 已通过，候选树 `7a968aa6975feae398a54d2e7d09288f9b9ab2e3` 与本地核验版本一致。

</details>

### B-M-341 Translate counter-backed hit feedback in native rhythm labels (223)

- [产品 PR #341](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/341) · Head `ae3dcb4d25c7cfe26a8d629d0554c4523a89e63b` · 合并 `64e2cb794ca5e1c0dd50f85fd638936ff1736613`
- 直接修复 [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223)（OPEN） · 关联追踪 [#340](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/340)（已关闭）

> **2026.12.13-186 · 演奏中的实时判定**
>
> #336 已接入设置、结算、下拉和搜索提示。实际演奏时，五处赋值把四类判定和对齐空格存入字符串，再将整屏音符、按键、判定、连击和时间一次交给原生 label。此前不会触发模板翻译。本次只处理这个显示行。
>
> 限定到可追踪的只读标题、局部累加字符串、独占一行的同一对象字段、填充表达式和紧随的统计计数。存在未掌握的赋值或计数冲突则跳过。两个漏拍分支合用同一条键。计数项分配独立键，避免与资源名同文串用，未改变其他调用的名称匹配优先级。
>
> 按模块预建匹配表。仅在指定整行完全相符时，把词本身拆成 translate，前后作为 text。原始字段、ObservableString、监听和计分仍读原值，不重复求值，不把判定用词注册成通用文本替换。
>
> 版本、双语更新记录及 10 项合成回归。原生 [CustomForm](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/customform?view=minecraft-bedrock-stable) 和 [ObservableUIRawMessage](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server-ui/observableuirawmessage?view=minecraft-bedrock-stable) 的客户端布局仍待实机。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> Music Player v0.61 原包 SHA-256 3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022。历史从实际导出填入本地译例，包含旧版、拆行、长译、四词同译及单缺多缺。原脚本 fresh、13 组双语与仅中文各三轮、8 组选项，共 87 组与相同输入的主线对照。696 份脚本可解析，关闭运行时或脚本时整包无变化。启用时仅 rhythm.js 与目标语言表有差异。171 份语言表共 22,723 处其他行及顺序与对照一致。
>
> Node ESM 模拟引擎执行 4 档缩放 × 完美、混合、全漏。1,020 局，59,670 次标签更新中命中 34,000 次，按原包逐帧独立核对指定行、英文回显、中文词头尾、按键、计分、粒子、音响、存储、重试和订阅。缺译独立回退。原包全漏时末音未计入的既有行为保留。
>
> 52 组后续回填中 50 组中文文件逐字节稳定。拆行转整行且仅中文时有 2 组原有非目标错位，主线和固定基线另行从原始导出重跑均复现，见 #340。四个新增判定键逐轮稳定。
>
> 另 21 个真实非目标样本，568 脚本与 200 份语言文件一致，66,245 文件相同，余 8 个文件仅新建包随机 UUID 有别。专测原主线失败 4、固定基线失败 6、候选 10 通过。公开 735 通过，私人存档跳过 19。分级 9/6/3 全通过，分级检查与差异检查通过。
>
> **UNCOVERED** 无 Minecraft 客户端。需确认演奏中译文的宽度、颜色、字号、换行以及动态刷新，#223 保留开放。
>
> 开发前主线 `ed2449607e42904fc2757fd5ce66a27a119c07fa`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `ae3dcb4d25c7cfe26a8d629d0554c4523a89e63b`
>
> **复核**
>
> **PASS**。只读复核 head、直接父提交、完整差异、版本与候选树。重新从压缩分块存档调用实际解压、曲谱及游戏逻辑，覆盖四档显示、同名与含格式的曲名，共 48 局 192 音符，1,728 帧实时判定的分段和前后文与原包一致，读写及订阅无偏差。另在实际输入事件中核对 48 次主动误按、关窗清理和 336 条错色、空格差异、近似文案等非目标输入，未命中字段均保留。复核未发现阻断，原有 #340 及实机排版分开跟踪。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49106552824) 已通过，候选树 `e730e055d0d4fd4317d3c5b212a3a1ee8d94c34a` 与本地核验版本一致。

</details>

### B-M-342 Keep native form translations attached across line splitting changes (340)

- [产品 PR #342](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/342) · Head `35119cdc848c994a44c44920a8c9ee7ae5a998a8` · 合并 `f4e04a6efc85d1bd2ec9d4af42c17c170709719b`
- 直接修复 [#340](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/340)（已关闭） · 关联追踪 [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223)（OPEN）、[#337](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/337)（已关闭）

> **2026.12.13-187 · 原生表单双向切换拆行**
>
> 真实模块同时登记整段提示和单行片段。拆行时省去整段，两个请求字段还会留下刻意跳过的槽位。切回整行后，过去的分配可能把完整新句填进这些位置。第二次仅中文回填时，普通序列匹配便会把排序的译文交给删除按钮，搜索描述也会丢失。
>
> 仅在已识别的原生下拉表单、原布局无法完整验证时，在独立上下文试排同一脚本的另一种布局。要求同文件、单行序列完全一致，并同时验证实际选项、原文、占位符、格式和换行。不允许目标文件中遗留的原文掩盖英文源冲突。
>
> 保留已有单行键，新增整句排到历史片段后。对已经被原始整句占据的旧请求槽位，必须有原文逐字命中。只有已有翻译的整句才可在启用拆行时继续使用整句。反向切换时，新的未译整句不能盖住已翻译的各行。
>
> 保留原生控件、订阅、原字符串和实际读写，不改 HTTP 参数或全局匹配优先级。新增 23 项永久合成回归，覆盖同名、缺译、交叉选项、冲突来源、参数重复、未译行与实际视图。版本及双语记录已更新。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> Music Player v0.61 原包 SHA-256 3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022。测试译例在本地写入实际工具导出，后续轮次直接把导出的文件放回原包，未改键号、占位符或排序。
>
> 与相同输入的主线逐组对照 406 组，包括 2 组 fresh、360 组固定/交替设置的双语与仅中文三轮、36 组旧工具已切换一次的历史、8 组选项。3,248 份脚本解析正常，805 份语言表中 42,267 条非目标记录与次序一致。关闭脚本或运行时以及无历史均与主线一致。
>
> 360 组核对 26,750 项键值归属，其中 16,860 项带译例、968 项单独回退。相同输入下主线 180 组共 852 处偏差，候选 0。固定设置续轮中文文件 120/120 字节稳定。重建英文文件 95 组字节稳定，25 组值相同但次序不同，10 组仅补行移位，15 组另有 #337 既存动作栏行移位，均在第三轮稳定。交替开关时允许未译整句按设置增减。
>
> 在 Node 中运行真实脚本，396 组共 2,376 个搜索、翻页、下载等流程、20,988 次目标提示验证，396 次取消后再确认删除，保留测试中的另一首歌。1,188 局演奏，逐项比对原包状态、曲名、分数、结算参数与原始订阅。实机仍为 **UNCOVERED**，另在 #223 追踪。
>
> 21 个真实非目标样本带历史回填，568 个脚本、201 份语言文件均一致，66,246 文件字节相同，另 8 个文件仅随机 UUID。原主线专测失败 17、固定基线失败 16，候选 23 全通过。全量 758 通过，19 私人存档跳过，分级 9/6/3 通过，差异检查通过。
>
> 修复适用于尚存译文的输入。旧结果中已经丢失的译文无法仅由剩余文本恢复，需使用仍有原译的导出。
>
> 开发前主线 `64e2cb794ca5e1c0dd50f85fd638936ff1736613`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `35119cdc848c994a44c44920a8c9ee7ae5a998a8`
>
> **复核修订**
>
> 首轮只读审查在网页同款 ZIP 读写路径上反转压缩包文件顺序，第二轮仅中文回填时重现了“删除”误用“上一页”，已否决该候选。复核发现无线索的文件排序会影响两张原生表单共用的标题和同一播放动作栏的默认名称。修订仅在单一行为包、已核定的播放模板及共用缺省值、同标题的唯一另一张原生表单均明确时启用。原顺序无法核对两组字段时，单独在临时副本试排，只有一种顺序能完整验证两张表单才沿用，不改压缩包文件排列或表单操作次序。两种原始顺序的永久回归在初版均失败，修订均通过。
>
> 网页 ZipFS 解包、回填、写出及重读 32 轮，256 个模块均可解析，核对 384 项保留译文、128 项实际界面提示以及取消、删除及结算。重新从原包生成前述 406 组，16,648 个输出文件和 1,218 份工作表与初版普通输入逐字节一致，另 21 包历史对照仍无额外差异。
>
> 上一轮候选 `0c5d00d59aaeb5bf6d679d7bed218c3fa3cd6efe`，以下一轮审核为准。
>
> **复核修订**
>
> 第二轮只读复核把 3 个关联模块扩至全部 6 种位置排列。在原先先登记普通播放的导出中，单独提前处理节奏模块，两个面板仍可通过历史核对，但 48 个组合中有 8 个将“无曲名”的默认标签分到了新键。本轮核对原播放模板所有者、对应的默认名称系列以及两个模块的实际引用。原有 2 组反序回归之外，新增仅对调一对模块的永久复现，上一个提交失败，本提交通过。
>
> 两种初始顺序、双向切换、双语与仅中文、六种排列的 48 组重新打包回放现已全部通过。核对 624 个键，192 处搜索/排序/删除/节奏入口文字、144 处节奏设置和重玩文字、48 组删除与结算。原来 406 组常规输入及 21 组非目标历史全部重跑，无新增差异。
>
> 上一轮候选 `2567907ea62e664f1d5bd2f11998dce1b788dc00`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。第三轮重新核对 head、父提交、全部变动文件、网页缓存和版本、两次修订及 23 项永久回归。按压缩包真实导出分别读取两个初始顺序和三模块全部六种排列的 48 组文件，另以空值、未定义、空字符串、同名用户数据和特殊字符直接执行普通与节奏两条播放路径。576 次均只读一次原始曲名，1,440 次动作栏载荷中 480 次默认标签命中其历史归属，960 次显式名称保持字面量。原包音符、计时、清理一致。未见剩余阻断。英文重建顺序边界已列明，实机在 #223 保留。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49109878217) 已通过，候选树 `b06357490cba947a7c75ffa2a02c1eaf4f43560e` 与本地核验版本一致。

</details>

### B-M-344 Preserve live dialogue keys while omitting disconnected language tables (227, 343)

- [产品 PR #344](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/344) · Head `4b427ff2b9515289d04d79cca59337a41006acff` · 合并 `d43238b8b5cfc648a5e0be784c2ea23916d529ff`
- 直接修复 [#227](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/227)（已关闭）、[#343](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/343)（已关闭） · 关联追踪 [#228](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/228)（已关闭）

> **2026.12.13-188 · 离线语言模块和聊天回复**
>
> 用 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 Verity 4.0.0 核验，SHA-256 `c47b43a120a254fab32a09896888eb37813dd16f25e4e473d4402468d3548d80`。两条基线都把入口外的四份词库和一个专用助手写入工作表。直接删除 #227 列出的 853 个键会误伤实际聊天。缺译时还会在同一组脚本的共享键和普通句子间发生错位。
>
> 从清单的[脚本入口](https://learn.microsoft.com/en-us/minecraft/creator/documents/scriptingintroduction?view=minecraft-bedrock-stable)追踪[静态导入](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)、[转导出](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/export)和[字面量动态导入](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import)。核对导出函数、源译配对表和专用助手，只有图外全为已验证的词库及助手时才过滤。入口、依赖、脚本解析或动态导入不明时保留原提取路径。
>
> 保持原分配顺序，原样保留离线脚本，只让真实调用方出现在工作表中。复用现有的词库位置保留逻辑，双语时先查原文。只有一个行为包且被重新打包时按旧生成区已有的脚本归属顺序分配。不采用作者键，文件重名时跳过重排。已编辑的词库专用行留在各自原语言文件，不复制给其他语言。
>
> 仅移除离线输入规则。对可达规则的分类另见 #228。没有改动聊天逻辑、游戏状态、网络接口或全局匹配优先级。没有上传样本、原始脚本或语言文件。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 公开测试 776 通过，缺少私人存档跳过 19。分级检查和验收通过，Mandatory 9、Compatibility 6、Exploratory 3。18 项定向测试在两条对照各失败 7，候选全过。工作区和暂存差异检查通过。
>
> 26 个脚本，21 个可达，5 个独立模块。四份词库 853 键加助手 8 键，保留 724 个共享键，仅排除 137 个专用键。六种语言新提取各 2,642 → 2,505 项。可达脚本和当前主线新提取逐字节相同，离线脚本和原包逐字节相同。输入规则 1,014 → 615 行，与基线扣除图外来源后逐项相同。
>
> 196 组含原包、本地自然中文及标记、旧版和新版导出、首轮双语、仅中文、缺行和六语言原字节回灌。每次都从原始脚本开始，每条回灌链连续三轮，双语起步的后续轮次回放实际导出的全部语言。5,096 个脚本解析，488,432 次可达键和调用文件核对。回灌后既有行相对顺序不变，缺行独立补齐，第二、三轮六语言文件字节稳定。旧版六语言完整回灌有 95 个专用键存在多语言差异，留在已有文件中保护翻译，不进入工作表。
>
> Node 以模拟的脚本 API 从实际入口加载全部 21 个模块，检查 141,904 次共享键登记和聊天载荷，588 次昼夜、洞穴问答。删除白天整句后两条基线都把地表夜间译文给了白天，候选仅缺失行回退。另以应用 ZipFS 打开并回读六种 ZIP 顺序的双语和仅中文输入，12 组均保留 2,492 个脚本键及 13 条整句中文。
>
> 21 个非目标样本新提取及 20 个非目标历史对照，仅新生成的 UUID 有差别。世界模板中缺数据库的两个用内嵌包路径，不算世界存档测试。
>
> Minecraft 实机 **UNCOVERED**。需要在实际客户端切换语言、验证白天和夜间回复及词库共用的对白。Node 只模拟脚本 API，不检验外部服务。没有原文的跨版本重写和已经损坏的历史内容无法凭字面信息可靠还原。
>
> 开发前主线 `f4e04a6efc85d1bd2ec9d4af42c17c170709719b`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `4b427ff2b9515289d04d79cca59337a41006acff`
>
> **复核**
>
> **PASS**。只读复核远端提交及基线、7 个文件的差异、20 处版本标记和历史回归入口。脚本图按行为包隔离，未解析的入口、表达式导入和其他未知依赖均返回常规提取。分配仍经过原词库，输出和调用方归属分开处理。原测试无删改。另走应用 ZipFS 加 CRC 回读，10 组依赖边界包含动态导入、不同入口和助手单独可达，另 8 组换序及缺行回灌，468 个脚本语法通过。以模拟已唤醒的背包道具从 handleVerityChat 输入实际玩家问题，经意图判定、回复选择和延时回调到 world.sendMessage，覆盖昼夜临界、地下和地表共 64 次。与原包对照原文、已登记事件数量和回调次数，19,936 次键和译文检查无串位。新提取、旧六语言和仅中文全译输出的 source_en_US.lang 同样没有离线专用行。实机和外部服务未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49112509863) 已通过，候选树 `7ddd62a0061b7bf83087c37296ce610fc94dc1b7` 与本地核验版本一致。

</details>

### B-M-345 Distinguish chat normalization and downstream input matching in translation sheets (228)

- [产品 PR #345](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/345) · Head `d97486f240ed41cbf7622ec610751169f13a109c` · 合并 `d765cedca415c01a8b7edd8d2f7b1215187cdc10`
- 直接修复 [#228](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/228)（已关闭）

> **2026.12.13-189 · 提问入口与下游匹配**
>
> [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 Verity 4.0.0，SHA-256 `c47b43a120a254fab32a09896888eb37813dd16f25e4e473d4402468d3548d80`。固定基线有 1,014 行，#344 已移除 399 个来自离线模块的分组。本次从可达路径实际输入“tìm làng”起查。原作者将它规范化为 `find village`，再经同义扩展、目标查找、意图评分，得到 `locate_structure` 和 `village`。此前的工作表漏了替换入口，却把数学运算词与普通输入映射放在一起。
>
> 核对规范化函数、实参、替换链、同义词遍历和追加标准词后，导出 5 组替换目标及 30 组同义扩展。示例仅展开可控的字面拼写，正则保留原样。不把标点、空白清理及日志替换当作新入口。同名入口与下游匹配分开汇总。
>
> 识别到此流程时在现有列后追加 `input_stage`。原文匹配、双路匹配、仅规范化后匹配和算术词各自标明，原有 615 行的相对顺序、内容和回答键不变。未验证的阶段留空，其他样本沿用原格式。
>
> 中英文 README 说明列值与用法。此表供译者提建议、作者核对及实现，不导入脚本。不改原包业务、匹配逻辑、运行时和语言键。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 13 项专项回归，原主线和固定基线均失败 6，候选全过。含同名异义表、错误结果变量、通配符、未消费的规则和相同回复。公开测试 789 通过，未随仓库提供的私人存档跳过 19。分级检查、Mandatory 9、Compatibility 6、Exploratory 3 及差异检查均通过。
>
> 原始脚本重新转换，含自然中文、历史标记及缺译，双语或仅中文起步各连续回灌三轮。双语起步后续保留全部导出语言。37 组共 962 次生成脚本解析通过。8,251 个包内文件、111 份其他工作表逐字节一致，原有 22,755 行记录除新增列外完全一致。
>
> 每组加载真实脚本在 Node 模拟接口。17 个规范化示例、106 个同义说法逐个命中，278 条输入对照原包，共 10,286 次规范化、目标和意图判断，222 次算术词及 111 条昼夜、洞穴聊天载荷核对通过。六阶段行数为规范化 5、同义扩展 30、原文 38、规范化后 22、两者兼用 551、算术 4。
>
> 21 个非目标包共 71 份工作表字节一致，包含更多生物和载具工坊的别名表，包文件差异仅自动产生的 UUID。无数据库的模板只覆盖内嵌包。未上传商业样本。
>
> Minecraft 实机 **UNCOVERED**。保留原作者的规范化、匹配优先级和回退。语言识别是启发式估计，建议结合词表原文和正则确认。
>
> 开发前主线 `d43238b8b5cfc648a5e0be784c2ea23916d529ff`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `d97486f240ed41cbf7622ec610751169f13a109c`
>
> **复核**
>
> **PASS**。只读核对远端头、主线父提交与全部 9 个改动文件。20 处版本引用同步，原有测试和常规别名列不变。检查 AST 从输入赋值、同义词追加到跨文件评分的条件，额外四个断开链路的变体均退回旧格式。另以应用 ZipFS 打开四组不同排序、拆行、目标语言与缺译组合并校验 CRC，104 个脚本解析正常，工作表均为 650 行。模拟背包唤醒、游戏时钟和延时回调，直接让原包及产物处理 48 个玩家消息，逐一对照 44 个显示结果、56 次回调和 80 项世界状态。含 12 次村庄剧情分支。实际分析时得到村庄目标，进入剧情时脚本会优先发送原作者剧情回复，处理和原包一致。未把意图分数误作最终回答。语言推断仅作提示，未实机验证。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49113522312) 已通过，候选树 `a697ab42da50c1610453151b157356b77788c038` 与本地核验版本一致。

</details>

### B-M-346 Export block aliases from player name tags and exclude potion component IDs (226)

- [产品 PR #346](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/346) · Head `ab3bb7a97a550b8f322fd9d962c85b23ba75bed9` · 合并 `cb8cbe93f820a0ff004e51c95f994401f8f89c77`
- 直接修复 [#226](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/226)（已关闭）

> **2026.12.13-190 · 别名按来源归类**
>
> [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 更多生物！原包 SHA-256 `1c9eb7e1386f17c878929fbe6acbf5effffcae39bd7e85fe719ffd00ca96d4fe`。固定基线和本次主线都导出一条空目标的触发行，把 11 项内部药水规则的 14 个标识合并在一起。玩家实际输入的树懒命名牌走另一条路径。
>
> 沿物品组件、效果 ID、规范化和数组查找核对用途。组件类型在样本里有五个不同导入别名。只跳过内部专用表，存在其他读取则保留普通扫描。
>
> 核对名字输入、作者的规范化函数、对象索引和 BlockTypes 注册表兜底，按方块 ID 汇总 38 个别名为 17 行。复用前一版的 `input_stage` 列和建议列，标明 `name_tag`。中英文说明同步。
>
> 只调整工作表，不改脚本、药水效果、匹配顺序、名称或方块 ID。没有使用混淆变量名识别，也未上传样本或商业脚本。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 14 项公开专项全部通过。旧主线失败 9 项，固定基线自带的旧 CSV 解析把两行并为一行时失败 14 项。另用同一个现行读取器对照，各旧版均失败 9 项，候选全过。公开测试 803 通过，未提供的私人存档跳过 19。分级检查、Mandatory 9、Compatibility 6、Exploratory 3、工作区和暂存差异检查通过。
>
> 43 组真实转换包括原包、旧版和新版输出、本地中译、分别缺两种显示键、全语言、去英语、仅中文、关闭运行时、关闭脚本、拆行、烘焙及其他目标语言。各历史分支从原始脚本连续三轮回灌，双语起步后保留全部导出语言。42 组开启脚本时均逐个匹配 38 个别名及其方块，关闭脚本时不生成别名表。除目标表外 129 份工作表和 29,373 个包文件逐字节一致。
>
> 逐次解析和加载完整脚本，在 Node 模拟物品与方块注册表。树懒输入 11,438 次，包含大小写、空格、连字符、下划线及命名空间。另核对 215 次注册表回退与 172 次未知或空输入，任务队列内的方块、原标签和初始搜索位置未变。12,771 次物品输入中 8,428 次匹配到效果，逐一比对原作者的效果 ID、视觉效果和等级。事件订阅和计时器数量一致。
>
> 21 个非目标样本 71 份工作表逐字节一致，含载具工坊和 Verity 的别名表。575 个脚本解析通过，包文件差异限随机 UUID。两个缺数据库模板只测内嵌包。
>
> Minecraft 实机 **UNCOVERED**。表格仅用于建议，方块别名实际生效仍由作者实现。碰到无法证明的物品规则，保留原有扫描。
>
> 开发前主线 `d765cedca415c01a8b7edd8d2f7b1215187cdc10`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `ab3bb7a97a550b8f322fd9d962c85b23ba75bed9`
>
> **复核**
>
> **PASS**。重新核对远端提交和父树、8 个文件差异、脚本识别与原有工作表合并路径。20 处页面版本标记同步，未改既有断言。复核阶段改走应用的 ZipFS，原始包及七个只在内存调整输入的反例与扩展示例共 8 组，5,464 个文件导出后逐项比对并校验 CRC。换组件、增加其他读取、切换来源或缺注册表均保留应有回退。模拟作者在别名表加入“泥砖”后，中文和带下划线的输入在原树懒逻辑中指向相同方块，核对 230 次对象查找、194 次队列结果、4 次未知命名和 56 个药水效果。别名表不回写脚本。Minecraft 实机未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49114567127) 已通过，候选树 `398f3bc4afa408972485f2f1ac9361d607ecf85c` 与本地核验版本一致。

</details>

### B-M-349 Resolve the two Soul Craft harvest message fields at their display site (191)

- [产品 PR #349](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/349) · Head `7b4c7eba1cc0a051f5ba07d9b84e0d8f2a7a4d9f` · 合并 `88db4afd864ebe3154d6d52b7479d091b579bdc5`
- 直接修复 [#191](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/191)（已关闭） · 关联追踪 [#347](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/347)（已关闭）、[#348](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/348)（已关闭）

> **根因与改动**
>
> 原生成脚本把收获提示的实体标识和稀有度都交给通用运行时查词。两者是内部标记，查不到显示名。现在只对已确认的类型拆分、稀有度枚举、掉落表和对应消息，复用现有实体名称键，另建两条稀有度键。30 个名称直接匹配，1 个改名项由普通和稀有两条一致的注册佐证。遇到不认识的名称或证据冲突，保留原参数回退。没有改写业务字符串、玩法、其他提示或小写词条的全局提取。
>
> **样本与验证**
>
> Soul Craft Add-On 1.0.9，soul.mcaddon，SHA-256 `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75`。原始 BP scripts/main.js 完整加载，模拟服务器接口，从实际登记的 20 tick 回调入口重放。固定和主线两套基线共 124 个已知实体与稀有度组合均只显示内部值。
>
> 91 组原包转换，含两种基线导出、本地中文标记、改换占位顺序、同译、分散缺行、双语及仅中文连续三轮。每轮只送回实际语言文件，脚本来自原包。两份脚本逐组通过 Acorn。31 个实体 × 两档 × 11 组边界，62,062 次与原包对照，22,568 条提示分别检查两种语言的实际键、颜色和参数。另有 819 个未知值回放。概率边界、玩家距离、物品判断、掉落、清标签与调用顺序一致。
>
> 与开发前主线 13 组相同输入逐文件比较，每组只有一行脚本和资源包两份语言文件变化。原有键值与顺序保留。21 个非目标样本的 574 个脚本、200 份语言文件及 72 份工作簿内容未变，其余差异仅为生成的 UUID。
>
> 新增公开 16 项，两套旧基线各失败 8 项，候选全部通过。全量 819 通过、0 失败、19 项私人存档跳过。分级 9/6/3 全过，分级检查、git diff --check 均通过。页面版本 2026.12.13-191。
>
> **边界**
>
> 15 组仅中文且对照标记移除了物品名色码时，第 2 轮重建英文文件有顺序差异，第 3 轮稳定，键值及中文文件未变。基线的旧附魔提示串译、同名物品挤掉旧脚本行分别跟进 #347、#348。
>
> Minecraft 实机 **UNCOVERED**。原包回调查询的是 ntap:*，实体定义使用 ssmc_sc 命名空间，包内只找到 ready_for_drop 标签的检查与移除。模拟输入验证的是实际回调，未证明原包在游戏里能自然触发，未改动原触发规则。[RawMessage 结构参考](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server/rawmessage?view=minecraft-bedrock-stable)。
>
> 开发前主线 `cb8cbe93f820a0ff004e51c95f994401f8f89c77`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `7b4c7eba1cc0a051f5ba07d9b84e0d8f2a7a4d9f`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。单窗口独立复核。重新核对远端 7b4c7eb 与主线、6 个文件的完整差异和新增断言，逐一从行为包 95 个实体定义反查资源键。用 app.js 的 ZipFS 重新读写并校验 CRC 与 26,915 个文件内容，7 组包含原包、反转顺序、三语言、拆行、关闭运行时、别名证据缺失或冲突及额外字典读取。重新打开成品后，把多实体同帧送入真实注册的回调。462 个个体中 306 条使用已确认的资源名，24 条未知或不确定映射保留原值，132 条属于关闭运行时或无法证明表唯一的对照。14 份脚本语法与 2,754 次翻译键检查通过。没有新阻断，已知历史问题不由本改动引入。原包事件自然触发及客户端呈现仍需实机确认。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49117506000) 已通过，候选树 `0b027442eb7e374389054407673fdc0983b14047` 与本地核验版本一致。

</details>

### B-M-350 Keep Soul Craft enchantment notices in their own translated slots (347)

- [产品 PR #350](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/350) · Head `0459efa58338cdcdcfc16759dbd05d4ebc2381cb` · 合并 `e1dc7591ed41394d6de14884ab3a74f7b49261ab`
- 直接修复 [#347](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/347)（已关闭） · 关联追踪 [#348](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/348)（已关闭）

> **范围与原因**
>
> 灵魂工艺的附魔交互和其它提示共用一组键。只有译文时，以文本长度和格式打分的通用对齐会跨过缺行，让后续事件拿到另一行的译文。原包删除第 5 号中文行之后，重置、插入、重复三次事件依次用了 5、3、4。固定基线与开发前主线均复现。
>
> 本次仅为同时具有收获参数、附魔书标签和交互函数的脚本检查导出记录。限定同一文件与工具标记下的单一简中语言，检查原文归属、占位序号、换行及作者自有键。若收获和冷却两条消息都缺失，用同一脚本的附魔计数和命令参数进一步核对。缺译单独补原文，双语仍按原文认领。保留原有的交互、物品、声音、状态和延迟，不改其它脚本的通用对齐。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> Soul Craft Add-On 1.0.9，soul.mcaddon，SHA-256 `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75`。原脚本和两套旧版导出加本地标记，含 13 行逐项缺失、多缺、同译、只保留一条、占位顺序调整、双语明确调换原文及双语和仅中文各三轮。每次用原始脚本和上次实际输出的语言文件。
>
> 开发阶段 145 组，30 组与改前主线同输入逐文件比对，12 组完全一致，其余 18 组仅消息映射和相关语言文件变化。最后将作者键校验覆盖到没有索引表的包后，同一候选再覆盖 62 组，检查全部成品文件散列、Acorn 与真实回调。
>
> 最终候选的 62 组共 238,266 个文件与开发阶段相同输入的产物一致。完整加载原脚本和各候选，在模拟服务器接口下执行 1,550 个交互步骤，1,178 次实际消息逐一检查键、中文和英文，包括插入、归还、重复、上限、成功、收获、两个冷却入口、饰品与首次加入。状态、物品、声音命令、顺序和延迟与原包一致。
>
> 21 个非目标回填样本包含 574 个脚本、201 份语言文件和 72 份工作簿，全部相同，其余仅自动生成的 UUID 有差异。新增 15 个公开用例，固定与开发前主线各失败 9 项，候选全部通过。全量 834 项通过、0 失败、19 项私人存档跳过，分级 9/6/3 均通过，分级检查和 git diff --check 通过。网页版本 2026.12.13-192。
>
> **边界**
>
> 32 次连续回填中 9 次仅中文第二轮重建英文文件时，新增行移到历史追加位置。已有条目的相对顺序、全部键值和中文文件不变，第三轮稳定。已被早期转换覆盖且没有备份的译文无法恢复。物品名复用导致独立脚本行丢失的问题单列 #348。Minecraft 客户端实机 **UNCOVERED**。
>
> 开发前主线 `88db4afd864ebe3154d6d52b7479d091b579bdc5`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `0459efa58338cdcdcfc16759dbd05d4ebc2381cb`
>
> **复核**
>
> **PASS**。单窗口独立复核了 0459efa 的远端文件树、主线、7 个文件的完整差异和回归断言。从 app.js 的 ZipFS 反转打包次序，经导出再打开并校验 CRC，12 组共核查 46,140 个文件。4 组有效输入逐一核对 14 个实际发送点，包括重复冷却提示。7 组无标记、同名作者键、原文移动、超界历史、参数冲突、交互函数或标签不同的变体均未使用新规则。作者键探针首次未能插入测试行，已直接插入标记前重跑。最初对关闭运行时也期待有 14 个调用被改写，实测没有。三版本核实这条非默认路径原本会整份回退，#351 独立跟进，当前 PR 没有引入。另验关闭注入时原脚本不变，导出的 13 个提示全部对应正确，两个旧基线各错 5 项。未发现本次新增的阻断问题。实机仍未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49119710050) 已通过，候选树 `7000b663598bec05ebb9e6ab69fe231fa6ae4b39` 与本地核验版本一致。

</details>

### B-M-352 Preserve Soul Craft lore check records across item name matches (348)

- [产品 PR #352](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/352) · Head `6463c04994687355ee6d8fc5ba1db2dea2fd642a` · 合并 `84765d5305a56bdb6b191d2d05fbfbcb27658444`
- 直接修复 [#348](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/348)（已关闭） · 关联追踪 [#347](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/347)（已关闭）

> **问题和修复**
>
> 在 Soul Craft Add-On 1.0.9 中，旧文件的物品名会被用于脚本附魔检查的独立记录，导致脚本中文消失。固定基线和开发前主线均能复现。只在辨认出采集表、附魔书和 getLore → some → includes 判断链后禁用这些节点的同名物品别名。仅中文历史沿用 #347 的窄范围序列校验，依靠同文件的计数和冷却模板、占位符及原文证据确认归属。保留作者原字符串判断、原有键和分配顺序。版本 2026.12.15-193。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 新增 26 项永久断言。固定基线和当前主线各失败 19 项，候选全部通过。完整测试 860 通过、0 失败、19 项私人存档跳过。分类检查 15 项，验收 9 / 6 / 3，差异空白检查通过。
>
> 真实 soul.mcaddon，SHA-256 `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75`。原包首轮、双语与仅中文标记、缺行、同译、旧版本及有原文证据的换号等 130 组。每次都用原脚本，含 86 组上轮语言文件原字节回填。逐组解析两份 JS，核对 5,850 个映射。44 组同输入主线对照共 169,092 个文件，改动限于注册表和目标 str 序列，含首轮在内 6 组完全相同。
>
> 用 Node 加载实际模块，49,920 次 entityHitEntity 回放与原包一致，含 7,280 次触发。相邻交互 3,250 次、检查通知 2,470 条。21 个非目标历史回填的 574 份脚本、201 份语言文件和 72 个工作簿结果一致，8 个清单差异仅随机 UUID。
>
> 仅中文回填中 13 组第二轮重建英文时，原先缺失的行位置变化，已有行相对顺序与所有键值均保持，第三轮稳定。已被旧版本删除且无备份的译文只能补原文。实机显示及自然触发为 UNCOVERED。
>
> 开发前主线 `e1dc7591ed41394d6de14884ab3a74f7b49261ab`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `6463c04994687355ee6d8fc5ba1db2dea2fd642a`
>
> **复核修订**
>
> 首次审核时用 ZipFS 调换两个脚本在包中的先后顺序，发现重复打包的类型名称会使主脚本记录在 45 和 49 条之间变化，导致整段仅中文历史错位。另一个独立探针复现了删除计数模板并删掉附魔行的错位。修订限制在已确认的脚本组合，按两个模块以前的记录归属恢复提取顺序。缺少库记录时仅在现有长度不够、另一顺序预演通过完整序列校验后才切换。相邻模板缺失时须有同一文件中其它动态条目佐证。
>
> 真实包调换两个脚本顺序，两个方向分别回填双语、仅中文、完整和分散缺行，连续三轮共 24 组。修订前主线 24 组失败，首版候选八种首轮亦失败，新版 24 组的 1,776 条记录、1,296 个脚本注册全部正确。真实包另验证仅缺计数、仅缺冷却和两条都缺时再缺一条附魔译文。ZipFS 的 7 组输出重新读回且逐项核对 CRC 和内容，含无注入、第三目标语言、换号与非说明来源对照。原 130 组和非目标样本重复执行。
>
> 上一轮候选 `e242bb6e733cdf9b7c33443dbd7a5163fade37e8`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。重新核对修订后 6463c049 完整差异及两条基线。独立复审确认同目录两份脚本、声明和非作者历史的限制生效，试算使用 OverlayFS。额外三组缺动态模板的仅中文归属 135 条全部正确，24 组互换顺序的两套历史各连续三轮无漂移。另直接加载 11 份第三轮生成模块，495 个实际运行时查键均正确，原附魔事件逐字保留。按相反的目标语言顺序重打压缩包并核对 3,843 个文件的 CRC 与内存内容。未弱化已有测试。若原始记录和动态证据同时大面积缺失，仍沿用旧匹配，实机 UNCOVERED。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49556675227) 已通过，候选树 `530f6046187180d8420a7e168de7a5c179928599` 与本地核验版本一致。

</details>

### B-M-353 Translate the selected effect message in a single tellraw node (192)

- [产品 PR #353](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/353) · Head `4853038d8a064890a634afbdc04bdf98afd20cc3` · 合并 `1384ed054e525e5443d198a0349674cf228ffe68`
- 直接修复 [#192](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/192)（已关闭）

> **修复**
>
> 灵魂工艺 1.0.9 的九条效果提示已在生成脚本中登记，但只含动态插值的命令模板没有可抽取的静态正文，原来直接返回。对本地字面量效果表、所选行和紧邻的同一接收者 addEffect 调用进行核对，只处理单个 @s 文本节点。复用现有 J 转义和 C 精确查表，保留未知文本、原有选择逻辑与冷却。未修改提取顺序和运行时库。网页及资源版本 2026.12.15-194。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 固定基线与开发前主线的 9 项新增测试各有 5 项失败，候选全部通过。含两种结果的实际命令与旧译、引号、换行、反斜杠、同名用户输入、其它选择器和关闭运行时。完整测试 869 通过、0 失败，私人存档 19 项跳过。分级检查 15 项，验收 9 / 6 / 3 全过。差异空白检查通过。
>
> soul.mcaddon 的 SHA-256 为 `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75`。原包首次及完整标记、缺行、旧版历史、原文换号等双语和仅中文转换合计 34 组，含 22 次语言文件原字节再回填。解析 68 份 JS，逐组对比主线共 130,662 个文件，只有目标命令一处变化。四份基线产物 36 次均输出原文。
>
> Node 运行完整生成模块并触发 itemUse，918 次所选效果均提供相应的单层 translate，覆盖全部 9 项和冷却截止边界。204 次冷却中提示及 102 次非骰子输入通过。核对参数、选择、目标、调用次序、保存和冷却值。21 个非目标历史回填，574 份脚本、201 份语言文件、72 份工作簿相同，8 个清单差异仅随机 UUID。
>
> 实机字体、客户端显示和实际重载后的持久化 UNCOVERED。
>
> 开发前主线 `84765d5305a56bdb6b191d2d05fbfbcb27658444`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `4853038d8a064890a634afbdc04bdf98afd20cc3`
>
> **复核**
>
> **PASS**。独立复审 4853038d 和六个文件的完整差异，确认只改写单个显示节点，未弱化历史断言。复核 34 个真实模块的 306 次随机区间边界、306 次距冷却结束 1 毫秒、34 个无关物品，对比原作者效果调用 → tellraw @s → 保存的顺序和参数。另在 4 个完整生成模块的事件体中独立改变消息，108 次已登记值查键、132 次未知内容回退均正确，包括引号、反斜线、控制字符、假 JSON 和空串。ZipFS 输出压缩包读回后 3,843 个文件与内存转换哈希相同。实机仍未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49559076099) 已通过，候选树 `4d6cdd84980d701052bd067c7b8f17b5bf84011e` 与本地核验版本一致。

</details>

### B-M-356 Keep static script translations when runtime injection is disabled (351)

- [产品 PR #356](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/356) · Head `67873106a54635e3797c33ab5ad3a8f936e3745f` · 合并 `ecdae36d55150082378af70745a3214155596024`
- 直接修复 [#351](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/351)（已关闭） · 关联追踪 [#354](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/354)（已关闭）、[#357](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/357)（已关闭）

> **原因和改动**
>
> 关闭注入后，带插值的提示、依赖 J/TJ 的命令、ID 格式化和原版下拉项仍可能令整个模块依赖运行时，最后被安全保护整体退回。现在保留提取与分配顺序，只写入可独立运行的静态改动。无法安全改写的表达式沿用原调用。检查动态命令原位参数，丢失、重排或依赖运行时辅助函数都不改写。仍识别名称格式化函数以保留选项译文。保留整文件安全保护。版本 2026.12.16-195。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **回归**
>
> 增加 13 项永久断言。首批 12 项中固定基线与开发前主线各 9 项失败。独立复核另发现二元加法改成模板字符串会改变对象转换方式，已加断言并修复。候选 13 项全过。Node 22.24.0 完整 882 通过、0 失败，19 项私人存档跳过。分级检查 15 项，验收 9 / 6 / 3 全过，差异空白检查通过。
>
> Soul Craft Add-On 1.0.9，soul.mcaddon SHA-256 `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75`。关闭注入，固定版 3 组和主线 9 组均出现整文件回退。候选原包、旧版和缺行历史双语及仅中文连续三轮，共 25 组。未产生运行时引用或内部错误，语言映射和原有键序列保留。Node 加载实际生成模块，625 个事件场景、275 次静态提示查键、200 次动态提示原文、300 次骰子和冷却等调用均与预期一致。默认开启的 9 组逐文件相同。
>
> 关闭注入另测 17 个样本，解析 442 个模块。内部回退警告从 74 次降至零，改动限于原先回退的 51 份脚本，没有新增运行时引用和调用次序差异。171 份语言文件及 54 个工作簿一致。默认开启的 21 个历史样本中，574 份 JS、201 份语言文件及 72 个工作簿一致，8 个清单差异仅随机 UUID。
>
> 开发中用 Bedrock Reimagined 的隐私选项发现过跳过名称识别会漏提取，已补回并加入回归。该包仅中文历史的另一个旧问题在前后版本均复现。正文混用选择器与插值的默认模式问题另见 #354。以上均为脚本与产物验证，Minecraft 实机仍为 UNCOVERED。
>
> 修订后另测 12 个转换与求值场景，17 包复验 59,011 个文件一致。含二元加法的动态目标保留原表达式，模板插值仍可改写。作者在模板中直接写入与内部占位符相同的私用区字符会触发既有异常，另行处理。
>
> 开发前主线 `1384ed054e525e5443d198a0349674cf228ffe68`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `67873106a54635e3797c33ab5ad3a8f936e3745f`
>
> **复核**
>
> **PASS**。复核最终提交 67873106 和 6 份文件，实际树与已测树 4c2ec09a 一致。首轮发现从二元加法改为模板后对象转换方式可能改变选择器，修订后原例仍取 @s，模板仍按作者方式取值。13 条专项及另 12 个独立求值场景通过。17 份实包重验源包与 133 份历史输入哈希，59,011 份产物与前次对照一致，其中 442 份 JS 均重新解析，0 新警告，未再触发整文件回退。历史私用区冲突单列 #357，开启注入的混合选择器另见 #354。实机未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/49599532398) 已通过，候选树 `4c2ec09a985bd67df7a8f2d67af7491048c076c1` 与本地核验版本一致。

</details>

### B-M-358 Preserve waypoint privacy and icon selections on reimport (355)

- [产品 PR #358](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/358) · Head `5a98c7a132aa5e01f588f282f0b6b721205f7380` · 合并 `4c3ed297a57eb884cbdc81830e1ee4cbf467e55e`
- 直接修复 [#355](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/355)（已关闭） · 关联追踪 [#351](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/351)（已关闭）

> **根因与范围**
>
> Bedrock Reimagined 的图标选项会被同名物品或实体键认领，后面的隐私模式就可能错用图标槽位。现在只在变更图标和访问模式两个下拉框、资源名、回调与选项表互相吻合时分开处理。仅中文历史还要验证整个系列及占用情况。旧版英文行已经错位时，仅在原图标和模式归属都有证据时修复，不从不存在的备份推测译文。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> 网站版本 2026.12.16-196。Node 22.24.0 公开测试 896 通过、0 失败、19 项私人存档跳过。新增 14 项断言，分级 15 项和验收 9 / 6 / 3 全过。
>
> Bedrock Reimagined 1.0.6，SHA-256 `1dd39f1424881a94348805984818f5073acd23f45bdb83ec418bb29fdbfa4be9`。固定版、原主线和 #351 初版均复现四项隐私译文丢失。初审退回了旧英文图标位置损坏和同名 Public 实体两例，修订后覆盖原包、双语、仅中文、分散缺行、图标及隐私项全缺和连续回填。
>
> 独立验证 32 组，逐一核对 997,312 份文件，4,160 场交互、870 次标签查询。初次导出一致，历史差异仅限目标选项登记、对应语言行和补全段标题。核对图标路径、默认索引和实际选择。关闭注入不添加运行时。
>
> 边界：无历史备份时无法恢复此前已被删除的人工译文。连续回填时其他词条及两份 UI 的原有变化未归入本项。Minecraft 实机与多人联机未覆盖。
>
> 复核 #351 合并后的候选，用原来的 32 份输入重新生成，997,312 份文件摘要均与已审查版本一致，未发现解析错误。
>
> 开发前主线 `ecdae36d55150082378af70745a3214155596024`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `5a98c7a132aa5e01f588f282f0b6b721205f7380`
>
> **复核**
>
> **PASS**。核对最终 Head 5a98c7a1 与 7 个文件的完整差异，生产改动只涉及特定下拉列表识别和历史键归属，保留 #351 对命令目标和二元加法的保护。已重新验证 #351 的 13 项、路标 14 项及两种历史下交替开关注入 8 轮。修订后的 32 组重新导出文件哈希逐一比对一致，原有受损记录、同名实体和缺行用例通过。实机未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50336288654) 已通过，候选树 `19412c0de67dc6a94f7b2abe917ea54894b838ae` 与本地核验版本一致。

</details>

### B-M-359 Preserve script commands containing literal placeholder tokens (357)

- [产品 PR #359](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/359) · Head `57eb2194359f234389d593569b463187784e8588` · 合并 `688c4f6e4e8bda35b9396a3f66fcddbc53934dc9`
- 直接修复 [#357](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/357)（已关闭）

> **根因和修复**
>
> 脚本命令把作者写入的私用区字符与数字组合当成内部参数编号。模板目标中出现这种内容时，渲染可能访问不存在的表达式，也可能误用恰好同编号的真实参数。
>
> 在建立占位符前检查作者的字面量片段，包括相邻常量、JS 转义和 JSON 的 Unicode 转义。冲突时保留原命令，继续按既有逻辑登记语言键。曾试过提早跳过整条命令，独立复核发现仅中文回填会让后续译文前移，本版已改正并加入回归。原命令本身不会套用译文。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> Node 22.24.0 公开测试 912 过、0 败，19 项私人存档跳过。分级检查 15 项，强制 9、兼容 6、探索 3 全过，两项差异检查均通过。
>
> #357 专项开发前 2/16，初稿 8/16，修订版 16/16。三类标记，覆盖实际字符、转义、拼接、混用真实插值及合法对照。回放核对命令、参数求值和前后静态消息。仅中文和双语回填均核对相邻命令实际引用的译文，注入开关分别验证。固定基线亦可复现冲突，三条命令的回填对照在固定版与开发前均未串译。
>
> 以同一批原包及历史语言文件对比本次开发前主线与候选。开启注入 21 组，关闭 17 组，合计 121,463 个文件，含 1,016 个可解析的 JS、372 个语言文件，另核对 126 份工作表。仅 8 个文件有随机 UUID 差异。
>
> **UNCOVERED** 实包中没有确认同形碰撞，正例来自脚本夹具。未运行 Minecraft 客户端。
>
> 开发前主线 `4c3ed297a57eb884cbdc81830e1ee4cbf467e55e`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `57eb2194359f234389d593569b463187784e8588`
>
> **复核**
>
> **PASS**。重新读取 `57eb2194` 对 `4c3ed297` 的完整差异，代码只在脚本命令渲染前识别三类碰撞，普通命令仍按原路径处理。初稿的相邻串译已通过保留提取顺序修正。独立增测 48 组私用区标记与混合插值，核对执行原文、参数求值以及后两条实际译文。与 38 组同输入实包对照一致。现有测试未削弱，版本及 20 处页面引用一致。未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50338440660) 已通过，候选树 `70eddaf7bd1cfb17730ed3b71bbe9dacfb439be4` 与本地核验版本一致。

</details>

### B-M-360 Resolve AdventureCraft guide and staff form labels (190)

- [产品 PR #360](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/360) · Head `ab6de6154c67f38f9949f57218708293bfd102df` · 合并 `d340e38c1499da995e55d64446ad01dc3461f384`
- 直接修复 [#190](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/190)（已关闭）

> **根因与改动**
>
> 冒险工艺 1.2 的指南和法杖表单把英文文案直接作为翻译键，槽位数字和已选咒语也被拼到查找键里。固定版和开发前的生成脚本都保留了原包的错误查找。
>
> 只在匹配原生表单、导入及配套咒语定义的脚本中适配显示。复用本文件已分配的标题和模板键，槽位数与咒语分别作为参数传递。排除 UI 路由、原生动态键和运行时传入的其他键。未改提取顺序、分支、物品状态或图标。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原包 SHA-256 `6795f8f032bc98f075d11e641ed3f67232af8a5b1fdd22494cfb61ba45827b42`。原包、双语及仅中文标记稿各三轮回填，共 7 对。对比开发前主线，每组 5,212 个文件仅 `scripts/octovon/drag/forms.js` 改变，语言文件、词条和认领记录一致。累计 560 个 JS 模块解析通过，21 份工作表与验收产物一致。
>
> 9 项永久测试。Node 回放每组 29 个场景，包含指南五处、未选、空槽、22 种咒语及合法动态键，31 条定制译文未串位。另核对仅输出中文及中文烘焙。
>
> 关闭运行时只修正静态部分。开启多行拆键时，两个多行指南按钮和法杖动态内容缺少可复用的整串键，保留原行为。**UNCOVERED** 客户端排版及游戏内交互。
>
> Node 22.24.0 公开测试 921 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `688c4f6e4e8bda35b9396a3f66fcddbc53934dc9`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `ab6de6154c67f38f9949f57218708293bfd102df`
>
> **复核**
>
> **PASS**。核对 `ab6de615` 与 `688c4f6e` 的差异，生产脚本、测试和依赖文件与被测版本逐项一致。单独回放 29 个场景，核查 UI 路由、咒语合法键、槽位、图标和物品状态。另测拆行、关闭注入、烘焙等九组设置，拆行和关闭注入保留上文所列限制。原有测试无删减。未发现新增阻断问题。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50339278518) 已通过，候选树 `e5a9b1b1291289f5a99cb17252949c01d10cbf84` 与本地核验版本一致。

</details>

### B-M-361 Translate the active mode in Effortless Building placement messages (170)

- [产品 PR #361](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/361) · Head `65c378c5ff2426fba2363e4be49ba07fab2435dc` · 合并 `86c76ad25dd85f1c1109c6ff7d4b130b11e18a8e`
- 直接修复 [#170](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/170)（已关闭）

> **EB-1 · 轻松建造 5.0.0**
>
> 预览已有模式名称，放置成功的两条提示却直接传入内部标识。在 Issue 原始基线 `4d1acf04` 和项目固定版中均复现 15 / floor。只对已确认配对资源包、导入、处理器、原作者翻译助手与成功分支的地方，把放置时捕获的模式改成嵌套的 `eb.mode.*`。数量和执行时机保持不变。不引入新键，注入开关均适用。另一包的材料与朝向单独跟踪。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原包 SHA-256 `2ca7dec20afe663b1b3e858711a99ddbbe849e582c93cc46982eb41bdffc5020`。专项 5/10 → 10/10。16 对实包、400 场回放，12 种可放置模式，仅 main.js 的两处提示参数变化。按当前候选重新转换的 20,400 个文件、48 份工作表与验证产物一致，1,072 个脚本解析通过。
>
> 另用实际导出的双语和仅中文语言文件，各在注入开关下连续回填三轮，共 12 组、144 个模式场景。15 块楼板显示标记译名，确认后切换模式不会串用新模式。未登记模式、缺少译名或不能确认配对时保留原标识。
>
> **UNCOVERED** 标记译文用于验证归属，未在 Minecraft 内验证实际放置与动作栏显示。
>
> Node 22.24.0 公开测试 931 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `d340e38c1499da995e55d64446ad01dc3461f384`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `65c378c5ff2426fba2363e4be49ba07fab2435dc`
>
> **复核**
>
> **PASS**。复查 `65c378c5` 相对 `d340e38c` 的变更。核查原作者助手、资源配对、放置处理器及延迟回调的模式来源。独立以双语和仅中文实际文件各回填三轮，开关两种设置下 144 组模式回放通过，包含确认后切换模式。未改放置逻辑。#170 的 BV-A 仍单独跟进。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50340227346) 已通过，候选树 `0f8af5b1244350a9834aa9d2dbfa333382b89bb1` 与本地核验版本一致。

</details>

### B-M-362 Translate Build Your Vehicle materials and facing directions (170)

- [产品 PR #362](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/362) · Head `7126e963bff612d44425d11ba2f50d3c6953a722` · 合并 `388a181daaf992facd5ac3c4f75d21d3bf9eacfc`
- 直接修复 [#170](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/170)（已关闭）

> **BV-A · 载具工坊 1.0.0**
>
> #361 覆盖了轻松建造。本次补完另一条显示链。原包直接显示朝向标识，并把方块标识切成英文短名。在 Issue 原始基线 `4d1acf04` 和项目固定版都复现了 west 和 12 x Smooth quartz slab。
>
> 只改蓝图预览与材料清单的显示。用完整标识查 65 个原版材料键，另为 12 种工坊短名与 4 个方向分配独立键。未知标识保持原显示，其他命名空间下的同名方块不借用原版键。库存、方块标识、排序、数量、回调和建造朝向不变。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 样本 SHA-256 `4c2e480aa8ed5d7e47a8c84ed65ad7024925dceeae81c21328dc455a6fc981ad`。专项由 4/10 提升到 10/10，轻松建造 10 项保持通过。
>
> 22 组实包含 18 轮历史回填，覆盖已有译文、固定版旧稿、缺行、双语与仅中文。按本候选重跑 34,188 个文件和 88 份工作表，均匹配已审核产物，每组生成脚本解析通过。
>
> Node 回放 880 个场景，核对 14,168 条材料、2,486 条缺料提示与 129,074 个方块。另核 8 组设置及每组 5 个场景，关闭注入沿用原文。
>
> **UNCOVERED** 方向与短名的中文例子使用标记译文，未在 Minecraft 客户端验证蓝图排版、背包和实际建造。
>
> Node 22.24.0 公开测试 941 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `86c76ad25dd85f1c1109c6ff7d4b130b11e18a8e`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `7126e963bff612d44425d11ba2f50d3c6953a722`
>
> **复核**
>
> **PASS**。复查 `7126e963` 相对 `86c76ad2` 的变更。独立核对实际头部、材料列表及缺料模板，原始 ID 与朝向仍供建造流程读取。实包 880 个场景和额外 8 组设置验证了材料、朝向及库存回调。两处修复同时启用时，已合并的 #361 仍通过 10 项专项和 144 个模式回放。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50341353794) 已通过，候选树 `6c8fb135d176bca557cf6ea07cbc281e79fd5a22` 与本地核验版本一致。

</details>

### B-M-363 Keep Compound V rewards and progress text on the correct rows (178, 179)

- [产品 PR #363](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/363) · Head `68eef13dd9dde5c5dc0dd37dc099b58b1e3dd431` · 合并 `089dae603d6fa57ec346d4cfc2cf58690534fb45`
- 直接修复 [#178](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/178)（已关闭）、[#179](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/179)（已关闭）

> **五号化合物 19.1.819**
>
> 两个调查都涉及按行排版的表单被当作连续正文重新匹配。只对已确认的学习监控与精通指南调用按行渲染，分隔行、进度条、颜色和嵌套奖励各自保留。仅中文旧稿中，只有同文件、完整系列且唯一缺配的单参数进度行满足条件才回用旧键，不给缺失行猜号。
>
> **实际输入和回放**
>
> 原包 SHA-256 `202f534c16a8235a3819a451b3947fd5ee4bb6c2b20544664de1866d6c64f7af`，带译文包 `68fb73d733d0d52d3017c019b55780a5ff570061b196c58b07c9cf6d0b45b4f4`。两包 470 个脚本逐字节一致。用原脚本加实际导出的语言文件连续回填。
>
> 开发前主线双语与仅中文都可复现。#179 奖励从 11 恢复到 12 行，保留外层与嵌套参数。#178 Torch 从 24 恢复到 33 行，学习监控从 24 恢复到 34 行，百分比不再吞入进度条。原包、两种回填各三轮及两组拆行输入共 9 组，每组 470 个 JS 解析通过。新增 12 项永久回归。
>
> 独立对照 57 个能力的 544 页可打开指南，双语及仅中文第三轮各 180 页发生预期变化。双语全书 3,101 条嵌套奖励通过。25 个标题和 2 条奖励比原包多颜色码，来自旧物品译文，开发前已有。
>
> **UNCOVERED** 未确认截图对应客户端和存档。原包有 37 个 Zooshift 场景无法进入，3 条 Laser Eyes 内容仍为既有英文。未将这些情况计为修复。
>
> Node 22.24.0 公开测试 953 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `388a181daaf992facd5ac3c4f75d21d3bf9eacfc`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `68eef13dd9dde5c5dc0dd37dc099b58b1e3dd431`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `68eef13d` 相对 `388a181d` 的变更。核对奖励、火炬说明和学习进度从脚本到最终嵌套消息。开发前两类真实历史均复现错行，当前版本 9 组回放均恢复目标行数及百分比。独立全书检查未发现新增颜色或参数错误，已标记旧物品颜色与原包不可进入的场景。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50343429500) 已通过，候选树 `330730c8cd8cd581f16d4bfab82dbb70c3f89fdb` 与本地核验版本一致。

</details>

### B-M-364 Translate chest form headings and enchantment labels (198)

- [产品 PR #364](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/364) · Head `a3b09dcc7b7df98a2e4308ee0f2aec5cfd6b10a9` · 合并 `cbf3e0c5ba9cd61798498f6d80492a478b8311a9`
- 直接修复 [#198](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/198)（已关闭）

> **附魔菜单的显示与协议**
>
> 石界和漂泊世界的附魔菜单通过自定义箱子表单传递标题和按钮文字，已有语言键没有接到显示位置。含斜杠的分类标题还会被当作路径跳过。
>
> 仅处理能接收 rawtext 的附魔菜单标题和固定按钮标签，石界新增 2 个标题键，漂泊世界新增 3 个。保留标题前缀、按钮前 14 个字符、图标、槽位、等级和费用。 Project EMC 购买确认和总价、存储条 Disabled 均走独立物品名称路径，未改动。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 使用石界和漂泊世界的内嵌包。原包 SHA-256 分别为 `4632d6be2f4c721e3461ac9ebb21d610fb625ea392cbfe2aa070c6233c6e79e2`、`8d94bd879df8fb83b63c04df878f71e073997d7c401c2fbba27d674b262cffae`。固定版及开发前脚本均保留英文分类和部分标签。
>
> 两包各 27 组，含原版、标记、历史、缺行、双语、仅中文及关闭注入。当前候选重新转换后，233,010 个文件及 162 份工作表与复核产物一致，135 个脚本解析通过。
>
> 12 项永久测试。Node 回放核对 161,838 个按钮位置、21,396 个译文命中及 324 组选择、取消和费用事件。二级爆炸保护在两包分别扣 12 级与 4 级，保持原算法。
>
> 保留漂泊世界 Back 旧稿已有的冗余格式码。关闭注入时动态数值文本仍按原包。仅中文稿同时删除格式码和整个系列最后一行时，沿用原有保守回退。**UNCOVERED** 实际箱子界面排版、扣费及存档。
>
> Node 22.24.0 公开测试 965 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `089dae603d6fa57ec346d4cfc2cf58690534fb45`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `a3b09dcc7b7df98a2e4308ee0f2aec5cfd6b10a9`
>
> **复核**
>
> **PASS**。复查 `a3b09dcc` 相对 `089dae60` 的变更。只对接受 rawtext 的大箱子附魔表单绑定固定标题和按钮。重新核实译文去格式、缺行和同名脚本分支。独立复核 54 组真实样本回放，槽位、图标、价格及事件均保留。极端缺行回退在固定版和开发前已经存在。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50344159446) 已通过，候选树 `9ee1dbad5e4e3982daeafd40758fbbda75620b5d` 与本地核验版本一致。

</details>

### B-M-365 Keep Skyblock quest markers separate from translated labels (218)

- [产品 PR #365](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/365) · Head `74adeeee9b5237970bf794052cdd3c56c2b32cba` · 合并 `2cd30e3de60585ebc5fc65cec2154301d79fe02a`
- 直接修复 [#218](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/218)（已关闭） · 明确未解决 [#220](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/220)（OPEN）

> **空岛生存任务、成就和藏宝图**
>
> 任务和成就界面用固定英文标记决定打开哪个页面。旧版把路由词的一部分当成颜色码，其余部分进入翻译。改译后资源包无法匹配原始标记。地图也从固定字符位置读取坐标。
>
> 保留界面判断使用的完整前缀和操作标记，单独翻译可见名称与操作文字。参与判断的 §view 英文尾词保留。两条地图坐标仍按作者格式传递，无法确认的旧混合译稿保留并提示核对。固定版及开发前均可重现。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 完整世界 `WORLD_.mcworld`，SHA-256 `94af670300e2b0cb645c4a4d332940eda14209a223d76d46be1a080e262e92d5`。同输入前后对比 13 对，含原包、新标记和旧协议稿，双语与仅中文连续回填三轮。除随机标识和语言表外只改 quests.js、treasure_map.js，非目标语言行顺序和值一致。10 项标记译文和 12 条旧协议稿保留。
>
> 10 项专项，15 组实包回放，每组 67 次任务请求、121 个视图、754 个按钮和 2 次奖励。翻译后的路由差异从 545 处降至 0。每组另测 108 个地图场景，坐标、索引和奖励流程保持一致。
>
> 原包 `structure_spawns.js` 第 108 行语法错误，原样保留，不计通过。**UNCOVERED** 客户端显示和首次进服时序，#220 继续跟踪。
>
> Node 22.24.0 公开测试 975 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `cbf3e0c5ba9cd61798498f6d80492a478b8311a9`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `74adeeee9b5237970bf794052cdd3c56c2b32cba`
>
> **复核**
>
> **PASS**。复查 `74adeeee` 相对 `cbf3e0c5` 的变更。独立沿资源包中的判断条件核对标题、按钮和地图格式。旧稿和新稿各三轮双语及仅中文回填后，13 对完整世界的非目标内容一致。15 组路由和地图回放保留坐标、索引与奖励操作。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50344875835) 已通过，候选树 `ee8c9b7dab7a700cb72a71ad57e53180a4b62263` 与本地核验版本一致。

</details>

### B-M-366 Translate the Skyblock biome heading and guide captions (219)

- [产品 PR #366](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/366) · Head `8c5d9191a04d01ca3bd4bb4c441ee353fc4f06ce` · 合并 `9c18b40212c2187b03d8331053bc7ef19386fe52`
- 直接修复 [#219](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/219)（已关闭） · 明确未解决 [#220](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/220)（OPEN） · 关联追踪 [#218](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/218)（已关闭）

> **空岛生存 HUD 和指南**
>
> 固定版及开发前均未提取表达式里的 Biome 标签和指南插图上的两个短词。只处理 `hud_screen.json` 的生物群系标题和 `how_to_play_screen.json` 的 §bon、§bor。保留尾部空格、颜色、动态变量 $biome、绑定和任务路由，不借用同名物品键。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 完整世界 SHA-256 `94af670300e2b0cb645c4a4d332940eda14209a223d76d46be1a080e262e92d5`。原包及新旧稿的双语、仅中文各三轮，总计 13 对。除随机标识和语言文件外，只有两份目标 UI 变化。移除三个新增键后英中语言行顺序和值一致，13 个标记译文和 12 条旧协议稿均保留。
>
> 8 项专项覆盖同名物品、原有键和非目标控件。每组 23 个正常脚本可解析，原包 structure_spawns.js 第 108 行错误保留原字节，未计为通过。
>
> 旧稿缺少这三个新键时沿用原文，中文显示验证使用标记译文。任务界面悬浮提示仍走人工纯文本表。**UNCOVERED** 客户端排版、动态 HUD 刷新及首次入服 #220。
>
> Node 22.24.0 公开测试 983 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `2cd30e3de60585ebc5fc65cec2154301d79fe02a`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `8c5d9191a04d01ca3bd4bb4c441ee353fc4f06ce`
>
> **复核**
>
> **PASS**。复查 `8c5d9191` 相对 `2cd30e3d` 的变更。核对生物群系标题的分隔空格、动态值及指南的控件归属。完整世界 13 对，除预期的两个界面文件、三个语言键和随机标识外无非目标改动。与 #218 的任务路由和标记稿组合复核通过。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50345488256) 已通过，候选树 `d0960ecb45c3cf056129f1cc9995244ed86d56de` 与本地核验版本一致。

</details>

### B-M-367 Preserve selector and interpolation arguments in script titles (354)

- [产品 PR #367](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/367) · Head `84ad310d2ca2f688838f3d2370f747ae88d10a82` · 合并 `48b9f56a2995e3090e1d1babf3c131c89049f97b`
- 直接修复 [#354](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/354)（已关闭） · 关联追踪 [#351](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/351)（已关闭）、[#357](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/357)（已关闭）

> **脚本标题中的选择器和插值**
>
> 固定版及开发前在同一正文中混用选择器与脚本参数时，只给选择器编号，可能漏掉动态实参的求值，旧语言行里还会残留内部记号。现在按出现顺序读取完整选择器和脚本实参，保留目标、显式类型转换、逗号表达式与顺序。关闭注入时需要动态转义的命令保留原表达式。
>
> 旧稿只在能确认原文与参数对应关系时迁移。无法确定的译稿保留并告警，新行单独分配。复核曾发现相邻命令误占译文和不同脚本同文串译，修订后保留普通命令原有共享方式，按旧式参数区分冲突，保留行末注释。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证与边界**
>
> 67 项专项，连同 #351 和 #357 合计 96 项。覆盖纯选择器、纯插值、混合正文、嵌套参数、引号、运行时开关、旧稿重排、跨脚本共享与缺行。实际回放验证目标、求值次数、取值、译文和相邻命令。
>
> 采用旧版导出的语言文件，连续三轮原脚本回填，960 场同序回放中正常相邻译文未新增错位，另有 48 场与私用区混用。额外的跨脚本换序压力测试仍有 144/264 场历史异常，开发前同样存在，未按通过计。没有放宽全局键分配规则。
>
> 当前版本与开发前同输入实包对照 38 组，含开启注入 21 组及关闭 17 组。121,463 个文件中仅 8 处随机标识不同。1,016 个脚本解析通过，372 个语言文件和 126 份工作表一致。
>
> **UNCOVERED** 实包未确认同形正例，故障及修复正例来自合成脚本。未在 Minecraft 客户端验证。仅目标动态、正文无插值的旧版加法转换不在本次范围。
>
> Node 22.24.0 公开测试 1050 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `9c18b40212c2187b03d8331053bc7ef19386fe52`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `84ad310d2ca2f688838f3d2370f747ae88d10a82`
>
> **复核**
>
> **PASS**。复查 `84ad310d` 相对 `9c18b402` 的变更。重新检查脚本求值、选择器边界、标记迁移和普通命令共用旧键。修订前复核发现的跨脚本及相邻译文问题已加入永久用例。当前提交的 960 场同序回放和 48 场私用区测试通过。单独交换脚本顺序后，开发前和当前均为 144/264 场异常，保留为历史限制。38 组真实样本无新增差异。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50346391587) 已通过，候选树 `474845705465d2c29cc4613af8369be13e4b9bd7` 与本地核验版本一致。

</details>

### B-M-368 Recover BTA6 multiline dictionary translations on bilingual reimport (205)

- [产品 PR #368](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/368) · Head `9416e5372824341a93eaa940a81a3724d55bcf0b` · 合并 `3d8d258f73050883467738b8b894a76cd679240a`
- 直接修复 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **BTA6 2.7.0 的多行回填**
>
> 历史语言表用反斜杠和字母 n 记录换行，脚本字符串使用实际换行。双语回填时部分多行正文和片段错配新键，旧中文即使仍在，也可能无法显示。
>
> 仅核对 BTA6 购房、钱包和教程等 14 个属性的 40 条英西文登记。按原文、键归属、换行和占位符确认历史译文，完整正文和片段分别沿用旧键。 不调整全局匹配优先级。此 PR 只覆盖确认的 14 个字段，保留集中跟踪单。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原世界 `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f`。双语 `79ff4bcf420591a181702dec6f45f61199791d42f36876b62e1c733a0c695520`。仅中文 `00388f73035f7a7ae3c8ae066838abd5fb3f60824b23602533064dd36d5023de`。
>
> 旧版直接导入双语时 20 条错位，后续三轮分别 36、40、40 条。用原脚本与导出的语言文件逐轮回填，双语与仅中文各 4 次，每次核对 40 条实际运行时查键，全部匹配，另 1,901 条登记保持不变。
>
> 16 项专项。当前版本用同一输入重跑 10 组，26,340 个文件含 1,000 个可解析脚本，另有 60 份工作表。除随机标识外全部与已验证产物一致，FULL 世界 2,634 个文件逐字节一致。
>
> **UNCOVERED** 当前双语和仅中文样本的哈希与最早报告的样本不同。尚未找到购房模板的直接界面调用，未验证游戏内弹窗，不能据此关闭整个回填跟踪单。 无法认定当前双语、仅中文文件与早期报告的两个历史文件相同。
>
> Node 22.24.0 公开测试 1066 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `48b9f56a2995e3090e1d1babf3c131c89049f97b`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `9416e5372824341a93eaa940a81a3724d55bcf0b`
>
> **复核**
>
> **PASS**。复查 `9416e537` 相对 `48b9f56a` 的变更。核对双语登记的字段、独有原文、片段、占位符和换行守卫。缺译、同文、重号、仅中与拆行不触发猜测。八组回放的 40 条真实词典登记均指向相应译文，另外 1,901 条未变。集中跟踪单保留。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50346837068) 已通过，候选树 `1f79d10f08434938c3f832638fa959a362af0352` 与本地核验版本一致。

</details>

### B-M-369 Apply fixed translations to vehicle pairing tutorial labels (171)

- [产品 PR #369](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/369) · Head `72f9c04cd49b193cdb2bd56792d2873393760aae` · 合并 `92e9c49cae29e8a49a2dbec2607282fb284a4f4f`
- 直接修复 [#171](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/171)（OPEN） · 关联追踪 [#170](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/170)（已关闭）

> **载具工坊 1.0.0 教程**
>
> 载具工坊的配对教程已有长短两条文案，但创建和更新 TextPrimitive 时仍传入英文。三个步骤复用同一显示对象，长句还包含第二行频道号。
>
> 仅在开启运行时注入和固定写入译文时，按 pair、pair2、pair3 的标签及完整原文替换两处显示参数。事件队列、缓存比较、实体名牌回退和实际配对动作栏保持原样。 仅在完整译文可用时写入，自定义名称保留。没有改贴图等资源。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 原包 SHA-256 `4c2e480aa8ed5d7e47a8c84ed65ad7024925dceeae81c21328dc455a6fc981ad`。对照 #170 合并后的代码，默认、烘焙、上传译文、仅中文、缺行及关闭注入等 7 对。仅启用固定写入的四组在 main.js 的 abt 显示位置产生预期变化。固定版 4d1acf04 用于原表现复核。
>
> 新增 6 项专项。另测试缺行、色码、额外参数、引号、缓存及更新，合计 50 项通过。核对 42 次配对及 42 次实体名牌回退，额外 63 场三种显示模式下的配对教程回放通过。
>
> **UNCOVERED** 测试用标记译文区分长短句，缺少完整译文时保留原句。5 张含英文的贴图仍需单独本地化，未验证游戏客户端显示。 贴图定位与三维文本写入分开跟踪。
>
> Node 22.24.0 公开测试 1072 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `3d8d258f73050883467738b8b894a76cd679240a`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `72f9c04cd49b193cdb2bd56792d2873393760aae`
>
> **复核**
>
> **PASS**。复查 `72f9c04c` 相对 `3d8d258f` 的变更。核对 #170 已合并后的 7 对真实转换，三条教程事件仅在固定写入时改变显示参数，真实配对及实体回退各 42 次一致。独立复测 63 个显示场景及 50 项缓存、格式和参数检查。贴图资源不在本次变更内。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50347245228) 已通过，候选树 `a86c01fff7ead61e283692f63daf55b036849f13` 与本地核验版本一致。

</details>

### B-M-370 Fill names of hidden items used in storage and bee interactions (187)

- [产品 PR #370](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/370) · Head `36ff483bdbcc186a9e5a9a9e7d3ad1e5503085de` · 合并 `5a3dabe00983160ba2ff10d52255ae925f9bd7e5`
- 直接修复 [#187](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/187)（已关闭）

> **隐藏但实际可见的物品**
>
> 默认补全会跳过创造栏隐藏物品的名称。石界和漂泊世界仍用这些物品显示存储按钮，资源蜜蜂也会把部分隐藏物品交给玩家。
>
> 仅在配对资源包已有英文名、目标语言缺行且能确认显示用途时补全。石界补 7 个按钮，漂泊世界补 14 个按钮，资源蜜蜂补 2 个工作台产物和 1 个掉落物，保留作者译文。 本次先处理 24 个已核实的默认漏项，其他包及独立掉落链仍用 #187 跟进。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 实包使用石界、漂泊世界、资源蜜蜂、冒险工艺、灵魂工艺及 BTA6。默认缺行中，石界从 88 减至 81，漂泊从 19 减至 5，资源蜜蜂从 4 减至 1。其余三包保持 3、32、5。全量选项及非目标行顺序未变。
>
> 16 项永久回归。6 个原包、18 轮回填及 6 组负对照。隐藏界面或断开索引后两包均补 0 项，局部变量遮蔽后分别补 6 项及 13 项。保留作者译文，无可确认用途的技术物品继续过滤。
>
> **UNCOVERED** 仅识别已核实的槽位、配方和掉落逻辑，其他隐藏项继续按原选项处理。定制脚本中的死代码或变量改写仍可能误判，未在游戏客户端验证。 仅增加可翻译的名称，未将原文补齐计为已有中文译文。
>
> Node 22.24.0 公开测试 1088 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `92e9c49cae29e8a49a2dbec2607282fb284a4f4f`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `36ff483bdbcc186a9e5a9a9e7d3ad1e5503085de`
>
> **复核**
>
> **PASS**。复查 `36ff483b` 相对 `92e9c49c` 的变更。核查物品定义、资源包配对、真实容器索引、工作台产物和掉落处理。6 包实测及 18 轮回填确认新增 24 个可见名称，负对照未补无关隐藏项。#187 后续仍查独立消费链。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50347650494) 已通过，候选树 `a754dd6c7485bd5e97f1e826634983bbf0252c96` 与本地核验版本一致。

</details>

### B-M-372 Translate verified BTA6 locations in maps, escort tasks and GPS confirmations (201)

- [产品 PR #372](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/372) · Head `1249c11b50ab241487107f7476abd5f32daf3b68` · 合并 `d3f9ab631e13e78460ec8384405d2f52161eae66`
- 直接修复 [#201](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/201)（已关闭）

> **地图、护送与设置航点**
>
> BTA6 的地图、导航和护送目标会读取存档里的地点原名。已有译名映射只覆盖银行和警局，体育场等地点仍会显示 Estadio。 设置航点的聊天确认则会直接拼接存储名。
>
> 新增体育场、机场、酒店、海滩、市中心和住宅六类默认地点。逐项核对地点标识、类型、存储名、坐标、对应方块和词典登记，仅替换显示名称。 聊天确认复用同一组判断和原有前缀，不改实际保存的地点。未加载、改名或身份不匹配时沿用原名。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> BTA6 2.7.0 世界，核对 43 个存储地点与真实方块。原包 `355c13aa…`、双语 `79ff4bcf…` 和仅中文 `00388f73…`，连续回填使用原脚本及导出语言文件原字节。
>
> 当前版本 9 组每组 100 个 JS 可解析，7 组实际消费点回放覆盖原版、两类历史及各两次再回填。除随机标识外，7 对输出的变动只在 i18n.js 和 phone.js，语言表保持一致。另验证第三轮的脚本差异范围。
>
> 162 个场景含 144 次护送、50 组对照。检查地图按钮、导航 HUD、聊天、到达和护送目标显示。路线、距离、玩家写入及任务状态一致。另测设置 GPS 的确认消息及异常回退 24 次，已有专项内增加断言。
>
> **UNCOVERED** 独立包 2.5.10 无对应样本，未推断其数据结构。自定义名改回与原默认值完全相同时无法区分。未在客户端验证导航及存档重载。
>
> Node 22.24.0 公开测试 1088 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `5a3dabe00983160ba2ff10d52255ae925f9bd7e5`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `1249c11b50ab241487107f7476abd5f32daf3b68`
>
> **复核**
>
> **PASS**。复查 `1249c11b` 相对 `5a3dabe0` 的变更。重新检查两个新显示入口和共享身份校验。基于候选生成的 7 组世界回放 162 场，实际检查选点、GPS 确认、护送、到达、同名自定义值及未载入区块。保留既有测试，新加了异常回退和目标位置检查。独立包是已注明的未覆盖项。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50348020183) 已通过，候选树 `05d5f66f6ae1292744d35361a79665b1d3ff9c6f` 与本地核验版本一致。

</details>

### B-M-373 Keep BTA6 dialogue translations and the veterinarian cross (199)

- [产品 PR #373](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/373) · Head `21ce1de591c5d4a26edfe0cc4cde441c24e0a8f4` · 合并 `3768f4eea4fa5de6592297b492fae4e653f55a96`
- 直接修复 [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199)（已关闭）

> **BTA6 市民对话和鸣笛**
>
> BTA6 把市民姓名、颜色和随机台词拼成一条消息，未登记的姓名会让已收录的台词匹配失败。英文 Vet 的匹配还可能丢掉名称前的 ✚。
>
> 仅在已核实的市民交谈和鸣笛回调中单独匹配完整台词。保留消息前缀、颜色、未知姓名和随机结果，兽医使用角色词条并保留 ✚。 只处理能确认来源的消息事件，不改变全局词典匹配或 HUD 槽位。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 2.7.0 原包 355c13aa、双语 79ff4bcf、仅中文 00388f73 以及 FULL 9e9f09b1。当前候选重跑 10 组，含按原脚本连续回填各三轮。26,340 个文件、1,000 份脚本与 60 份工作表对照通过，仅随机标识不同。
>
> 9 项专项。原包和两种历史输入各回放 4,960 次发言与 192 次静默。每份 4,150 条消息与开发前一致，另有 210 次兽医、200 次求助和 400 次自定义名场景恢复完整台词。颜色、前缀及随机结果不变。
>
> 另按原始验收合同用真实模块回放 20 个英西语场景。时钟与 Day 1、Día 1 组合后显示 07:00 第 1 天。持械抢劫的三星通缉沿用原语言键及颜色、控制串、状态和 HUD 选项。
>
> **UNCOVERED** 西语求助者名称 ¡Ayuda! 没有独立译文，仍显示原名，后续台词可翻译。自定义配色的 Vet 名称在鸣笛时仍可能丢失 ✚，游戏客户端显示尚未验证。 未验证多人互动或实际存档重载。
>
> Node 22.24.0 公开测试 1097 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `d3f9ab631e13e78460ec8384405d2f52161eae66`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `21ce1de591c5d4a26edfe0cc4cde441c24e0a8f4`
>
> **复核**
>
> **PASS**。复查 `21ce1de5` 相对 `d3f9ab63` 的变更。确认改动只标记原始交谈与鸣笛两个发送点，另沿旧版 HUD 调用核对时钟、日期和通缉文字。三包对照共 14,880 次发言和 576 次静默，未知名称、兽医十字及随机结果符合验收。原有未登记名和自定义配色边界已记录。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50348774171) 已通过，候选树 `d9bcd7e8bf95383e7e8c1a95912fb24100e5cf50` 与本地核验版本一致。

</details>

### B-M-374 Fill visible names for brewing items, storage disks and the equipped hook (187)

- [产品 PR #374](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/374) · Head `685854df0641e5f7d126c329410b07faab0890aa` · 合并 `f03495d9f0cfde236e7f6baeb119f1fd3cda5761`
- 直接修复 [#187](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/187)（已关闭）

> **补充 #187 玩家实际取得的七个名称**
>
> 沿用 #370 的配对和缺行规则，只有配套行为、物品与语言表能互相核实时才补名。界面、脚本、方块和物品定义均不重写。
>
> 地穴王国核对同包酿造台的材料、解锁条件和饮用产物。默认缺行 82 → 80。核查 18 轮历史、4 个破坏配方的反例及饮用回调，抗火效果 1,200 tick 和清除手持物行为不变。
>
> 漂泊世界核对工作台产出的流体盘及核心、实际绑定并在拆除时产生两种带数据存储盘的组件。默认缺行 5 → 1。3,753 个文件仅目标语言表新增 4 行，技术空槽保持隐藏。石界的掉落物已有显示名，4,877 个文件不变。
>
> 更多生物核对钩爪发射回调、克隆、槽位锁与写回。默认缺行 31 → 30，其余都是未启用的刷怪蛋。23 组实包核对含 12 轮历史和 6 个反例。原包与转换产物各回放 12 场，所选槽、耐久、声音和弹实体保持一致。
>
> 安防工艺 6 项技术方块未自动放开。明确划分创造类别与关闭命令的场景另行核对。**UNCOVERED** 客户端物品名称、合成和世界重载。
>
> 共新增 26 项永久测试。初次合并三组处理时漏了存储盘候选，7 项回归检出，已补回判断并重跑全套与上述实包。
>
> Node 22.24.0 公开测试 1123 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `3768f4eea4fa5de6592297b492fae4e653f55a96`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `685854df0641e5f7d126c329410b07faab0890aa`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `685854df` 相对 `3768f4ee` 的变更。核对工作台与酿造配方的包归属、驱动器登记和掉落、钩爪发射后同槽写回，确认未改动原物品定义及逻辑。复核真实转换、三轮回填及反例，七条新增名称对应七个实际物品，技术占位继续过滤。客户端表现留待实机。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50349613204) 已通过，候选树 `c1dbc6ddeebcda7a423e37083d64e25744035993` 与本地核验版本一致。

</details>

### B-M-375 Keep the existing Blockball team message in Chinese-only history (205)

- [产品 PR #375](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/375) · Head `c7e5d9bdb5a657e108e94cbfe1be41fc17e812b1` · 合并 `a333e8f9083c48c54726145d475ad92670666493`
- 直接修复 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **BF-001 加入球队提示的旧译文**
>
> 同一条球队加入消息在中文稿里多了队名后的绿色恢复码。仅中文预演将它当作不同形状，登记又把英西两份正文一起改挂新键。只在球队词典的 c_joined、原文、历史标记、唯一性及占位符都匹配时才保留原来那行。双语输入继续按英文对应。缺行、重名、作者键与其他词典不占用这个位置。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核范围**
>
> 原始世界 `355c13aa…`，另以旧 FULL `9e9f09b1…` 的资源包语言文件原字节重建旧回填。早期两个整包的 SHA 无法用现有发布附件复验。固定对照重现仅中文同键 4,507、同值异键 38、新非中文候选 90，双语为 4,457、115、20。固定对照有 #188 语法问题，受影响的执行路径未计通过。
>
> 旧稿仅中文与双语各四轮，逐轮解析 100 个脚本，加入提示和购买确认的运行时查询均命中原有 148、1383。仅中文旧稿中 4,829 项登记有 2 个译值变化，均属目标消息，另有 10 项未翻译新增行编号顺延变化。以当前三份样本、FULL、旧双语和旧稿缺行做隔离对照，归一生成 UUID 后无额外文件差异。
>
> 12 项新增回归。此处只处理词典回填与原文查询。实际发送时队名已展开的消息另行验证，保留 #205 跟踪。**UNCOVERED** 实机颜色、多人显示、早期完整回填包。
>
> Node 22.24.0 公开测试 1135 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `f03495d9f0cfde236e7f6baeb119f1fd3cda5761`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c7e5d9bdb5a657e108e94cbfe1be41fc17e812b1`
>
> **复核**
>
> **PASS**。复查 `c7e5d9bd` 相对 `f03495d9` 的变更。专查词典所有者、英西双正文、中文旧行唯一性及队名后恢复码。实包七组各 2,634 文件，仅旧稿仅中文的英西两条登记恢复预期译值，检查了另外十条未译键位移动。核对八轮旧语言样本、每轮 100 个脚本及独立缺行。队名展开后的实际发送路径另查。既有回归与版本引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50350183682) 已通过，候选树 `72c0ad3bacff2db1de1ec6f878163f313e281210` 与本地核验版本一致。

</details>

### B-M-376 Keep named creative entries when commands are hidden (187)

- [产品 PR #376](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/376) · Head `3ff2dab60f330e0db322a5918295e7994703e901` · 合并 `659a726a8d3c804309ca46e71ebc53e2dd693631`
- 直接修复 [#187](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/187)（已关闭）

> **显式创造栏分类与命令可用性**
>
> [方块描述](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/blockreference/examples/blockdescription?view=minecraft-bedrock-stable)及[物品描述](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/itemreference/examples/itemdefinition?view=minecraft-bedrock-stable)把创造栏分类和命令可用性分开。原来两处判断只要发现 is_hidden_in_commands 就一并过滤名称。本次统一引用同一处判断，明确列入常规四类时允许补名，分类为 none、缺失或未知时沿用原筛选。未改原定义或命令限制。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **证据**
>
> 核查 31 份输入（含变体）。只有地穴王国高青蘑菇和石界储罐触发该项调整。固定对照、调整前与候选的默认缺行数依次为 82 / 80 / 79 和 88 / 81 / 80。
>
> 两个原包共 37 组检查，含石界完整世界、双语与仅中文旧稿保留和缺行各三轮、关闭补全、全量包含和类别反例。归一生成 UUID 后，对照仅有目标语言行发生预期变化。
>
> 7 项新增回归。**UNCOVERED** 客户端创造栏、物品提示和拾取。另有确实隐藏但脚本使用的物品及界面槽位，仍在 #187 跟踪。
>
> Node 22.24.0 公开测试 1142 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `a333e8f9083c48c54726145d475ad92670666493`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `3ff2dab60f330e0db322a5918295e7994703e901`
>
> **复核**
>
> **PASS**。复查 `3ff2dab6` 相对 `a333e8f9` 的变更。逐一核对常规四类、none、未知及未指定分类，确认定义和命令限制不变，放置物品路径与物品和方块共用判断。地穴王国 18 组及石界 19 组日志内两个源码哈希均与提交一致，核对完整世界、作者译文及缺行三轮回填，额外隐藏项仍单独追踪。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50356333585) 已通过，候选树 `f988f3062034ec038fc14b006158cf4ce21fb932` 与本地核验版本一致。

</details>

### B-M-377 Recover existing BTA6 foul and surround messages by dictionary field (205)

- [产品 PR #377](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/377) · Head `09206d3f739c4f7ff75e28c5d744869bc343e7cf` · 合并 `29690ce89e3f35628d90e1e6e79efa5a3c9a1d5f`
- 直接修复 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **BTA6 2.7.0 仅中文回填的颜色恢复码**
>
> 继 #375 后核对 t_foul_sub 和 life.surrounded，旧中文在参数后增加了颜色恢复码。按完整英西原文、词典和字段、旧稿唯一性、颜色及占位符保留三条旧译。英文行已经存在时仍由原有双语路径处理。两种包围提示即使译文相同也不合并。不改变全局认领优先级。
>
> 使用原世界 `355c13aa…`、仅中文 `00388f73…`、双语 `79ff4bcf…`、FULL `9e9f09b1…` 及旧 FULL 的实际 RP 语言文件。七路各 2,634 个文件与开发前主线对照，归一随机标识后，仅当前仅中文输入有六个文件变化。4,829 条登记中只有 4 条改变，犯规英西两条回到 127，另两条分别回到 1193、2069。双语及仅中文各四轮使用原始脚本与导出语言文件，100 个脚本每轮解析通过，连同 148、1383 各轮均查询到原译。
>
> 新增 16 项字段归属回归，含同文、缺行、词典混入和参数反例。固定对照 #188 影响的模块未计入运行通过。
>
> 另对四个真实归档和三份已有转换产物回放英西两种球员路径，14 次均进原包空的 title 函数。包围提示仅查到词典声明。保留原有游戏逻辑，本次只确认语言文件与运行时查询，未补造显示。**UNCOVERED** 游戏呈现、早期两个整包与更多历史版本。
>
> Node 22.24.0 公开测试 1158 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `659a726a8d3c804309ca46e71ebc53e2dd693631`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `09206d3f739c4f7ff75e28c5d744869bc343e7cf`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `09206d3f` 相对 `659a726a` 的变更。确认完整英西原文、字段和占位符匹配，独立核对同译文、缺行、重复原文与非目标分支。七路各 2,634 个文件只在当期仅中文输入出现目标四处登记变化，五个旧键均经八轮查验。原作者空函数和无直接调用的词条未计玩家显示通过。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50357253871) 已通过，候选树 `29560b0f2376a15f980e41d59c507fa5df0872e6` 与本地核验版本一致。

</details>

### B-M-378 Keep shared script titles when the import order changes (371)

- [产品 PR #378](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/378) · Head `2ebed6fcd1d455de9279937cffc9527487cdf6c3` · 合并 `8c791cc2a1ba40284a8f23f15253de4ceb7b799c`
- 直接修复 [#371](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/371)（已关闭） · 关联追踪 [#354](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/354)（已关闭）

> **相同标题在脚本导入顺序变化时保留原有共享键**
>
> 首次转换可能让多个脚本共享一个标题键。旧稿回填时若先遇到另一个文件，原来的拥有者尚未处理，后续就都引用新键。固定对照 `8aa0324`、#354 前后均可复现。
>
> 本次按相同的命令类型、实际去重范围和正文建立分组。只处理同一配对包内、文件名可唯一定位且仍包含旧命令的脚本。保留独立译稿，排除已删除的脚本和跨包冲突。仅中文时核对完整系列与参数编号。缺行后先保留已确认的归属，其余只有双向唯一才认领。相同编号无法区分时保留旧稿并提示，分脚本回退，避免后来手写的译文再次换位。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 29 项永久回归，覆盖双语与仅中文、共享及独立稿、原文件删除、相邻标题、缺行、旧插值、重新填写及重复换序。审查中发现混合写法误判和缺行后的相邻错配，均已修订后复跑。
>
> 原来的 264 个逆序场景中有 144 个异常。现在正序及逆序各 264 个均符合预期。另跑 348、612 和 48 个动态命令场景，无新增异常。
>
> 缺行补强前已用 38 组真实输入核对 121,463 个文件、1,016 个脚本和 126 份工作表，归一生成 UUID 后无差异。最终稿复跑的同组数据在独立审核中逐项核对。真实包用于兼容性核对，当前正例来自最小合成包。
>
> **UNCOVERED** 仅有中文且同时改写原文、脚本内调换同参数标题或把不同插值写法折叠为同一原文时，历史身份未必可还原。客户端标题与选择器呈现未实测。
>
> Node 22.24.0 公开测试 1187 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `29690ce89e3f35628d90e1e6e79efa5a3c9a1d5f`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `2ebed6fcd1d455de9279937cffc9527487cdf6c3`
>
> **复核**
>
> **PASS**。复查 `2ebed6fc` 相对 `29690ce8` 的变更。核对同包唯一文件、原归属仍在、独立译稿及缺行分支。相同中文输入可对应两种历史归属，指定反例现提示并保留原稿，重新补译后连续三轮换序稳定。最终稿重跑正逆序各 264 场及 348、612、48 个命令场景。38 组实包共 121,463 个文件、1,016 个脚本、372 个语言文件及 126 份工作表，除八处随机标识外无差异。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50359667718) 已通过，候选树 `3f6c6d4ee6e22586a0c57cf5686b4279d9d16090` 与本地核验版本一致。

</details>

### B-M-379 Render the BTA6 team message with the actual team name (205)

- [产品 PR #379](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/379) · Head `c5e346fe280a3b7f407621209f5badb053144f2d` · 合并 `a0720658750140096ba7bfb092a14e758c9ddda8`
- 直接修复 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **BF-001 实际发送的球队加入消息**
>
> #375 已恢复旧词典登记。实际发送时 t() 已经插入带颜色的队名，整句查询无法命中带参数的旧译。只在 2.7.0 对应词典、核心脚本、真实导入和已有译稿同时相符时，沿用原 148 键，在消息中单独传入作者已生成的队名。保留一次参数求值、队名颜色及调用顺序。无 locale 时英西各用自己的回退行，未匹配的消息仍走原路径。
>
> 原包 `355c13aa…`、仅中文 `00388f73…`、双语 `79ff4bcf…`、旧 FULL `9e9f09b1…` 的原样 RP 语言文件及缺行对照。两类当前稿和两类旧稿分别以原脚本回填四轮，另测缺行三轮和 fresh。一共 20 轮、2,000 个 JS 解析、360 条实际消息回放。英西主客队、离队、无 locale、特殊字符和缺译均符合预期。原队伍写入和离队分支保持一致。
>
> 11 项新回归。审查发现导入注释可能误触发、自动别名后追加手写行第一轮被覆盖，均已复现、修正并复跑。核对原有解说别名与队名互不覆盖。
>
> **UNCOVERED** 游戏内多人聊天和旧客户端显示，及 #205 早期整包。只检查本次已确认的消息消费点，不对其他历史差异作全局认领。
>
> Node 22.24.0 公开测试 1198 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `8c791cc2a1ba40284a8f23f15253de4ceb7b799c`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c5e346fe280a3b7f407621209f5badb053144f2d`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `c5e346fe` 相对 `8c791cc2` 的变更。逐项核对真实导入、消息只求值一次、主客队名与颜色、旧版无 locale 以及手写别名。七路各 2,634 文件对照，fresh、FULL、缺行无差异，四种已有译稿仅核心消息脚本和四份语言表变动，4,829 项登记没有移动。复核 20 轮共 360 条消息和 2,000 份脚本解析结果。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50360201046) 已通过，候选树 `829f90056519033fb1787f160812dc92b76b2405` 与本地核验版本一致。

</details>

### B-M-380 Fill the name of a captured dragon orb on pickup (187)

- [产品 PR #380](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/380) · Head `8b7fa4b7ce02e67e2f2f91781598e0689e0825ef` · 合并 `be91d0b6df38056b6f4e0fced1984db9dfb8b04f`
- 直接修复 [#187](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/187)（已关闭）

> **冒险工艺装龙宝珠**
>
> 隐藏的装龙宝珠与空宝珠同名。脚本在拾取时按实体变体创建独立物品栈，写入龙、主人和生命值的描述，并交给附近玩家。缺少独立的物品名时不能借用空宝珠译文。
>
> 仅在配对包内有相应的实体传感器、拾取命令、已导入脚本、原生构造和玩家背包写入时补全缺失的物品名称。显式改名、构造器遮蔽、提前退出或改为其他事件时保持原过滤。原脚本及物品定义均未修改。
>
> 9 项新增永久回归。构造器遮蔽、提前退出及断开的传感器在首版仍误命中，已追加反例并重跑。
>
> 24 组实际转换，每组 80 个脚本可解析。默认转换 5,212 个文件，仅目标中文表补 1 行，缺行从 3 降至 2。全量包含、关闭补全、关闭脚本分析均与开发前一致。仅中文和双语各测已有译文及缺行三轮，空宝珠原译文保留。再测 3 种断开或改名情形。
>
> 对比原脚本和生成脚本的拾取回调，每版 16 场，覆盖两种变体、满背包、无效实体和错误消息。物品 ID、属性、描述和移除次序一致。**UNCOVERED** 客户端物品名、实体碰撞和重载。其他石界槽位仍按 #187 跟踪。
>
> Node 22.24.0 公开测试 1207 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `a0720658750140096ba7bfb092a14e758c9ddda8`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `8b7fa4b7ce02e67e2f2f91781598e0689e0825ef`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `8b7fa4b7` 相对 `a0720658` 的变更。核查传感器、脚本导入、实体变体和原生物品栈到背包的链路，复检提前退出、局部遮蔽及改名的反例。实包 24 组逐项对照，默认只增装龙宝珠一行，正负分支各保留原物品与描述，空宝珠未被借用。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50363870831) 已通过，候选树 `311922c59ca6a4bbe48199e5e343ed9a6738c4f8` 与本地核验版本一致。

</details>

### B-M-381 Restore Stone Factory machine buttons, tank levels and slingshot names (187)

- [产品 PR #381](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/381) · Head `fc62866358957440ce6fbcd96c4a7a701a623470` · 合并 `373c50846ec91bdaa86f6fdad058f02e4f09614e`
- 直接修复 [#187](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/187)（已关闭）

> **石界 23 个物品名称与 #187 的九包复查**
>
> 新增四个采石场按钮、一个选项按钮、背包两组水箱的 17 个液位名称和无弹药时临时写回的空弹弓。仅在活动界面、槽位、脚本和语言表一致时补全。保留按钮动作、库存数据、原作者译文和技术占位。
>
> 42 项新回归。复核时发现隐藏面板、条件取反、错误命名空间、覆盖名称、点击函数为空及液位计算失效仍可能补名。已补入反例并修订。使用原包七个界面文件进行 8 组轻量验证。
>
> 21 组石界真实内嵌 BP/RP 核对，含全量、缺行、保留旧译两种模式各三轮及 7 组反例。默认从缺 80 项降到 57 项。4,877 个文件中仅目标中文表增加 23 行。原包与转换版各回放五个按钮、100 组液位共 600 个槽位和 12 场弹弓状态变化。余 54 个原文单空格、两个未开启的生成蛋和一个技术空槽仍按原选项过滤。
>
> 九份 SHA 核验原包在默认与包含隐藏项下分别复跑。相对固定对照，默认缺行共 270 → 213，明确补回 57 项。石界 88 → 57、漂泊世界 19 → 1、资源蜜蜂 4 → 1、冒险工艺 3 → 2、地穴王国 82 → 79、更多生物 31 → 30，灵魂工艺、安防工艺和 BTA6 分别保持 32、6、5。全量均无上述缺行。补名表示可翻译，未把自动补入的原文计作已有中文。
>
> **UNCOVERED** 客户端悬停、多人交易、重载与两个蘑菇覆层的实际采掘掉落。其余项未发现足够的默认显示证据。本次按已确认可见消费及隐藏项保护范围完成调查。
>
> Node 22.24.0 公开测试 1249 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `be91d0b6df38056b6f4e0fced1984db9dfb8b04f`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `fc62866358957440ce6fbcd96c4a7a701a623470`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `fc628663` 相对 `be91d0b6` 的变更。复查配对包、可达界面、真实槽位、悬停绑定、液位分段和弹弓替换与恢复，检查改名、隐藏及错误条件反例。最终稿 21 组实包和 8 组界面对照通过，另核对九个包默认及全量两种输出。石界仅补目标中文表的 23 行，剩余 54 个图标的原始英文行逐条核实为空格。客户端悬停与采掘仍需实测。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50364279891) 已通过，候选树 `f48be44d4956026ee31ead19bddf934795349b56` 与本地核验版本一致。

</details>

### B-M-383 Translate the Song Player request failure notice at its player message sites (382)

- [产品 PR #383](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/383) · Head `3be9acc8b236791803d246f381c17419177ebdf3` · 合并 `f0562b6ed3cf37b5a5867fbea664e6f883033769`
- 直接修复 [#382](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/382)（已关闭） · 关联追踪 [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223)（OPEN）

> **复现与修复**
>
> Music Player v0.61 原包（SHA-256 `3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022`）在固定基线和开发前主线的六处请求失败消息均遗漏连接提示。去颜色后，命令后跟括号的写法会被判为函数源码。只在受支持的原生表单作用域内，核对共享私有常量的每个引用都直接发送给表单玩家，为消息分配专用键。全局文本过滤器、歌名和输入值查表不变。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> 在原包、固定基线、开发前主线回放曲名、编号、最新、热门、最早及翻页六条失败路径，原始英文一致。用同一份真实输入逐组比对候选与主线。候选 fresh、旧表缺行、双语与仅中文各三轮回填共 8 组，64 个脚本解析通过。保留全部 137 个既有英文键。除 ui.js 与目标语言条目外，其他文件逐字节相同。
>
> 用原包 API 模块在请求边界模拟失败，48 次候选回放均命中相同的消息键。标记译文、两个命令、格式码和原文回退符合预期，输入事件及请求载荷与原包相同。永久测试包含可写、混用、非原生绑定、同名输入和脚本片段等保护项。
>
> Minecraft 客户端显示和真实网络服务仍为 UNCOVERED。#223 的控件实测另行跟踪。
>
> Node 22.24.0 公开测试 1252 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `373c50846ec91bdaa86f6fdad058f02e4f09614e`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `3be9acc8b236791803d246f381c17419177ebdf3`
>
> **复核**
>
> **PASS**。复查 `3be9acc8` 相对 `373c5084` 的变更。从远端候选重跑原包，同输入逐文件对照 8 组、64 个模块及 48 次失败分支，原有 137 个英文键、双命令、真实 API 请求结构和输入一致，连续三轮双语和仅中文回填均保持。补查 6 个其他原包的 2,442 个文件与工作表条目（固定生成 UUID）相同，另有 72 条正常与其他流程及 72 局节奏回放。P2 合成边界：外部脚本若自行把原生玩家 sendMessage 改成仅接受字符串的函数，可能不接受 RawMessage。检查的实际样本未发现该模式，不改变原生消息协议。终端排版及外网仍为 UNCOVERED。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50367249825) 已通过，候选树 `809e57879cdcc8705548285df599960dcfb06a35` 与本地核验版本一致。

</details>

### B-M-385 Keep both Casino War stake buttons in Chinese-only language imports (205)

- [产品 PR #385](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/385) · Head `76df699cc9496778ca992d96e75a40f52350e9b4` · 合并 `a8c5f8f099db940804370a8b352d7a2a9c2db304`
- 直接修复 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **问题与边界**
>
> BTA6 2.7.0 原始世界（355c13aa…）配旧 FULL（9e9f09b1…）中逐字提取的 RP 中文稿，主线把英、西两种作者语言的平局追加金额按钮注册到 1009/1064，删除了原有的 277/725 译文。固定对照保有旧行但没有该菜单的动态替换。固定版的 ball/items.js 仍有 #188 已知语法错误，未算作执行通过。本轮没有拿重建输入替代最初遗失的两份整包。
>
> 仅在实际 war.go 菜单、词典和金额格式吻合、键无歧义时恢复编号按钮模板。普通词典原文和通用对齐保持不变。沿用单方缺失或参数有误时的独立回退。混合回填额外核验两条英文编号行及各自普通键来源。#205 保留跟踪其他案例。
>
> **实际核验**
>
> 候选与开发前主线各自从原始脚本配旧 FULL 仅中文稿开始，连续三轮。每轮 4,829 条注册逐项一致，四语表只恢复菜单模板。脚本只变 cards.js。主线原有的四条多行编号轮间变化未扩大。
>
> 双语转仅中文和仅中文转双语各两轮，逐轮与同输入主线比对，注册表相同。全部七组回放最终 ActionFormData.button，覆盖两个作者语言、中文与英文客户端和未知语言、筹码足够与不足。确认开战金额、投降选项、图标及原文回退。
>
> 另比对原版 fresh、旧 FULL 双语稿、当前 79ff4bcf… 双语整包、00388f73… 仅中文整包及旧 FULL 成品再转换。除自动生成的资源包 UUID 及其世界引用外逐文件一致。12 组候选共 1,200 个脚本解析通过。
>
> 新增 21 项永久回归。旧方案中错误金额影响另一组和混合回填遗漏的问题已在提交前纠正。P2 边界为精简合成词典的普通键轮间差异，以及人工填写同格式但语义错误的译文无法自动判词。完整原包及完整字典未新增非目标变化。Minecraft 实机和实际交易为 UNCOVERED。
>
> Node 22.24.0 公开测试 1273 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `f0562b6ed3cf37b5a5867fbea664e6f883033769`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `76df699cc9496778ca992d96e75a40f52350e9b4`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `76df699c` 相对 `f0562b6e` 的变更。远端复验原版脚本配旧中文稿，100 份 JS 无解析错误，金额与投降分支、作者两种语言及已知和未知客户端共 12 次回放通过，结果摘要与本地一致。12 对完整转换覆盖三轮仅中文、两方向混合、fresh、现行原包和旧成品，4,829 条普通注册未新增差异。独立复审查出的单方损坏及精简词典转双语遗漏已在提交前修正。旧 FULL 成品重转的 2,634 个文件逐一相同。精简词典的非真实布局差异和同格式错误译文仍作为 P2 边界。缺最初两份旧整包，实机及交易未验，#205 继续跟踪。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50370269825) 已通过，候选树 `fa40bf5cbb10e406ee184e85598282dda2bc25cf` 与本地核验版本一致。

</details>

### B-M-386 Localize the shared BTA6 casino round countdown in the action bar (384)

- [产品 PR #386](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/386) · Head `ec28a3c20ae3e220651d61e455a8172b519927f7` · 合并 `5c6c135999fa7cce36b00d0109273432a790a2a0`
- 直接修复 [#384](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/384)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **问题和处理**
>
> 在 BTA6 2.7.0 原始世界（355c13aa…）配旧 FULL 的 RP 中文表时，轮盘、转盘、赛马和宾果四个入口先替换倒计时秒数，再向玩家发送，导致整句查表失败。固定版的相关模块和开发前主线各 48 局、1,664 条均为原文。固定版 ball/items.js 有 #188 已知语法错误，未计为执行通过。
>
> 只为确认过的共享计时器及英、西 round_in 字段添加两个数字显示模板。保留原始字典、既有脚本键、计时和下注逻辑。检查来源、跨包占用、重复行和参数。显式修改显示稿优先，默认值允许从已核实的原键带回中文，坏行不连带删除其他语言已有稿。与 #205 有关的旧稿证据继续独立跟踪。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 13 对完整世界，包含 fresh、两种现行语言整包、旧双语表、仅中文连续三轮、五种删行或区分译文的控制输入、旧 FULL 成品重转。每个候选解析 100 份脚本。核对动态注册与四语表，生成包 UUID 及其引用成对归一后未发现非目标文件变化。
>
> 原始脚本的 12 组回放共 576 局。19,968 个动作栏提示中，14,144 个按对应译文显示，5,824 个按作者语言保留原文。覆盖单人、双人、HUD 开关及叠加。另做 24 组连续两局，2,424 条倒计时、72 次模拟支付和记账、15 次返还均符合原逻辑。与开战按钮混合回填 36 次没有新增注册差异。
>
> 单独核对旧 FULL（9e9f09b1…）的成品脚本。原输入自身已把两种倒计时都写为“赔率 x{0}”，原始成品、主线与候选 1,664 条显示相同，仍是错误文案。此处只验证重转不改动，未作为译文恢复通过。请从原版脚本配旧译文回填。
>
> 15 项新增回归含显式译文、默认值更新、来源错位、损坏参数和缺行。Minecraft 实机、多人真实同步、实际入账为 UNCOVERED。
>
> Node 22.24.0 公开测试 1288 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `a8c5f8f099db940804370a8b352d7a2a9c2db304`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `ec28a3c20ae3e220651d61e455a8172b519927f7`
>
> **复核**
>
> **PASS**。复查 `ec28a3c2` 相对 `a8c5f8f0` 的变更。重新核对远端文件及原版脚本配旧 FULL 中文稿，100 个模块解析通过，4,829 条普通注册不变，48 局的 1,664 条提示均收到对应秒数和译文。另查开战按钮、四个入口和双行参数，支付与结算调用保持。独立复审指出的默认英文遮住后补旧译、损坏来源清掉另一种语言编辑均已修正并复测，36 项倒计时与开战组合回归通过。旧 FULL 已写入错误词条的成品不在修复范围，实机、真实同步和交易仍未覆盖。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50372372331) 已通过，候选树 `82ee30526d85d14deb0283f652e06ab23c422192` 与本地核验版本一致。

</details>

### B-M-388 Localize BTA6 zone descriptions beside custom place names (387)

- [产品 PR #388](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/388) · Head `7ba01100fe967d0693b19e6f3220e368bf9fe5ef` · 合并 `f134eaf403b2982d41c1d71920a8a942cfb2cbb7`
- 直接修复 [#387](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/387)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **复现与改动**
>
> BTA6 2.7.0 进入地点时，脚本把地名与 ZONE_TAG 说明拼成一行。未登记的自定义地名会让整行无法翻译。在现行双语、仅中文两个样本里，各 18 类 × 英西两侧，固定对照 0/36，开发前主线 2/36，候选 36/36。原始未翻译世界继续使用原文。固定对照的 ball/items.js 有 #188 已知语法错误，仅回放相关模块。
>
> 复用已有 HUD 通知槽，按实际地点字段、语言、源文、注册和所属脚本验证旧键。保留已登记地名和整行翻译，自定义地名按字面显示。复用已确认的引导字幕及 zone.safe 共用键。对于缺行导致的位置错认，只在确认的 2.7.0 地点脚本和当前格式的历史表中保留相应字段归属。不新增语言键，不改全局匹配顺序。旧 FULL 的中文表存在已知错位，未能确认的说明仍显示原文，避免新引入串译。已有整行译文及 #205 历史问题不在本项修复范围内。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 当前 Release 原始世界 355c13aa…、双语 79ff4bcf…、仅中文 00388f73…，以及各两轮真实导出回填。另测拆行、关闭注入、烘焙、旧 FULL 成品、从旧 FULL 提取语言表配原始脚本、完整对照和删行。共 43 组，每组 2,634 个文件，4,300 个生成模块经 Acorn 和 Node SourceTextModule 解析。
>
> 24 组删行覆盖银行、安全区、出租车及地点表首尾，连续两轮。各组 35 条保留翻译，1 条仅回退其源文。与对应未删行的输出逐项比对，登记关系恢复一致，非缺失项的语言值未变。标准七组所有语言文件与开发前主线逐字节相同。世界新建资源包的随机 UUID 单独核对清单和引用。原始、关闭注入和 FULL 成品没有其他文件差异。
>
> Node 执行生成的进入地点检测和 HUD，检查 3 种加载场景下 299,700 次 setActionBar 输出，包括按正常和反向加载、只加载相关模块、无 locale、已有地名、优先级、GPS、到期、重复进入、地点记录和成就。另回放 738 组引导标题及字幕和 492 个手机地图按钮，验证共用键与未删行对照。
>
> Minecraft 实机显示及客户端交互仍为 UNCOVERED。未上传商业样本。
>
> Node 22.24.0 公开测试 1300 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `5c6c135999fa7cce36b00d0109273432a790a2a0`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `7ba01100fe967d0693b19e6f3220e368bf9fe5ef`
>
> **复核**
>
> **PASS**。复查 `7ba01100` 相对 `5c6c1359` 的变更。逐项核对 9 个文件及产物后，用远端候选重做了双语、仅中文、缺行和旧稿共 6 组转换，每组 2,634 个文件在核对随机资源包引用后与候选记录一致。另从只读原世界的 LevelDB 读取 43 个地点并核验对应方块。以 ES 模块链接真实 index、registry、i18n、core、hud 等，模拟客户端 API，在原地名和改名场景完成 84 轮共 3,612 次进入检查。原始地点 Casino Royal 也能复现，保留名称后显示正确说明。核对重复进入、已有名称、默认语言、无 locale 或读取异常、英西缺译、玩家访问记录、成就调用和世界写入，没有发现新增回归。已知旧表错位的非目标整行以及 Minecraft 实机验证仍单独跟踪。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50451195810) 已通过，候选树 `d12820d73117ea9ff032a234a8f1ac333e0e695f` 与本地核验版本一致。

</details>

### B-M-392 Keep BTA6 snack names consistent in shops and deliveries (390)

- [产品 PR #392](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/392) · Head `cef8ce2e4826488d36c5796f87cd80c69fdc4115` · 合并 `b3db2dc677df06dfeb7a3567303b1319442c356a`
- 直接修复 [#390](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/390)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#389](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/389)（已关闭）、[#391](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/391)（已关闭）

> **复现和范围**
>
> 针对 #390，基于 f134eaf。仅处理有对应食品定义和商品目录的 BTA6 2.7.0。把 SNACK_ES 的实际字段与同包物品 ID、原作者语言表及现有显示键核对，再把相同的名称和独立回退用于商店与手机送货箱。遇到自动生成的旧记录指向家具或另一种食品时优先使用同 ID 名称。保留已有手改和不同的有效译法。未改变通用注册、商品定义、发放或领取代码。另见商店标题 #389、买卖收据 #391。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 真实世界 355c13aa、79ff4bcf、00388f73 及 9e9f09b1 补充对照。原始脚本加实际导出的语言文件，包含两轮回填、双语转仅中文、去除单行、手改、历史译表、关闭注入和预烘焙等 38 组。3,800 个生成脚本经 Acorn 及 Node 模块解析。380 份语言文件中，仅人为删去西语或英语原文后的第二轮有 3 份文件共 6 行自动别名继续保留原文回退。常规输入的语言文件逐字节一致。
>
> 实际模块回放 304 组，核对 20,976 个按钮与 15,200 行清单。两轮混合回填中每轮 22 个错误按钮、50 行错误清单均已纠正，中文历史中的饮品不再使用咖啡馆名称。旧表中 10 种有效的异译均保留。无 locale、英西作者语言及默认语言均覆盖。
>
> 实际点击 3,312 次，对照价格、索引、发放参数、消息及写入。72 次清单操作覆盖取消、无空间、部分领取、全部领取与堆叠。经济接口使用替身。仓库 bta-shop-real.js 的 14 组真包专项通过。
>
> 固定 8aa0324 的独立回放也复现了饮品与清单错误，其 #188 已知 ball/items.js 解析失败未计通过。商业文件均留在库外。Minecraft 实机 UNCOVERED。
>
> Node 22.24.0 公开测试 1308 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `f134eaf403b2982d41c1d71920a8a942cfb2cbb7`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `cef8ce2e4826488d36c5796f87cd80c69fdc4115`
>
> **复核**
>
> **PASS**。复查 `cef8ce2e` 相对 `f134eaf4` 的变更。按实际 PR 重新比对 7 个文件及 202 份候选文件。另用独立模块装载器，从持久化属性直接驱动送货箱，覆盖 19 组输入、银行与商店两种加载次序，950 次调用。空箱、非目标、关闭注入等 644 次结果与基线相同，混排的 1,020 行非食品结构不变，714 行食品与同 ID 商店按钮逐节点一致。重复、反序、跨堆叠、无客户端语言、手改、缺译及不同历史译法均通过。未纳入收据 #391 和目录 #389，实机仍待验。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50456351263) 已通过，候选树 `9d36fc424866358925502bf8070955511ca5a1d9` 与本地核验版本一致。

</details>

### B-M-395 Keep BTA6 directory and catalog entries aligned across imports (389, 394)

- [产品 PR #395](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/395) · Head `8e874ba8b0ee486195d6a796d1c3ab8346961965` · 合并 `4bb16e3a40ade5297053094381aeee13e06fe5e3`
- 直接修复 [#389](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/389)（已关闭）、[#394](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/394)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#391](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/391)（已关闭）、[#393](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/393)（已关闭）

> **范围与复现**
>
> 两个问题共用 BTA6 2.7.0 的 i18n 词典和名称复用流程。用 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的原世界（355c13aa）、双语（79ff4bcf）、仅中文（00388f73）和已汉化世界（9e9f09b1）分开验证。主线在双语导出后只取中文回填原始脚本，商店、职业及装备出现错认。固定对照也存在咖啡馆标题误用饮品的情况，较早的装备按钮多显示原文。固定树的 ball/items.js 有已知 #188 语法错误，未将其计为可运行。
>
> 仅在包配对、历史语言表、脚本版本、词典字段与作者原文相符时保留商户和职业行。独立商户名称优先，有效的实体名称和各语言的手改仍然保留。
>
> 对实际商店清单中的同一 ID，核对原始名称、旧版标记和来源，重用已确认的物品或方块键。保留导出过的商品身份，避免缺少西语食品名称时占用目录空位。未修改全局分配优先级、库存、数值或世界逻辑。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验收**
>
> 77 组真实转换，覆盖原始、历史、双语转仅中文、两轮回填、拆行、缺行、手改、直接写入中文与关闭运行时。每轮用原始脚本和实际导出的语言文件。检查 202,818 个文件指纹，生成的 7,700 个 JS 通过 Acorn 和 Node 模块解析，核对 770 份语言文件。生成资源包的随机标识先检查引用和版本，再归一对比。
>
> 770 组英西作者语言、默认语言和不同客户端组合，含无 locale。重放 18,480 个商户选项、6,160 个目录项、3,850 个职业按钮和 31,570 个装备家具按钮。双语转仅中文首轮英西各有 14、9 个装备家具按钮恢复为完整历史下的显示。两轮普通及拆行回填与完整中文对照一致。53,130 个食品按钮和 38,500 行送货箱不变。270 次录用和配套购买对照通过。项目真实商店 14 组和真实动态模板套件通过。
>
> 旧表已经丢失且没有可靠归属的译文保留原文。已有来源冲突的旧双语行不强行重排。拆行后仍有 8 条非本目录原文与主线显示相同，未计作修复。西语警员同名另见 #393，交易收据另见 #391。使用真实生成模块、语言表和模拟的游戏接口，Minecraft 实机未覆盖。样本和派生内容均未入库。
>
> Node 22.24.0 公开测试 1338 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `b3db2dc677df06dfeb7a3567303b1319442c356a`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `8e874ba8b0ee486195d6a796d1c3ab8346961965`
>
> **复核**
>
> **PASS**。复查 `8e874ba8` 相对 `b3db2dc6` 的变更。用远端草稿提交重新比对 204 个文件和实际差异，核对两种旧双语实体记录、独立手改、跨语言与缺行回填。以另一套模块加载和表单驱动方式改变加载顺序和价格倍率，21 组世界各做 5 种回放。每次点击 15 家商店 244 项商品，另验证 24 个商户选择、取消和越界。25,620 个模拟购买请求与 2,730 个商户设置结果同主线核对，包含商品 ID、金额、数量、图标、音效、商誉、商户类型与持久化内容。对应完整历史的普通及拆行商品显示一致，交叉语言未引入回退。真实动态模板 11 组通过。模拟接口未替代客户端实测，已缺失且来源无法确认的历史翻译不推断。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50463926815) 已通过，候选树 `2061b7a1c69b8f168d1fe5cd6e9a7c67929e4da7` 与本地核验版本一致。

</details>

### B-M-396 Use the existing BTA6 shop receipt templates for purchases and sales (391)

- [产品 PR #396](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/396) · Head `75cca35a19ac78163a15d32cb18efa70d78233a2` · 合并 `a188b439af22e3e8589776e5634b858741b99139`
- 直接修复 [#391](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/391)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现和范围**
>
> 使用 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界（355c13aa）、双语（79ff4bcf）、仅中文（00388f73）和已汉化整包（9e9f09b1）。在固定对照和开发前主线重放商店购买及库存回售，英西作者语言都发出原文，已有四条收据翻译未被使用。固定对照只重放可执行的相关模块，ball/items.js 有 #188 已知解析错误。
>
> 在已确认的商店、词典、核心消息发送和配对语言表上，适配购买和出售的成功提示。沿用商品编号对应的名称、原前缀和三个可调序参数，保留价格计算、库存、回款、声望、声音和事件。失败和取消路径不改。
>
> 只回填中文且缺少购买行时，卖出会占用购买位置。按英西独立字段保留位置，核对作者源文和完整参数。遇缺译、错源、歧义或不适用的客户端保留原调用。正常词典注册不变。
>
> 另发现出售列表本身的名称已有缺译，单独跟踪。此处保持购买、出售和酒吧表单逐项一致。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 55 组真实转换，含 fresh、双语、仅中文、两轮真实导出回填、跨语言回填、拆行、旧版金额在前、四行逐一缺失、手改和关闭运行时。所有回填从原始脚本开始。检查 144,870 个文件指纹，5,500 个脚本通过 Acorn 和 Node 模块解析，核对 550 份语言文件。随机包标识校验引用后再归一对比。除两组仅中文首次缺购买行的两条原文归位外，普通注册一致。
>
> 分批完成 550 组前后回放，含默认语言、英西交叉、无 locale 和不匹配客户端。核验 10,450 次表单、3,300 份成功提示（含存入送货箱）、4,950 条取消或失败等路径。两种物品数量下走真实库存扣除、回款及统计调用，金额和购买事件一致。首轮连续运行在 420 组后达到内存上限，完整分批重跑与已完成结果逐项一致。
>
> 另测 36 组带译文世界、108 组作者语言和价格配置。15 家商店覆盖 26,352 次购买、7,776 次回售、756 次酒吧购买。项目真实商店专项 14 组及显示模板 11 组均通过。
>
> UNCOVERED 为 Minecraft 实机、经济模块真实余额和持久化。Node 回放执行真实生成脚本，游戏接口及经济收支使用记录替身。未提交商业样本。
>
> Node 22.24.0 公开测试 1347 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `4bb16e3a40ade5297053094381aeee13e06fe5e3`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `75cca35a19ac78163a15d32cb18efa70d78233a2`
>
> **复核**
>
> **PASS**。复查 `75cca35a` 相对 `4bb16e3a` 的变更。只读检查 8 份差异、核心消息发送、成功和回退分支及键认领。另用独立加载顺序和商品逆序选择，模拟语言属性读取失败、出售选择后物品不足、通知抛错等行为。54 组世界各 5 种设置，前后逐项对照 65,880 次购买、19,440 次出售成功及同量移除失败，6,210 次取消和 540 次故意发送异常。价格、图标、参数、原始失败路径、统计、事件和交易结果均一致。已单列出售表单原有漏译 #397，实机仍未覆盖。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50466694514) 已通过，候选树 `2654c6b8462b1c2258ad8737c28665591548ce28` 与本地核验版本一致。

</details>

### B-M-400 Keep the BTA6 Spanish police job separate from the station (393)

- [产品 PR #400](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/400) · Head `154ecf96033e52a9caed0ae96e6df2e90c03caef` · 合并 `dcfc7ae7adcf65d7d21ff5b6cf4d3dd1e718c1ff`
- 直接修复 [#393](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/393)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#398](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/398)（已关闭）、[#399](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/399)（已关闭）

> **复现与修复范围**
>
> [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界 355c13aa、双语 79ff4bcf、仅中文 00388f73 和已汉化整包 9e9f09b1 分开核验。固定对照与开发前主线都将西语警员按钮登记到同文地点。录用提示、当前职业没有可独立使用的西语警员译文，按原规则保留 Policía。固定对照 #188 的其他脚本语法错误仍单列。
>
> 仅在已识别的 2.7.0 职业菜单、英西职业身份、无独立西语职业键且相同名称确由地点模块登记时，修改该选项首行。根据本次实际来源判断，兼容缺行后编号变化。保留其他按钮、地点、词典以及原有职业规则。单列商户设置的地点归属 #399、到账提示 #398。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 43 组真实转换，含 fresh、双语、仅中文、实际导出反复回填、跨语言、旧表、整包、拆行、关闭运行时、缺少职业或地点行、手改地点名。检查 113,262 个文件指纹，先核验自动生成资源包标识与引用，再归一对比。4,300 个脚本通过 Acorn 和 Node 模块解析。430 份语言文件逐字节一致。41 组仅改 jobs.js 的一处按钮名称，已汉化整包及关闭运行时的输出无差异。
>
> 实际加载任务、核心、库存、职业及 HUD 等脚本，344 组语言与客户端组合，包括默认作者语言、无 locale，前后对照 3,784 次菜单。836 个原本显示错误的按钮恢复职业原名。688 次通缉限制，以及在职索引、取消、辞职、重新录用、任务、值班、装备和工资均核对。角色以外的按钮、工资参数、颜色、换行、消息和写入记录保持一致。
>
> 真实显示模板专项 11 组。原世界脚本配真实导出语言文件，未修改商业样本或既有断言。
>
> UNCOVERED 为 Minecraft 实机。上述 Node 回放以游戏接口替身记录行为，另通过真实经济模块核实了 #398 的支付场景。
>
> Node 22.24.0 公开测试 1350 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `a188b439af22e3e8589776e5634b858741b99139`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `154ecf96033e52a9caed0ae96e6df2e90c03caef`
>
> **复核**
>
> **PASS**。复查 `154ecf96` 相对 `a188b439` 的变更。复核全部 6 份变更，20 处页面版本引用逐项核对。另行加载真实 jobs、core、i18n、city2 脚本，交替模块顺序及客户端配置。43 组世界各 3 种设置，同一玩家在英西及默认语言下轮换五个职业，对照 6,192 次菜单操作与 2,580 次任务工资调用。警员首行、通缉限制、装备发放、在职与退出、按钮图标和工资参数均符合预期。原有地点缺行回填见 #399，工资到账提示见 #398。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50468547798) 已通过，候选树 `313fb001e54aba17ebaa4f8355895797cdb2857f` 与本地核验版本一致。

</details>

### B-M-401 Use the same BTA6 item labels when buying and selling (397)

- [产品 PR #401](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/401) · Head `2c5ec4d7e09cf2210dadec36b44d44a415bcf173` · 合并 `d72cb2b582e1f209089c200023e584d3a7f7a951`
- 直接修复 [#397](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/397)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现与边界**
>
> [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界 355c13aa、双语 79ff4bcf、仅中文 00388f73 和已汉化整包 9e9f09b1 分开核验。固定 8aa0324 的买卖两页都显示原名，已知的 #188 问题另列。开发前的主线在中文客户端购买格洛克手枪时有译名，出售时仍显示 Glock，常用双语和仅中文各有 70/72 行不一致。
>
> 仅在匹配原版库存筛选、物品 ID、价格和两种图标分支的出售循环内复用购买页的名称。保留原有文本兜底、金额及两个空格。图标、选项顺序、取消、扣物、入账和收据沿用原逻辑。
>
> 缺行复测发现，既有的仅中文回填会让战术刀采用饮料译名，步枪采用刀具译名。若直接沿用购买名，错误也会带到出售页。校验四项商品 ID、NAMES 中唯一的英西原文和实际商店后，在历史表有缺口时保护相应旧键。没有加入中文译文，也没有更改全局匹配规则。
>
> 只要求买卖同名，个别原本没有选中对应译名的物品另行核查。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 59 组真实世界转换，含实际导出连续两轮与跨模式回填、旧表、原包、拆行、关闭运行时、已汉化整包、手改别名、缺行及成对缺行。验证自动生成标识及引用后，比对 155,406 个文件指纹。5,900 个脚本经 Acorn 和 Node 模块解析，检查 590 份语言文件。39 组只改 shops.js，2 组输出完全相同。另 18 组的登记或语言修正限定在上述商品原名及其商店别名。缺行对照逐项核实完整表和该商品自身回退。
>
> 加载生成的商店、物品栏、核心、配置和经济等模块，354 组语言组合。25,488 次售出，50,976 行按钮，前后买卖名称不一致从 20,724 降为 0。另核对 5,664 次取消或越界，354 次满背包转银行。对照回款、图标、音效、统计和写入记录。另 54 组覆盖余额不足、现金、银行、临时存放及领取、酒吧、满背包。
>
> 仓库真实商店专项 14 组。Node 回放使用游戏接口替身，Minecraft 实机排版、交易与持久化仍属 UNCOVERED。
>
> Node 22.24.0 公开测试 1354 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `dcfc7ae7adcf65d7d21ff5b6cf4d3dd1e718c1ff`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `2c5ec4d7e09cf2210dadec36b44d44a415bcf173`
>
> **复核**
>
> **PASS**。复查 `2c5ec4d7` 相对 `dcfc7ae7` 的变更。逐项检查 7 份改动和 20 个页面版本引用。独立加载实际生成的 shops、i18n、core、bank 与 itemicons，交替模块顺序和客户端设置。58 组世界各 5 种配置，倒序核验 70,760 次购买、20,880 次出售和 20,880 次临时扣物失败。对照 457,040 行出售按钮、6,670 次取消和 580 次发送异常，检查索引、双方图标、价格与收据名、扣款与回款、统计和声望。两轮仅中文缺行另按物品 ID 与词典来源核对。整包静态对照，客户端未测。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50471473744) 已通过，候选树 `9f2d508e46a46de7471a8d86e007547953313e5e` 与本地核验版本一致。

</details>

### B-M-404 Show the actual BTA6 job payment in salary messages (398)

- [产品 PR #404](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/404) · Head `25e34f62c2bb49618bc25125656ede52f7ad9944` · 合并 `bdffa896938b6464be52cca0dc3bb20df72a0bc5`
- 直接修复 [#398](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/398)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#403](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/403)（已关闭）

> **复现与修复**
>
> 使用 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界 355c13aa、双语 79ff4bcf、仅中文 00388f73 及已汉化整包 9e9f09b1。固定 8aa0324 可运行的职业相关模块和开发前主线均确认，工资已入账而中文客户端仍显示 Salary 或 Salario。固定版另有 #188，不计入模块通过数。
>
> 仅在职业任务监听器、收入及事件调用、核心发送函数和独立词典字段匹配时使用原有工资键 566、1488。传入 earn 的实际返回值。保留原有前缀、货币符号、发送顺序、有效玩家判断、到账条件和后续任务提醒。按作者语言与客户端独立回退。缺少其他待改写文字的任务脚本也适用。
>
> 对仅中文的编号模板保留原有字段身份，避免在手改时丢失有效译文或让错误模板挤占录用消息。空缺、错位、重复、来源冲突的金额模板不启用。背包满时的单独转存提示见 #403。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证**
>
> 53 组世界转换，覆盖首次、双语、仅中文、真实导出连续两轮与交叉回填、旧表、整包、拆行、关闭运行时、缺行、手改和错误格式。确认输入来源及资源包引用后比对 139,602 个文件指纹，5,300 个脚本经 Acorn 与 Node 解析，530 份语言文件核对。42 组启用至少一种工资译文，8 组输出不变。6 组仅中文变体消除旧错位或多余待翻译行，保留录用与自定义名称。
>
> 实际加载生成的任务、职业、核心、配置、物品栏和经济模块。530 组配置，五种职业，10,600 次非关联任务和 10,600 次匹配任务，7,950 次有到账、2,650 次零额度。部分支付和跨日各 2,650 次，2,385 次转银行。4,200 条工资消息命中译文，其余逐项核对缺译、非目标或整包原有行为。收入上限、统计、余额、物品写入、交易记录、声音、事件和后续提醒均对照。
>
> 仓库职业显示模板专项 11 组。游戏 API 由 Node 替身提供，Minecraft 实机的排版、多人入账与重载持久化为 UNCOVERED。
>
> Node 22.24.0 公开测试 1357 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `d72cb2b582e1f209089c200023e584d3a7f7a951`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `25e34f62c2bb49618bc25125656ede52f7ad9944`
>
> **复核**
>
> **PASS**。复查 `25e34f62` 相对 `d72cb2b5` 的变更。复核 7 份变更，页面 20 个版本引用与资源地址逐项比对。另行加载职业、核心、词典和地点模块，按三种顺序和客户端配置在同一玩家上轮换五个职业、英西与默认作者语言，独立控制实际支付和延迟提醒。159 组，4,452 次菜单、3,180 次录用、9,540 次任务结算。3,180 次无关任务无支付，3,180 次零支付无工资提示。按任务状态核验延迟回调的 6,360 次提示和 3,180 次抑制，检查实际装备、写入和事件。错误模板场景中另核验 40 次恢复正确译文的录用通知与非中文客户端的原显示。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50472997807) 已通过，候选树 `3797d6f4d35f5c496c7aa4d9732267d9c91f3b61` 与本地核验版本一致。

</details>

### B-M-405 Keep BTA6 police and hospital translations separate on reimport (399)

- [产品 PR #405](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/405) · Head `543437e3501a68008e3b8a387711156171cb3730` · 合并 `423fa0578295157cafb7db4a2937c99683bc7591`
- 直接修复 [#399](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/399)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#393](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/393)（已关闭）

> **复现和范围**
>
> 使用 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界 355c13aa、双语 79ff4bcf、仅中文 00388f73、已汉化整包 9e9f09b1。用原始脚本连续回填实际导出的语言文件。开发前主线只删去西语警局行，商户设置中的医院会回退 Hospital。反向删除医院行时，医院又可能显示为警局。自定义地点译名还可被完整提示占用。固定 8aa0324 以相同缺行输入另复现前述警局问题，第二轮仍残留 Hospital。固定版 ball/items.js 的 #188 另列，不计入候选脚本通过数。原有 #393 职业按钮单列验证。
>
> 依据 sendTo 的实际调用、worldLang 和 type 分支核对四句放置提示、两种警局名称与共享的医院名称。仅在配对资源有部分历史、缺口没有原文可核对、其余来源不冲突时保护相应位置。主键和带序号的键在同一城市脚本内处理，不改变通用对齐次序。保留商户选择、传送、导航和地图数据。
>
> 73 组世界，含 46 组单行、同时缺行、完整提示、手改别名、来源冲突及第二轮实际字节回填。核对包标识与引用后比对 192,282 个文件指纹，7,300 个脚本经 Acorn 和 Node 解析，730 份语言文件逐项核验。只修正有错位的 12 组，变化限于 30 份脚本中的相关登记和 48 份语言文件中的对应行。其余 61 组无差异。
>
> 读原存档 43 个地点，以已有警局、移除测试地点及内存中补入医院点位分别测试，未写回存档。438 组配置，1,314 次传送和 1,314 次地图图标检查。1,752 条放置提示中 48 条恢复对应文字，876 条开场地点字幕中 56 条恢复。检查了回调、标题时间、其他文字、声音及写入记录。
>
> 实际加载生成的商店与核心服务，184 组商户配置，共 5,152 次设置表单。覆盖全部 24 个选项、取消与越界。24 组配置修正医院名，其他显示、商户种类、皮肤、名牌和保存字段一致。仓库职业显示模板专项 11 组。
>
> Node 回放使用游戏接口替身，未在 Minecraft 客户端验证字幕排版、地图渲染、多人环境及持久化。
>
> Node 22.24.0 公开测试 1359 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `bdffa896938b6464be52cca0dc3bb20df72a0bc5`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `543437e3501a68008e3b8a387711156171cb3730`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `543437e3` 相对 `bdffa896` 的变更。复核全部 8 份变更，核对 20 处页面版本及上下文分配只在对应文件、原文和已确认历史绑定上生效。独立以另一套模块加载、记录和语言解析方法交换作者语言与客户端，219 组职业回放，6,132 次菜单、4,380 次录用、13,140 次任务结算。另比对 438 组商户菜单的 10,512 行，32 次恢复目标医院名，其他标签、11,388 次设置结果和 106,872 个购买分支的索引、物品、价格及写入均一致。固定 8aa0324 另以相同输入核实两个地点各两轮的错位，固定版 #188 没有计作通过。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50474934955) 已通过，候选树 `364b0aa60a9ad898a8331adea1e3fab9d2ed43d3` 与本地核验版本一致。

</details>

### B-M-406 Use verified BTA6 item display names for shared shop labels (402)

- [产品 PR #406](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/406) · Head `c59470c7b808638ac6c95fe588fed46384b9aec2` · 合并 `d3ef63804565aa4002f0da7e991744ef0c252c3b`
- 直接修复 [#402](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/402)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现和范围**
>
> 核验 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界 355c13aa、双语 79ff4bcf、仅中文 00388f73 和已本地化整包 9e9f09b1。固定 8aa0324 与开发前主线 423fa057 均能复现。中文客户端选装备商店第九项，背包物品已有中文，买卖按钮和两张收据仍显示 Handcuffs 或 Esposas。固定版 #188 单列，仅运行可加载模块。
>
> 保留已有脚本、原生物品、常规物品及方块的名称优先级。只有两条原名均无独立脚本键、定义唯一且位于配对行为包、明确声明同一 ID 的显示键、英西原文均吻合时才补充名称。复用商店现有别名和手改保护，无译文时沿用作者语言。未修改物品文件、价格、交易脚本或其他商品的选择分支。
>
> 53 组世界含新转换、禁用运行时、双语与仅中文历史、跨模式、较早的资源包语言表、两轮实际输出回填、手改、自定义百分号、缺行、原文、占键和来源冲突。核对生成包标识和引用后比对 139,602 个文件指纹，5,300 个 JavaScript 模块通过 Acorn 和 Node 解析，核验 530 份语言文件。36 组仅手铐的商店名称引用与四份语言表中对应的别名行变化，另 17 组无差异。仓库商店专项另过 14 组。
>
> 424 组英西作者及客户端配置，含无语言信息、交叉语言和原始分支。使用生成的商店、经济和背包模块回放。144 组共 576 处按钮和收据恢复对应名称。初始 1,000，购买后 800，回售后 840，数量先增后减。核对取消、资金不足、空背包和图标。全部 72 个可回售项共 30,528 次回售，6,784 次取消或越界，物品、金额、事件、声音和状态记录均与基线一致。
>
> Node 回放使用游戏接口替身，Minecraft 客户端的表单排版、交易入账、多人及重载持久化未实机验证。
>
> Node 22.24.0 公开测试 1362 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `423fa0578295157cafb7db4a2937c99683bc7591`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c59470c7b808638ac6c95fe588fed46384b9aec2`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `c59470c7` 相对 `423fa057` 的变更。检查六份变更与 20 处页面版本引用，核对配对包、明确声明、双语源值和现有名称优先级。另用独立语言解析、接口记录及正反模块加载顺序，在 52 种可按原脚本加载的输入上复核 260 组配置。逐项核对 63,440 次购买、18,720 次回售和 18,720 次移除失败，另有 5,980 次取消和 520 次断线发送。63,200 张译文收据与 18,960 张原文收据均符合预期。图标、索引、费用、库存操作、回调和声音等记录一致。已本地化整包在开发回放与静态比对中单列。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50476741099) 已通过，候选树 `74f8b256c6fe054ec535609a519d7c3dd5a238f6` 与本地核验版本一致。

</details>

### B-M-407 Translate BTA6 bank overflow notices for cash and change (403)

- [产品 PR #407](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/407) · Head `0bf72c8fa51c9697982fca0b5942e914b483fc94` · 合并 `9862362fdadef2b12fa71e7b45d88c3cfe2af8c5`
- 直接修复 [#403](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/403)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现与边界**
>
> 使用 [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 的 BTA6 2.7.0 原世界 355c13aa、双语 79ff4bcf、仅中文 00388f73 和已本地化整包 9e9f09b1。固定 8aa0324 与开发前主线 d3ef6380 均可复现。固定版 #188 的不可执行模块另列。16 组实包基线中，英西两种作者语言下，中文客户端收到的现金转存提示仍是作者原文。实查同一经济脚本的找零转存也漏译，两个分支均先入账再发送单金额提示，合并验证。
>
> 仅处理两个已核对的导出函数。核验同包词典、消息前缀、实际转存分支、金额和语言来源，复用现有的格式化和通知机制。使用实际未放入的数额。独立检查缺行、同源原文、错误占位、同名声明与原文冲突。调用变化时保留原脚本。
>
> 仅中文回填中，缺少找零行可能导致两项相互占用。保护已确认的历史字段，保留未改动原文的默认排列。旧版导出的另一条提示原文不能作为译文显示。未修改现金面额、货币运算、领取、工作奖励、购买、回售或存档规则。
>
> 79 组世界，包含实际输出连续两轮回填、双语与仅中文互转、历史整包语言表、手改、缺行、冲突、禁用和拆行等。14 组直接取自修复前有错位的导出。核对生成标识与世界引用后比对 208,086 个文件指纹。Acorn 和 Node 复验 7,900 个生成脚本，逐项比对 790 份语言文件。72 组有目标变更，限于经济模块的两处消息、对应词典登记及语言行和自动提取区段。其他 7 组无差异。
>
> 632 组脚本回放，3,792 次现金转存、1,896 次找零转存，2,508 条使用对应译文。背包剩 0、1、2 格时发放 1,234，实际分别转存 1,234、234 和 34。手持 1,000 且余格满，支付 1，手中剩 500，转存找零 499。核对自动转存关闭、待领取和重复领取、零金额、部分工资、收入上限、买卖、存款、消息顺序及非目标客户端。银行、物品、记录、声音及非目标消息和主线一致。
>
> 另用 00388f73 中的原始中文语言表运行仓库银行转账专项，三轮各 100 个模块通过解析，单条西语收款缺译没有影响其他通知。旧版已删除的手改无法从缺行文件恢复。
>
> Node 回放使用游戏接口替身。未在 Minecraft 客户端验证通知排版、真实货币结算、多人及存档重载。
>
> Node 22.24.0 公开测试 1367 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `d3ef63804565aa4002f0da7e991744ef0c252c3b`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `0bf72c8fa51c9697982fca0b5942e914b483fc94`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `0bf72c8f` 相对 `d3ef6380` 的变更。逐项检查 7 份改动和 20 处页面版本引用，确认两处消息使用各自的转存余款，保留原始收支、转存条件和业务流程。另以独立语言解析、正反模块加载和可控背包容量复核 79 种输入、316 组配置，覆盖 10,112 次发放或扣现调用。对照 6,952 条提示，其中 3,636 条使用译文、3,228 条保留作者文字，已本地化整包 88 条保持原样。另有 1,264 次发送断线。检查大额 150,001、恰好装满、实际余款、语言读取异常、无效玩家、回退、写入及消息顺序。双缺行输入连续两轮均与主线一致。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50479349966) 已通过，候选树 `c8514c81c9e669c016cb7e0e083c0290bcfa06db` 与本地核验版本一致。

</details>

### B-M-410 Keep BTA6 kit and NPC menu labels aligned across language imports (408)

- [产品 PR #410](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/410) · Head `6de3958605f38d3d7a60b30d02b976933eb9cf2f` · 合并 `fb9b0e5c379340435ba15e5c53fb72a1980eda84`
- 直接修复 [#408](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/408)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#409](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/409)（已关闭）

> **复现与修复**
>
> 以 Sample 的 BTA6 2.7.0 双语世界 79ff4bcf… 导出，原世界 355c13aa… 只导入该中文稿，另用仅中文世界 00388f73… 对照。原主线把巴塞罗那显示为 AC 米兰，把医院前台显示为银行柜员，接待员显示为筹码兑换员。第二轮仍有错位。固定基线的登记同样错位，ball/items.js 另受 #188 影响，未将基线计为可运行。
>
> 根据球类、球队 ID、NPC 类型、商户和娱乐场所字段确认两套列表。双语稿会把 6 个位置共用到实体名称上，仅中文回填时也要保留这些位置。验证来源表、实体名称、脚本归属和列表后再匹配。可确认的单独手改优先保留。
>
> 保留原回退路径。没有改动全局匹配规则、运行时字典优先级或业务回调。公开回归使用独立构造的数据。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证与边界**
>
> 27 组真实世界及导入路径，另加 78 组基于实际导出的缺行、手改、来源冲突及重复导入等对照。105 组共比较 276,570 个文件，生成资源包的随机标识在验证引用后归一。27 组里仅 6 组有变化。脚本变化只在相关登记行，语言表差异只在两组脚本键。
>
> 840 组 Node 表单回放，核对 96,600 次球衣选择、4,200 次足球设置保存、33,600 次 NPC 点保存以及取消、权限、图标和选项顺序。选项 ID 和写入与原始脚本一致。
>
> 西语“Equipo”同名属于另一个已复现的问题，见 #409。旧 FULL 语言稿在输入时已有部分错译，例如 Receptionist=兑换荷官。本次不猜改旧稿正文，无法恢复此前已经丢失的手改。未运行 Minecraft 客户端。
>
> Node 22.24.0 公开测试 1372 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `9862362fdadef2b12fa71e7b45d88c3cfe2af8c5`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `6de3958605f38d3d7a60b30d02b976933eb9cf2f`
>
> **复核**
>
> **PASS**。复查 `6de39586` 相对 `9862362f` 的变更。仅在配对资源明确、BTA6 2.7.0 的指定脚本和字段满足约束时保留菜单编号。复查两种历史表、缺行、独立编辑、别名与原文冲突及连续导入。105 组共 276,570 个文件，未见无关键漂移。另从审核提交重新转换 5 组，13,170 个文件核对并统一随机标识后与送审版本一致。按实际静态依赖重建 99 个可达模块的顺序，正反回放 420 组中文界面，对照父提交及精简回放各 43,680 个标签，额外两处国家名来自未变的地图模块。球衣、图标、设置、NPC 点、取消、权限和实际写入与原业务一致。西语装备店同名在父版也存在，另由 #409 处理。FULL 中原有错译保持输入，实机 UNCOVERED。重新跑公开 1,372 项及全部分级验收通过。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50485854834) 已通过，候选树 `241287ff7f818d328d68458abfe9c6482b5d60a6` 与本地核验版本一致。

</details>

### B-M-411 Keep the BTA6 equipment shop separate from the Spanish team label (409)

- [产品 PR #411](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/411) · Head `938473fcb3cf8e949d86007d25cdafb73eefde29` · 合并 `29f848cbf996f64d9a6bd6e4de8aab935ddba521`
- 直接修复 [#409](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/409)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭）

> **复现与修复**
>
> BTA6 2.7.0 的西语 Team 和 Equipment 都写作 Equipo。按原包静态依赖加载时，足球词典先登记，导致 NPC 点的装备店被显示为球队。反向加载则正常。双语 79ff4bcf…、仅中文 00388f73… 及原始世界 355c13aa… 可复核。父版与更早主线结果一致。固定 8aa0324 有相同两份登记，另有 #188，未计为整包可运行。
>
> 只在启用运行时、商户表和 editMenu 选项来源可确认、局部登记明确时，为 equipment 这一行的西语按钮使用本文件分配的键。按钮仍只读取一次标题。
>
> 保持其他商户、非商户列表、英语分支、全局登记顺序、足球词典和业务数据。回归使用构造的菜单，已在未修复的父版重现同文误认。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证与边界**
>
> 27 组实际世界转换及回填路径，加 64 组基于真实稿件的单独手改、缺行和二次导入。91 组共核对 239,694 个文件，先核对随机包标识的引用关系再归一。89 组仅目标脚本的一个按钮表达式变化。关闭注入与旧 FULL 再导入无变化，全部 910 份语言表未变。
>
> 对照 1,456 组 Node 表单回放。作者语言为英或西语，客户端表为简中、美英、西班牙西语或墨西哥西语，正反两种登记顺序。310 处显示差异均在西语装备店，含简中 87 处。核对 40 个独立手改字段，检查 58,240 次 NPC 点保存、取消、权限、图标和其他选项。
>
> 缺少商户译文时保留该商户的源文。没有改写旧稿内既有的错误正文。实机及界面布局未验证。
>
> Node 22.24.0 公开测试 1376 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `fb9b0e5c379340435ba15e5c53fb72a1980eda84`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `938473fcb3cf8e949d86007d25cdafb73eefde29`
>
> **复核**
>
> **PASS**。复查 `938473fc` 相对 `fb9b0e5c` 的变更。复核站点和译名所有权，包括版本、路径、作者字段、商户编号、表单构造、选项绑定和注入开关。91 组、239,694 个文件，89 组仅对应一个按钮表达式改变，其余无差异，语言表与足球脚本逐字节不变。1,456 组表单回放和 40 项独立手改核对通过。按原始依赖和反序重建全部运行时登记，另对比 364 组中文界面、37,856 个标签，仅西语装备店 87 处按预期变化。未见新串译，选择、写入、权限和取消未变。从审核提交复跑 5 组含缺行、手改和关闭注入，核对随机标识后全部 13,170 个文件与候选相符。公开 1,376 项及各级验收通过。实机 UNCOVERED。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50486574724) 已通过，候选树 `d073480b01e4a83db9c7309286299d1cd20c4aa2` 与本地核验版本一致。

</details>

### B-M-415 Keep BTA6 bodyguard mission titles separate from mob names (412)

- [产品 PR #415](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/415) · Head `96bfc4145b6a82fafed9ea0f408441782b99cb62` · 合并 `b61ee7a5fe52a3a9a45175bfb4d9f659a779ecc4`
- 直接修复 [#412](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/412)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#413](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/413)（已关闭）、[#414](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/414)（已关闭）

> **复现与修复**
>
> BTA6 2.7.0 资源包的保镖角色和任务标题在两种语言里分别同文。双语世界 79ff4bcf… 直接导出时按钮用了实体名“保镖”，专门的“贴身保镖”失去归属。将导出的中文回填原始世界 355c13aa… 后，父版在任务列表及锁定预览中显示 Bodyguard 或 Guardaespaldas。仅中文世界 00388f73… 带有原来的独立标题。固定 8aa0324 的任务片段也可复现，另有 #188，未计为整包通过。
>
> 限定在已配对的世界脚本、可识别的作者词典和唯一任务列表调用。先核实 mis.protect.t、role.bodyguard、历史行及登记的来源，再决定是否单独保存任务名。
>
> 原编号仍可用时沿用原分配。需要分开时在分配完成后添加任务专用显示键，避免在分行导入时移动后面的字段。旧稿已没有独立译文时仅回用已确认的实体译文。原文占位和已被别的词条使用的旧编号不当作译文。
>
> 其他任务、角色和全局匹配逻辑保持原样。新增测试覆盖同名、两轮回填、分行后两种回填模式交替、两侧缺译、身份不符、原文占位和编号易主。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证与边界**
>
> 31 组实际世界输入与回填路径和 60 组从真实稿件派生的缺行、改名与连续回填，核对 239,694 个文件、9,100 份脚本及 910 份语言表。先验证随机包标识的引用关系再归一。变化限于 56 份 missions.js 和 136 份语言表中的两个任务专用键。原有键及其他文件不变。
>
> 1,456 组 Node 表单回放，作者英西两侧、简中、美英和两种西语客户端表、正常与反向登记顺序。逐项检查 30,576 次任务选择、金额、锁定预览，及 32,032 条当前任务提示。416 组标题有变化，均为 protect，其中简中 184 组。其他语言的变化集中在作者设置与资源语言交叉的同名场景及故意改错实体原文的对照组。另测 288 组无 locale 和 144 组无默认偏好。
>
> 旧文件已经删除的自定义文字无法复原。双语中同时删掉任务两侧和实体的全部中文时保持父版普通分配，可能显示实体英文。手机当前任务正文见 #413，单独给标题加颜色后丢失编辑见 #414。地图、生成实体与游戏界面未做 Minecraft 实机验证。
>
> Node 22.24.0 公开测试 1383 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `29f848cbf996f64d9a6bd6e4de8aab935ddba521`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `96bfc4145b6a82fafed9ea0f408441782b99cb62`
>
> **复核修订**
>
> 第一轮复核发现，双语分行导出后先只回填中文，再用新导出的双语文件回填，原编号已分给另一字段。旧候选会因它的原文不同，拒绝来源仍然一致的专用键，英语分支又只显示“保镖”。由同一份中间文件复现并修正。已有专用键时只校验它自己的原文，仍拒绝专用键本身的冲突。增加永久回归，并将两种切换顺序及各自的后续回填加入上面的 91 组。
>
> 上一轮候选 `c0f2bd004f26d4e50d65eff354513411898beb33`，以下一轮审核为准。
>
> **复核**
>
> **PASS**。复查 `96bfc414` 相对 `29f848cb` 的变更。第一次复核退回的分行后交替回填已用同一中间文件复验。重读了从父版至本次提交的完整改动，独立核对两个词典字段、任务 ID、实体资源、翻译来源、重复调用、回退路径和非任务使用者。91 组转换逐一核对 239,694 个文件及 9,100 份脚本指纹，359 份不同脚本重新解析。每组从入口可达的 99 个模块顺序均一致。另在 364 组中载入完整词典、任务与职业模块，核对 8,008 次接取和等量放弃、23,660 次取消、16,016 次写入和等量事件，结果与原逻辑一致。旧 FULL 的提示已带中文，显示另与父版对照。直接从本次审核提交重跑含两种切换顺序在内的 14 组，验证随机标识引用后 36,876 个文件与开发验收版本相符。公开 1,383 项及分级验收通过，19 项私人存档跳过。地图、实体生成和客户端界面均未实机验证。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50498103564) 已通过，候选树 `5fe86dd0cfce7925f3eb524946994d27a8b06247` 与本地核验版本一致。

</details>

### B-M-416 Translate the active mission line on the BTA6 phone (413)

- [产品 PR #416](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/416) · Head `4d3b6651955a882c9747ef30f7ef1b49f1fa7fa4` · 合并 `2753b8ed03bfcdfe6e34a6c52a184049405de49b`
- 直接修复 [#413](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/413)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#412](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/412)（已关闭）、[#414](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/414)（已关闭）

> **复现与范围**
>
> 在 BTA6 2.7.0 双语世界 79ff4bcf… 和仅中文世界 00388f73… 上，任务列表中的标题已经显示为中文，回到手机分类页后，正在进行的任务却显示 Active: Taxi Ride 或 Activa: Viaje en taxi。作者词典的 mis.current 在整句查词前已经替换了任务名。固定 8aa0324 相关表单片段和本次父版均可复现。固定版另有 #188，未计为整包可运行。
>
> 限定在能确认的 2.7.0 配对包内。核对原词典字段、脚本登记、唯一表单调用和语言文件来源。只在对应侧有有效译文时单独生成单槽显示键。保留原有编号与 {0} 写法，显示副本用 %1$s。
>
> 任务名作为独立参数，沿用列表按钮的标题，包括 #412 的保镖专用名。读一次任务 ID。没有接取任务、未知旧任务、缺行、重复键或模板不合格时，沿用原有路径。未调整任务状态、事件、选项和全局查词顺序。
>
> 单独测试模板手改、颜色、百分号和字面 $1，分别模拟英文、西语缺译、冲突来源、旧编号已被另一字段复用、禁用注入及不同版本。另一个旧问题 #414 会让加颜色的标题事先丢失，本项沿用转换后列表实际取得的中文名称。
>
> 复查旧稿时发现，若任务名需从共用角色名回退，作者语言和设备语言交叉时会出现 “Active: Guardaespaldas”。仅在 #412 证实共用回退时，为正在进行的任务保留一份对应作者语言的标题，简中取同一角色名。列表、实体和其他场景仍用原先的键。11 组旧稿中的 54 次混排已复测，修订后均与父版整句一致。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **验证与边界**
>
> 31 组真实世界和回填路径，加 72 组真实稿件的手改、单侧缺失、错位、重复槽位或其他输入，共 103 组。原始世界 355c13aa… 使用未转换脚本和实际导出文件。逐份核对 271,302 个文件，先验证世界与资源包的随机标识引用，再归一。74 组仅任务菜单正文和对应的显示键有变化。保留父版原有语言行、其他脚本和业务逻辑。
>
> 1,648 组表单回放，含两侧作者语言、4 种客户端表和正反两种登记顺序，检查 36,256 次当前任务提示。5,896 次显示变化均在简中表。核对 1,320 次有效模板手改，以及 34,608 次任务选择、对应金额和锁定提示。实际任务集合共 22 个，含 21 个手机任务和保安值班。
>
> 另用 30 组世界检查 480 种无客户端语言和 240 种无玩家偏好配置，核对 46,080 个显示项。旧 FULL 作为已转换输入另测，原有文字与父版一致。一次回放在本机超时，单独重跑和整组 31 份重跑结果一致。转换后跨日更新了版本日期，已核对源码、测试及依赖文件一致。地图及游戏界面未做 Minecraft 实机验证。
>
> Node 22.24.0 公开测试 1390 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `b61ee7a5fe52a3a9a45175bfb4d9f659a779ecc4`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `4d3b6651955a882c9747ef30f7ef1b49f1fa7fa4`
>
> **复核**
>
> **PASS**。复查 `4d3b6651` 相对 `b61ee7a5` 的变更。逐行复查原始词典、调用位置、标题查词、单槽和缺行处理，核对多资源包、不匹配的菜单、非默认提取字段、无效二次回填和旧任务。独立检查 11 组历史稿的 54 次英西交叉显示，正文与父版使用相同的作者语言。复核 103 组产物共 271,302 个文件及 10,300 份脚本指纹，重新解析 372 份不同脚本，99 个可达模块加载顺序相同。412 组完整词典、职业与任务模块回放对照原始业务，核对 9,064 次接取及等量放弃、26,780 次取消、18,128 次存档写入和等量事件。另查 11,330 次双人交替切换和 2,266 次失效任务回退。直接在本次审核提交重跑 24 组，核对生成标识的引用并统一标识后，63,216 个文件与验收版一致。公开 1,390 项及分级验收通过，19 项因缺少私人存档跳过。以上为 Node 复核，客户端界面和实际世界运行仍未验证。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50515815311) 已通过，候选树 `dd10169eceeb175b0c6917c42b4089c1ed460e18` 与本地核验版本一致。

</details>

### B-M-417 Preserve edited colors and numbers in BTA6 mission titles (414)

- [产品 PR #417](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/417) · Head `9b86c7bcc3e294c9b4dad2bbd0edfd04a59bf6f9` · 合并 `9f2f2b822113015e81cef55ebc4357edf2801d25`
- 直接修复 [#414](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/414)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#412](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/412)（已关闭）

> **原因和范围**
>
> BTA6 2.7.0 的手机任务按钮和当前任务正文都从 `mis.` 加任务编号与 `.t` 取标题。给旧中文稿的出租车任务名加 §a，单独将中文回填到原世界，会让有效的旧名被清除。改另一语言同样可复现，批量添加编号还可能让相邻标题与说明互换。已有问题见 #414，固定 8aa0324 的同一模块、修复前的 29f848c 与本次父版均作了对照，固定版另有 #188。
>
> 只处理可核实脚本和资源配对、有对应手机菜单的 2.7.0 世界。按语言分别核对各自的词典字段和原文，覆盖 21 个标题的 42 个已有位置。原本共用角色名的保镖任务继续用 #412 的路径。没有改变全局颜色判断、匹配顺序、业务脚本或词典调用。
>
> 只在未附该行英文原文时，为有颜色或编号的中文标题保留已经核对的归属。排除重复、冲突、换行、错误插槽和无中文的行。用另一个资源包、非默认提取、不同版本、无运行时和无关菜单作反向对照。
>
> 旧版批量错位后，保镖的位置可能恰好是英西两侧的“全城缉捕”原名。仅在确认两侧原文、独立的“全城缉捕”标题都存在、没有独立保镖名、角色资源也可验证时，允许共用同一角色名。保留已有独立手改。旧稿已经丢失的文本无法凭空还原。
>
> **实际输入与复核材料**
>
> BTA6 2.7.0，原世界 355c13aa…、双语 79ff4bcf…、仅中文 00388f73…、已转换 FULL 9e9f09b1…及实际导出的历史文件。31 组普通路径和 100 组编辑、缺行、跨模式及连续再导入。核对 345,054 个文件和 13,100 次脚本解析。58 组相对父版有预期变化，73 组一致。31 组普通路径都未改变。另备 24 组保留其余手改、只撤掉目标标题编辑的对照。核对每个改名与对照的差异范围、语言行顺序及标识引用。
>
> 实际导入覆盖 1,232 条有效标题手改，均匹配原任务。2,096 组配置比较作者语言、4 种客户端表、正反两种登记顺序。核对 44,016 次任务选择与金额、44,016 次锁定按钮和 46,112 次当前任务，含 2,464 次定制标题出现在当前提示。未设置客户端语言或玩家偏好另测 30 组，核对 46,080 个显示项。
>
> 另把旧版错位稿交给新版本，确认 42 个编号标题、保镖的 32 次普通和锁定显示及 16 次当前任务提示。有 3 份旧稿在导入前就缺少手改内容，结果与父版一致。
>
> 与父版对照有 1,396 处简中显示变化，另有 6 处是编号稿第二轮回填时，“保镖”按钮恢复客户端设备语言。与不加编号的相同稿件一致，其他选项和当前任务的非中文正文不变。
>
> 使用网页端的 ZipFS、世界转换和导出流程重建 6 份世界包，读回并核对校验码、15,804 个文件及 36 份翻译资料。对照及回放在 Node 完成，未进行 Minecraft 实机验证。
>
> Node 22.24.0 公开测试 1395 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `2753b8ed03bfcdfe6e34a6c52a184049405de49b`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `9b86c7bcc3e294c9b4dad2bbd0edfd04a59bf6f9`

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **复核**
>
> **PASS**。复查 `9b86c7bc` 相对 `2753b8ed` 的变更。核对 42 个字段和原文的归属、手改证明、重复键、跨资源包、防止误取同名任务的条件。检查脚本选择与数据，未改动全局匹配。按原世界词典字段、9 份语言表和 8 份脚本登记对照，378 处历史归属与 336 处登记均相符。独立构造 126 次来源变化、重复键或插槽错误，只排除对应条目。另在审核提交上重新导入 4 份已错位或丢失手改的旧稿，核对 10,536 个文件。编号稿的 42 处标题和 32 个保镖按钮符合预期，其余 3 组与父版一致，无法从已删行推断旧译。复核 131 组产物共 345,054 个文件及 13,100 份脚本指纹，重新解析 371 份不同脚本，99 个可达模块加载顺序相同。524 组完整词典、职业与任务模块回放对照原始业务，核对 11,528 次接取及等量放弃、34,060 次取消、23,056 次存档写入和等量事件。另查 14,410 次双人交替切换和 2,882 次失效任务回退。直接在本次审核提交重跑 25 组，核对生成标识的引用并统一标识后，65,850 个文件与验收版一致。公开 1,395 项及分级验收通过，19 项因缺少私人存档跳过。以上为 Node 复核，客户端界面和实际世界运行仍未验证。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50517784788) 已通过，候选树 `f790293a8d6bda35039fc294f035c18c4652d73a` 与本地核验版本一致。

</details>

### B-M-420 Keep manifest rows aligned in multilingual CSV exports (418)

- [产品 PR #420](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/420) · Head `dfff709c8d05234089fc3d3eb776e606cea21800` · 合并 `951bbe6fc9faaa1aeddcdad52e893e7baab03081`
- 直接修复 [#418](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/418)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#419](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/419)（已关闭）

> **复现与修复**
>
> 固定基线 `8aa0324`、开发前主线和候选分别读取同一份 BTA6 双语世界 79ff4bcf… 的 packs_strings.csv。三者表头依次为 6、7、7 列，四条包信息记录的实际宽度依次为 4、4、7。固定版已有 #188 的 ball/items.js 语法错误，只对照其导出表。最小附加包在固定和主线均复现。两项原来失败的多语场景已通过，原有两项四列对照也通过。
>
> 仅在生成 manifest 记录时，按当前已有语言列数追加空值。保留包名、简介和文件归属，不查询其他包的同名键。未改提取、语言文件、脚本或存档写入。增加附加包和世界内嵌包回归，包含逗号、双引号、换行、颜色、三种已有语言和无额外列的情况。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实输入与边界**
>
> 31 个本地归档按原始 SHA-256 核对。BTA6 2.7.0 的 4 份输入覆盖 131 轮完整转换，含原始、历史双语、单语、多轮手改、拆行、关闭运行时及已转换 FULL。524 份 CSV 中有 520 条清单记录补齐空列。其余 27 个独立归档按网页的世界识别条件分流，有 9 份共补齐 48 条。没有数据库的漂泊世界使用现有包入口，下载后缀另见 #419。
>
> 独立 CSV 解析逐条比对 597 份表格的 564,862 行数据。按原记录尾部应补的空列复原预期文件，保留 BOM、引号、行尾和所有原值，逐字节一致。四列对照、其他工作表和源语言资料不变。
>
> 比对 422,605 个游戏文件，原始差异 273 项，核对新建资源包标识、引用和版本后无其他变化。脚本解析检查共 14,840 次，空岛生存原包 structure_spawns.js 在两边仍相同报错，已证明原文件字节未变。没有新增解析错误。商业样本仅本地运行，Minecraft 实机未覆盖。
>
> Node 22.24.0 公开测试 1399 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `9f2f2b822113015e81cef55ebc4357edf2801d25`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `dfff709c8d05234089fc3d3eb776e606cea21800`
>
> **复核**
>
> **PASS**。复查 `dfff709c` 相对 `9f2f2b82` 的变更。生产改动只在包清单 CSV 行末按表头补空值，没有读写译文映射。逐项审查普通附加包与已登记的内嵌包、无语言列、原文带引号与换行的回归。用仓库解析器独立重读 296 份 strings.csv 与 packs_strings.csv，核对 550,243 行数据，覆盖 4 至 13 列中的 7 种表头宽度。629 个包信息行共补 1,708 个空白单元格，原四列和其他记录一致。在实际审核提交上再跑 12 组 BTA6 和 6 个其他样本，核对 42,626 个游戏文件及 94 份翻译资料。校验生成标识及引用后与开发产物一致。1,313 个脚本通过解析，63 份 CSV 的 52,173 行数据均与各自表头等宽。以上为 Node 和本地文件核对，未在 Minecraft 实机验证。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50583254224) 已通过，候选树 `dc418d66da5bbf897266549395f1f7e47e4fa828` 与本地核验版本一致。

</details>

### B-M-421 Keep the template extension for pack-only world templates (419)

- [产品 PR #421](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/421) · Head `3cfece2519a964ed181c3c9b5d7c3096b020f468` · 合并 `e4f7958cfde656c0da09c0e5c236883f309f0a0e`
- 直接修复 [#419](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/419)（已关闭）

> **用户看到的变化**
>
> 漂泊世界（8d94bd87…）是带 level.dat、模板清单及内嵌包的 .mctemplate，原件无 db 文件。固定基线 `8aa0324` 与 237 主线均会切换到附加包模式，下载变成 .mcaddon。现保留世界模式和 .mctemplate 后缀，并在处理与手工编辑日志中说明适用范围。
>
> 只在 .mctemplate、唯一 level.dat、同目录 world_template 清单、没有数据库文件时使用这条路径。包转换与编辑仍使用原有机制，不创建数据库。已有数据库的世界仍走原来的世界入口。没有改动提取、语言键、回填或存档写入。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **真实样本和对照**
>
> 本地 Node 调用网页的 processFile、ZipFS、文件下载和编辑重打包逻辑，界面元素使用测试替身。漂泊世界从两种模式进入，均输出模板，原始 3,759 个文件没有丢失。生成的 3,762 个文件和 3 份翻译资料都与主线的对应内容逐字节相同。根清单、level.dat、levelname.txt 和两份登记文件与原件一致。
>
> 从两个入口分别编辑名称两次、恢复原文、再下载，8 次都保留模板后缀，脚本通过解析。核对相应脚本与开发前主线写入结果一致。修复前后分别验证音乐播放器、单行为包补建资源包、石界模板、八号出口和 BTA6 双语世界的下载类型、入口和 24 份工作表资料。
>
> 公开回归走选文件、转换、点击下载和解压检查。另用拖放与选择文件共测 18 种组合，覆盖同层与错层、外层目录、非模板、缺少 CURRENT 的残余数据库、错误清单、连续切换与两条日志的 6 种界面语言。商业样本、派生档和完整提取内容均保留在本地。未在 Minecraft 实机导入。
>
> Node 22.24.0 公开测试 1402 过、0 败，私人存档跳过 19 项。分级检查 15 项，强制 9、兼容 6 和探索 3 项全过。工作区及暂存差异检查均通过。
>
> 开发前主线 `951bbe6fc9faaa1aeddcdad52e893e7baab03081`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `3cfece2519a964ed181c3c9b5d7c3096b020f468`
>
> **复核**
>
> **PASS**。复查 `3cfece25` 相对 `951bbe6f` 的变更。已检查 level.dat 和模板清单是否同层、非空数据库保护、模式切换、缓存清理、编辑与再次打包、各语言日志和下载后缀。原有完整存档的世界编辑分支和普通附加包的后缀选择保持不变。用实际审核提交运行页面代码，真实模板分别从附加包和世界模式进入，生成的 3,762 个文件、3 份翻译资料与开发前一致。两个入口各编辑两次名称再撤销和重复下载，8 次后缀、脚本内容及压缩包校验均符合预期。另核对 5 份真实对照的入口、文件类型和 24 份翻译资料。独立走 18 组路径，其中 4 组识别、14 组保持原路，36 次下载可解压。六种日志语言均保留格式与数量。用选文件和拖放依次交替导入两种合成包，另用 Python 读取 8 份压缩包，验证原始世界数据及 7 列多语言 CSV，重复转换内容一致。测试为 Node 和本地解压，客户端导入未覆盖。 既有测试未削弱，版本和页面缓存引用一致，未发现新增阻断。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50583906056) 已通过，候选树 `1ca3cf3271b4ed7bef5efeacfab24b221697176f` 与本地核验版本一致。

</details>

### B-M-423 Localize the BTA6 ball selection prompt at the action bar (422)

- [产品 PR #423](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/423) · Head `48032e7b60f241ba26f7bb84a5d013090fdb35b3` · 合并 `68e33a474550ebd069abed8064a518fa03b7807c`
- 直接修复 [#422](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/422)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#408](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/408)（已关闭）

> **修复范围**
>
> BTA6 2.7.0 潜行使用足球背包时，原脚本先把球名填入 `f_ball_sel`，最终动作栏拿到完整句，无法直接命中带插槽的提示。本次在确认双语词典、背包分支、玩家状态和显示路径后复用原有提示键。球名按类型和菜单实际登记的语言键解析，兼容 #408 的实体名和独立手改名。
>
> 游戏仍用原字符串保存提示和比较 HUD。显示时才组合提示和球名，保留同时显示的通知、任务和战斗消息。旧 API 没有客户端语言时，按作者语言选回退键。自动回退键不加入待译清单，手写同名键保留。仅中文历史改色或挪动插槽时，依据已验证的词典字段保留原键。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 新增 `test/issue-422.js`。同一小测试在固定基线、开发前主线均复现完整英文句，候选通过。固定基线完整 BTA6 仍有 #188，`ball/items.js` 944:85 解析失败，该模块未计运行通过。
>
> Node 22.24.0 公开回归 1,407 通过、0 失败，19 项无私人存档跳过。分级自检 15 项，验收 9 / 6 / 3 均通过。差异检查通过。
>
> [Sample](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 原包 355c13aa…、双语 79ff4bcf…、仅中文 00388f73…及两轮导出语言文件按原字节回填。另验拆行、关闭运行时、旧版 FULL、跨模式、删行、手改、重复行和占用键。共 57 组对照，候选每组 2,634 个文件、100 个脚本，全部按模块重新解析。
>
> 从真实背包入口触发，13,680 次切球、27,360 次动作栏显示，11,440 次命中译文，15,920 次按预期保留原文。索引、冷却、音效、过期和同文普通消息通过对照。另验 360 次组合 HUD 显示与 24 次加入球队消息。
>
> 按文件核对了语言键归属、非目标行顺序、翻译表和生成脚本。仅中文手改稿可恢复原先漂到新键的目标提示。重新生成的资源包 UUID 与世界引用成对核实。
>
> 以上为本地转换和 Node 回放。Minecraft 实机渲染未覆盖。版本 `2026.12.20-239`。
>
> 开发前主线 `e4f7958cfde656c0da09c0e5c236883f309f0a0e`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `48032e7b60f241ba26f7bb84a5d013090fdb35b3`
>
> **复核**
>
> **PASS**。以只读方式重新取回 `48032e7b`，核对父提交 `e4f7958c`、完整差异和 219 个文件。背包、提示词典、球名登记与最终动作栏一致，保存的字符串、冷却和有效期保留。57 组重新转换、解析和执行的结果与开发记录逐组一致。对照中只允许该提示的既有键、手写别名及显示适配发生相应变化，额外核实了新增资源包标识及其引用。另用网页打包流程导出七组世界和翻译表，逐包检查 CRC、100 个脚本及 6 份翻译资料。反转模块加载顺序，模拟两人轮流换球再放球，120 次球种、落点、音效和状态一致。256 次其他消息、360 次组合 HUD 显示和 24 次球队聊天核对通过。三套回归均通过，既有测试未削弱。实机显示未覆盖，固定基线 #188 仍单列。未发现新增阻断项。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50639332853) 已通过，候选树 `da7942bae2641c2e5c886638ba406517d9e21b5c` 与本地核验版本一致。

</details>

### B-M-425 Keep BTA language section spacing stable on re-import (424)

- [产品 PR #425](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/425) · Head `16e3cfc9139b5fb21a5c9ed9e3e0bf706ffcb5cb` · 合并 `cd0ed0af21fc1804f8055e72953dbc3fdaca4704`
- 直接修复 [#424](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/424)（已关闭） · 历史基线问题 [#188](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/188)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **范围**
>
> 仅收回 BTA6 自动段落在上次写入时带来的一个空行。识别条件为完整标题、紧随其后的受管别名、标题前的一行纯空行。常规旧键清理可能先移除别名，故按出现次序在原输入中确认归属。士兵表单、战斗 HUD、欢迎动画、入队提示、选球和解说回退共用这一步。既有手写空白、注释、空格和制表符、手写同名键、旧版积攒的空行不做全局整理。键名、路由、译文和脚本生成逻辑不变。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 238、239 两个版本均能复现。加入球队、地图欢迎、士兵表单三组新增断言套在这两版上均失败，候选均通过。固定基线缺少完整能力，#188 的既有脚本解析问题另计，不将其列为通过。
>
> BTA6 原世界脚本与双语、仅中文历史稿各走 6 轮。239 两组中文空行均为 9、15、21、27、33、39，候选每轮均为 9。继承已有 21 个空行的文件再做 3 轮，仍为 21。
>
> 共 57 组真实世界转换和对照，含原包、历史文件、连续原字节回填、手写注释、CRLF、手写别名、重复标题、缺译和运行时开关。对照每组 2,634 个文件、100 个 JS 模块和 6 份翻译包文件。只允许已校验引用的随机包标识及目标空行变化。逐组检查 4 份目标语言文件，共 228 份的 1,125,310 个非空行逐字节一致。总计少了 1,397 个空行，没有往任何位置新增空行。
>
> 分类自检 15 项，分级验收 9 / 6 / 3。公开 1,411 通过、0 失败，私人档案跳过 19。另核对 9 个真实包的默认和完整模式、选球 HUD 以及商店和送货箱的 Node 回放。Minecraft 客户端未测。
>
> 关闭运行时适配时，旧版及候选的部分历史键均会重新分配，需在 #205 的上下文另查。本次关闭适配的对照输出与 239 一致，未将该现象计作已解决。
>
> 开发前主线 `68e33a474550ebd069abed8064a518fa03b7807c`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `16e3cfc9139b5fb21a5c9ed9e3e0bf706ffcb5cb`
>
> **复核**
>
> **PASS**。重新取回远端候选，核对完整差异与 219 个受控文件，逐个复查 6 类自动段落的调用点、旧键清理顺序和已有断言。未改动键的生成、路由或脚本，未删减旧测试。公开 1,411 通过、0 失败、19 项缺少私人存档跳过。分类 15 项与分级 9 / 6 / 3 通过。独立重跑 57 组真实世界输入并与 239 对照，核对 150,138 个文件、5,700 个 JS 模块、342 份翻译资料。两类历史稿各 6 轮的中文空行均为 9，旧稿的 21 行保留。228 份语言文件的 1,125,310 个非空行与同轮对照完全一致，保留 535 处用户注释样例。经网页打包路径重建并解压 23 组，对照资源引用、CRC、文件字节与翻译表。另跑 9 个对照包、161 项格式检查、576 条入队消息、5,760 次模拟切球投递、24 组商店及送货箱回放。未覆盖 Minecraft 客户端。关闭运行时适配的另 16 组对照与 239 的文件一致（仅生成包 UUID 不同）。多行源文旧键回退在固定版及 239 已复现，未被这次补丁引入或扩大，将另案处理。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50649076853) 已通过，候选树 `d5136bee69cce5a794641489ad9ed532a714035c` 与本地核验版本一致。

</details>

### B-M-427 Preserve BTA bilingual paragraphs without runtime injection (426)

- [产品 PR #427](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/427) · Head `c7b4cc3923f38b77bdd02efbef07fb4e0f38ec59` · 合并 `0e814b779c8357622c6a36da37e68175ad4c37dd`
- 直接修复 [#426](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/426)（已关闭） · 关联追踪 [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205)（OPEN）

> **复现和原因**
>
> BTA6 2.7.0 双语旧稿，处理脚本、默认不拆行，关闭运行时翻译。用原始脚本回填语言文件，再原样回填。在 239、240 和固定对照 8aa0324 的同一份输入中都能复现 36 条已译段落回退，脚本仍可解析。普通脚本提取拿真实换行查找语言文件里的转义换行，整体对齐后甚至可能让西语段落借用英语的旧键。关联 #205，此处只处理有明确证据的关闭注入路径。
>
> **变更**
>
> 在预演中复用 BTA 词典的版本、依赖、字段、原文唯一性、分页、占位符、重复键及跨包守卫。缺译与显式空译保留源文归属，不生成运行时别名。
>
> 保持普通序列对齐完成后再纠正已确认的多行行号，保留原本会占用的空号，避免后续新增单行整体挪动。旧键已引用、被占用、手写、原文不确定或属于别的文件时不强绑。
>
> 版本 2026.12.21-241。新增 22 项无素材回归，原有断言保留。未修改词库原文、运行时脚本或样本。

<details>
<summary>验证、复核与边界（REPORTED）</summary>

> **开发验证**
>
> 240 上专项先失败。候选公开测试 1,433 通过、0 失败、19 项私人存档跳过。分级自检 15/15，验收 9+6+3。九组原有世界对照摘要一致。
>
> 57 组世界对照，每组检查 2,634 个文件、100 个脚本和 6 个翻译文件。关闭注入 43 组，开启 14 组。先开启再关闭的四轮双语稿中，旧版保留原键、原文与译文的段落数为 57 / 21 / 16 / 16，直接关闭为 37 / 21 / 21 / 17。候选两路每轮都是 57 / 57。57 条中 40 条来自 BTA 词典，17 条是相邻球类词典的回归对照。
>
> 35 组双语及编辑稿共核实 1,987 个可确认的语言与表格位置。另 8 个归属存疑的位置逐项与 240 比对保留原行为。14 组开启、8 组仅中文关闭和 1 组切换首轮除生成标识外与 240 完全一致。
>
> 12 组脚本差异均仅涉及赌场语言选择表单正文恢复原键。新旧脚本在 Node 模拟接口中回放 1,032 次，选择、取消、保存和提示调用一致，中文恢复。未注入 BTA 原词典共比对 73,530 次英西语求值。未运行 Minecraft 客户端，未上传样本。
>
> 开发前主线 `cd0ed0af21fc1804f8055e72953dbc3fdaca4704`
>
> 固定对照 `8aa0324d63b4f747d08d00510a66d74deec51ed3`
>
> 候选 `c7b4cc3923f38b77bdd02efbef07fb4e0f38ec59`
>
> **复核**
>
> **PASS**。以 GitHub 的实际 Head 为准，逐文件复核 7 项差异、20 个页面版本标记及完整 219 文件树。仅在关闭注入的预演中额外收集可确认的多行旧键。字段、脚本路径、原文唯一性、分行、参数、跨包和重复键限制保留。恢复发生在序列对齐之后，后续单行新增键号不因恢复而前移。原有测试未删减。公开 1,433 通过、0 失败、19 项私人存档跳过。分级自检 15/15，验收 9+6+3。
>
> 从远端树重做 57 组世界，每组核对 2,634 个文件、100 个脚本和 6 份翻译资料。35 组关闭注入的双语及手改稿共 1,987 个可确认位置，四份语言表、CSV 原文和来源、源语言表均通过。另 8 个不明确位置保持前版行为。先开启再关闭、直接关闭两路连续四轮都保留 57 条。14 组开启、8 组仅中文关闭和 1 组双语切换首轮共 23 组除新建包的标识外与主线一致。独立组合 192 轮的 768 项归属检查及 10 组排除对照通过。
>
> 网页 ZipFS 实际压缩、解压验证 31 组（关闭注入 24、开启 7），CRC、脚本、资源引用及翻译表均通过。12 组赌场脚本只恢复语言选择正文引用，1,032 次表单回放覆盖确认、取消、无结果和语言保存。关闭注入的两份实际词典都与原包字节相同。473 个模拟玩家含无 locale、默认英西语和交叉语言。另查 2,880 次动作栏投递、9 组样本和 8 个模板或附加包导出文件。未见新增阻断。该结论限于现有双语原文能确定归属的多行文本，无法重建早期已删内容。历史整包及 Minecraft 实机仍未覆盖。
>
> [GitHub Tests](https://github.com/zanesu154-rgb/tianji-turn-addon/actions/runs/50655034264) 已通过，候选树 `b1df3c0d79531249822d94516294c14477b4e9c8` 与本地核验版本一致。

</details>
