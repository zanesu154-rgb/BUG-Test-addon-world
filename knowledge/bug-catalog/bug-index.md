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
