# 历史 Bug 总表

每条都分开写：当时发生了什么、样包、修过没有、用户有没有验证、当前源码里有没有对应实现。

「当前源码」指整理时看到的 `tianji-turn-addon`，约在 `f2c3165`（合并 PR #144 之后）的本地树。那次只读对照，没有改产品代码。现有测试指 `test/run-tests.js` 里已经存在的断言，不是这次新写的。

## 误提取

### B-FP-01 方块命令被当成文本

- 现象：`fill`、`setblock` 里的方块状态被提出来。
- 材料：用户消息 15 粘贴了体内世界的命令，不是完整附加包。消息 16 第 8352 行是助手在确认这个判断：`fill`、`setblock` 不该登记成文本。`historical_assistant_claim`。用户原话在消息 15，没有把「判断对了」写成用户的句子。
- 否决：一开始按关键词硬过滤，消息 138 第 62644 行改口为尽量按命令结构判断。
- 当前：`src/commands.js` 的 `looksLikeCommand` 仍在。`confirmed_in_current_source`。测试里有 `event entity` 一类断言，见 `knowledge/regression/history-to-tests.md`。

### B-FP-02 `event entity` 被提取

- 现象：基岩版重塑转换结果里有 `event entity @s`。
- 材料：消息 86 用户粘贴该句，第 38956 行附近。包是消息 80 上传的基岩版重塑。`confirmed_by_user`。
- 修复：消息 87 第 39021 行起补子命令表，PR #31。助手说重新转换后没有命令字符串。`historical_assistant_claim`，用户没有在下一条里复述游戏内结果。
- 当前：`SUBCOMMANDS` 仍在 `src/commands.js`。测试约第 537–538 行。`confirmed_in_current_source`。

### B-FP-03 槽位名和函数名

- 现象：`Mainhand` 以及函数名被当成句子。
- 材料：消息 222，范例地图。`confirmed_by_user`。
- 修复：消息 223 第 124651 行，PR #88，把 `getEquipmentSlot` 算进技术调用。
- 失败：消息 294 第 175698 行，基岩版重塑上第一版「短变量名」规则误伤了 4 条正常文字，随后收紧为变量名至少 4 个字符且只声明一次。`historical_assistant_claim`。
- 当前：`src/script.js` 约第 2455–2462 行仍是收紧后的规则。测试里没有名为 Mainhand 的断言。`confirmed_in_current_source`。

### B-FP-04 管道数据和 Molang

- 现象：五号化合物一次提出 2288 条不该翻的内容。
- 材料：消息 267 上传 `5号化合物模组.mcaddon`。消息 268 第 154557 行助手报这个数字，PR #105。数字是 `historical_assistant_claim`。消息 392 第 223517 行用户把「正则和判断式」归到这个包。`confirmed_by_user`。
- 当前：`src/util.js` 约第 96–102 行跳过管道分隔数据。测试约第 1825–1835 行。`confirmed_in_current_source`。用户没有在档案里写「游戏里已经正常」。

### B-FP-05 函数声明被当成字符串

- 现象：`script.flamethrower.str=function flamethrower`。
- 材料：消息 293 第 175630 行出现 `function flamethrower`，第 175641 行文件名是 `flamethrower.js`。包名用户在消息 392 第 223527 行说不记得。`unresolved` 对包名，`confirmed_by_user` 对现象。
- 修复：消息 294，PR #114。
- 当前：没有名为 flamethrower 的测试。见 `knowledge/regression/history-to-tests.md`。

### B-FP-06 `%%` 被转义两次

- 现象：百分号在 lang 里变成过多的百分号。
- 材料：消息 179 起，消息 180 第 93044 行助手承认「之前工具确实处理错了」，PR #71。上下文是 RPG 相关条目。`historical_assistant_claim` 对包的范围。
- 当前：`fixMixedPlaceholders`、`pctArgs`、`pctPlain` 在 `src/util.js` 约第 243–271 行。`confirmed_in_current_source`。

## 漏提取

### B-MISS-01 脚本选择器漏掉传送石帮助

- 现象：`waystone` 帮助文本没进 lang，缩进被吃掉。
- 材料：消息 58 第 26974 行 `Dlcraft_translation.zip`。
- 修复：消息 59 第 27166 行，PR #21。同一条消息里助手对较新的 `setLore` API 表示不确定，这项保持 `unresolved`。
- 当前：测试约第 171 行覆盖去缩进。`confirmed_in_current_source`。

### B-MISS-02 三元、拼接和 `or` 列表

- 现象：技能树里职业名、`Tanker or Demolitionist` 仍是英文。
- 材料：消息 88、90 的 YTAUN。用户用截图指出仍是英文。`confirmed_by_user`。
- 过程：消息 89 第 39778、39798 行助手先说职业名是只读、不是漏翻。消息 95 承认 `or` 连接当时说做不到，随后 PR #35 又说修好了。被否决的是「一律当只读」。
- 当前：`knowledge/current-spec/README.md` 明确把 `or` 列表排除在已复核范围外。不要把 PR #35 的声明当成当前行为。

### B-MISS-03 自定义 UI 表达式

- 现象：`$text` 整包规则太粗，漏掉或误伤界面文字。
- 材料：消息 72 的 JSON，消息 76 第 33430 行 `_déesse_common.json`，消息 78 的 mcpack。
- 推测：消息 75 第 33372 行助手标明原因是推测。
- 修复：消息 79 第 33772 行说规则太粗。第 33786 行改成「按模板分别判断」，并说多提取的 75 条只在工具里核对过。第 33797 行请用户进游戏看。
- 验证：消息 80 第 35033 行用户说「这个问题解决了，显示正常」。`confirmed_by_user`。
- 当前：`src/json.js` 约第 391–393、465、589 行按模板检查。没有名为 Déesse 的测试。`confirmed_in_current_source`。

### B-MISS-04 战利品表成书

- 现象：`set_book_contents` 的书页没提取。
- 材料：消息 232 用户贴出战利品表。消息 281 才上传遗落之旅。消息 392 第 223526 行把书页归到遗落之旅。`confirmed_by_user` 对归类；消息 232 的片段和消息 281 的包是否同一份，档案没有文件级对照。
- 修复：消息 233 第 129989 行，PR #92。
- 当前：测试约第 1326 行有成书相关断言，不是这条战利品表原文。

### B-MISS-05 只有标点，以及下划线显示名

- 现象：单独问号不提取；`Spawnpoint_Save` 这类动作栏不提取。
- 材料：消息 336、338。用户消息 392 第 223518 行归到 Night of restlessness。原始两条消息没有写出这个地图名。样包同一性 `unresolved`，现象 `confirmed_by_user`。
- 修复：消息 337 PR #129，消息 339 PR #130。
- 当前：没有按这个地图名写的测试。

### B-MISS-06 ASCII 图形 HUD

- 现象：纯 ASCII 的界面文字提不出来。
- 材料：消息 139 第 62773 行用户点名 PalCraft 的 `animation-data`。消息 145 说有文字提取了但没映射上。消息 146 第 69950–69951 行助手引用 `Palbox`、`FIND A WILD PAL`，并说这种 HUD 会截成 ASCII，提取了也用不上。消息 147 的文件名是 `scripts.zip`。消息 148 第 70767–70777 行 PR #57：认出来之后不再提取，改列进无法本地化。
- 归类：消息 392 第 223520 行用户写「ASCII不能被提取的是帕鲁工艺」。这和消息 148 的结果一致，和消息 146「提取了也用不上」不是同一句话。文件名没有写成帕鲁工艺。`confirmed_by_user` 只覆盖消息 392 的归类。

## JSON UI 与脚本命令

### B-UI-01 整段 UI 被替换后界面坏掉

- 现象：项目初期，JSON UI 的 rawtext 被整段换成翻译键，界面异常。
- 材料：消息 1 的工具源码包，不是外部样包。消息 2 第 388–404 行是助手的设计说明，其中第 404 行曾说 Boss 不支持翻译，后来被用户测试推翻，见 B-BOSS-01。
- 当前：`src/json.js` 仍按字段改写，不整文件替换。`confirmed_in_current_source`。

### B-UI-02 `hud.js` 被破坏

- 现象：转换后自定义 HUD 脚本坏了。
- 材料：消息 362 第 207163 行用户写「hud.js … 用工具转换后被破坏了」，但同一条上传的是 `RPG.zip`。消息 364 第 207813 行「刚发错了，配套的是这个」，标题是 `符文工艺.zip`（第 207823 行）。消息 392 第 223519 行再次指定符文工艺。`confirmed_by_user`。
- 修复：消息 365，PR #137。助手先查原因再改。用户在消息 392 之前没有写「游戏里 HUD 已恢复」。
- 当前：这次没有在源码里按 `hud.js` 文件名复核。标 `unresolved` 对当前是否仍覆盖。

### B-CMD-01 say 改成 tellraw，以及说话人键被正文占用

- 现象：用户要 `titleraw`。助手把默认改成 `tellraw`，并说还没做游戏内转换。后来旧存档再转换时，说话人的键被正文占用。
- 材料：消息 43 第 22273 行用户要求改成 `titleraw`。消息 44 第 22289–22293 行助手建议默认用 `tellraw`，因为 `titleraw` 会改到屏幕中央。第 22397 行 PR #15，并写明还没进游戏。第 22287 行是另一件事：用户确认 `\n` 能换行后，多行拆键改成默认关闭。
- 复发：消息 230 第 128834 行，旧存档再转换时说话人变成正文。消息 231 第 128913 行解释直接转原始存档会用 `world.sender`；第 128915 行 PR #91 只修「旧版已经转过、再用新版转一次」。样包没有单独的长期名字。
- 验证：消息 44 和第 22397 行都写了还没进游戏。消息 231 的修复是 `historical_assistant_claim`。
- 当前：`src/pipeline.js` 默认 `sayMode: tellraw`，`splitNewlines: false`。`src/world/world.js` 约第 736 行同样默认。测试约第 1573–1578 行覆盖 `world.sender`。`confirmed_in_current_source`。

## 世界存档

### B-WORLD-01 测试世界里的告示牌、NPC、成书

- 材料：消息 31 `测试世界.mctemplate`。这是工具自己的夹具，后来 PR #9、#10、#11、#14 都从它长出来。
- 用户验证：消息 48、50 有「使用正常」一类短句，指的是当时页面流程，不是某一个外部地图。

### B-WORLD-02 二次转换覆盖旧译文

- 现象：再转一次，原来的翻译资源包被重写，译文变回原文。
- 材料：消息 108–113，PR #44。消息 224–225 用范例地图模拟三种放法，第 126220 行助手说 5929 条没丢，并写明没进游戏。`historical_assistant_claim`。
- 复发：消息 231 的说话人键是同一条「旧包再转一次」链上的另一个坑，见 B-CMD-01。
- 当前：`src/pipeline.js` 约第 1037–1050 行保留已有译文，硬编码的 manifest 名称优先于旧的 `pack.name`。测试约第 1506–1520、204–213 行。`confirmed_in_current_source`。

### B-WORLD-03 破碎之径第四关没生成，以及 summon

- 现象：消息 314 第 187007 行上传后，用户说第四关应该是后室，但没生成。消息 315 助手修 summon 同步，PR #123，第 187133 行。
- 验证：消息 316 用户说地图修好了。`confirmed_by_user`。这条验证对着「关卡能生成」，消息 392 第 223522 行则把这个包的问题写成 summon。两者都保留，不合并成一句。
- 区分：第 223521 行用户说破碎之径和后室不是同一个。

### B-WORLD-04 重复包、无效包、`name=`

- 现象：存档里同内容多份、登记了但没启用、`name=` 和 nameTag 不同步。
- 材料：消息 216 `范例地图.zip` 之后 PR #82、#85、#86、#87。消息 256 第 143359 行 PR #99 处理常见 `nameTag` 写法。
- 归类：消息 392 第 223523 行把「同步 name= 和重复/无效包删除」归到后室。范例地图和后室文件夹是否同一份，`unresolved`。
- 当前：测试约第 1731–1752 行有 nameTag 同步。`confirmed_in_current_source`。

### B-WORLD-05 计分板

- 现象：计分板目标名不该进 lang；后来又有 ID 和 `tag=` 的区分。
- 材料：消息 299–300，第 179503 行 PR #117 默认隐藏。消息 346–347 第 197703 行再区分。没有稳定的样包文件名。
- 当前：这次没有按计分板用例重跑测试。

### B-WORLD-06 转换直接失败

| 编号 | 地图 | 消息 | 现象 | 修复声明 | 用户验证 |
| --- | --- | --- | --- | --- | --- |
| B-WORLD-06a | GetOut v7.0 | 324，第 190343 行报错，第 190353 行文件名 | `t is not a function` | 消息 325 PR #126。第 190409 行助手说用这张地图跑过，并说和地图无关 | 消息 326 第 190937 行「嗯，正常了」。`confirmed_by_user` |
| B-WORLD-06b | 阈限 | 340，第 195245 行 | 读了 null | 消息 341 PR #131 | 档案里没看到用户复述「这张地图已经能转」 |

## lang、键和占位符

### B-LANG-01 一个函数里塞了多国语言

- 现象：基岩版重塑用字典一次性返回多国文本，工具不认识。
- 材料：消息 80 的包。消息 81 第 35198 行 PR #28。`historical_assistant_claim`。
- 更早：Verity 的 `s`/`v` 在消息 19–28，PR #8 修的是上一版改坏的键，不是同一套字典。不要并成一个 Bug。

### B-LANG-02 `%` 和 `%1` 混用，键引用

- 现象：同一句里 `%3` 和 `%3$s` 混用。
- 材料：消息 60 第 29789 行用户看到「使用%3需要末影4」。消息 61 第 29859 行助手解释成 `%1$s` 和 `%s` 混用，PR #22。包是前面的 Dlcraft。`historical_assistant_claim` 对原因，`confirmed_by_user` 对屏幕上的 `%3`。
- 另一类：已有键引用不该再注册。`registerExact` 约第 2556 行跳过。测试约第 347–352 行。`confirmed_in_current_source`。
- 后来的复发：消息 360 第 204283 行用户说脚本里大量误提取，看起来是双百分号。文件名是 `scripts.zip`，不是「符文工艺.zip」。消息 361 第 204485 行助手引用的代码里有 `item.runecraft`，第 204490–204496 行解释 `%键名` 被提取后转义成 `%%`。PR #136。这是助手贴出的源码，不是用户写的包名。和 B-UI-02 的 HUD 损坏是同一次对话里的两次上传。

### B-LANG-03 `pack.name` 和资源包 lang

- 现象：行为包名称、资源包名称和旧译文抢同一个键。
- 材料：消息 352 第 200053–200055 行，用户描述行为包里的 `pack.name`、语言文件放错包、以及 manifest 硬编码。第 200053 行先说「这个修好了」，指的是上一件事。
- 纠正：消息 354 第 201961 行，用户改口：问题一其实是问题三，作者在行为包里写了两个 `pack.name`。以这句为准。`confirmed_by_user`。
- 助手规则：消息 353 第 200191 行「一律以资源包的 lang 为准」。`historical_assistant_claim`。
- 当前：`src/pipeline.js` 约第 187–188、1037–1050 行。测试约第 204–213 行。`confirmed_in_current_source`。

### B-LANG-04 带重音的键

- 材料：消息 73 PR #26。样包是当时正在转的界面包，和 Déesse 的 `_déesse` 键同一段时间。
- 当前：`src/util.js` 约第 62 行。`confirmed_in_current_source`。

## 运行时显示和兼容

### B-BOSS-01 Boss 血条

- 否决：消息 2 第 404 行助手说不支持翻译键。这是推测。
- 材料：消息 52 `ancient_terror.json`。消息 54 用户说游戏里能显示测试血条。`confirmed_by_user`。
- 修复：消息 55 第 25770 行 PR #19，键是 `entity.${id}.boss_name`。
- 当前：`src/json.js` 约第 239–241 行。测试约第 148 行。`confirmed_in_current_source`。

### B-RT-01 隐藏物品

- 现象：作者命名的物品在「隐藏物品」选项下被跳过，或相反。
- 材料：消息 118 Myths and Magic，第 54283 行起。消息 119 第 54423 行 PR #47，助手把第 3 点留给用户进游戏确认。消息 171 附近还有睡莲一类例子，和基岩版重塑的讨论叠在一起。
- 当前：`src/json.js` 约第 524–528 行，默认 `includeHiddenItems` 为 false（`pipeline.js` 第 21–29 行）。测试约第 281–302 行。作者具名隐藏物品是否仍提取，`knowledge/current-spec/README.md` 标为未复核。

### B-RT-02 槽位名称

- 材料：消息 269 `高级附魔台.mcaddon`。消息 270、272 修手持物和附魔对照，PR #106、#107。消息 392 第 223525 行用户归类为槽位名称映射。`confirmed_by_user` 对归类，PR 正文是 `historical_assistant_claim`。
- 当前：没有按「高级附魔台」字符串写的测试。

### B-RT-03 自定义 NPC

- 材料：只有消息 392 第 223524 行把 Universe-467 和自定义 NPC 连在一起。更早 PR #46（消息 117）修的是另一段漏提取，助手没有写出 Universe-467。不要把 PR #46 算成这个包的已证实修复。`unresolved` 对修复编号。

### B-RT-04 沉浸式工作台

- 材料：消息 382、384。
- 过程：助手先说不是工具造成的，消息 385 第 222031 行收回，说对比原版后确认是转换造成的，PR #144。
- 验证：下一条消息 386 转到私有仓库，没有用户复述游戏内结果。`unresolved`。
- 当前：PR #144 已在产品仓库 main 的提交说明里。这次没有重放那个附加包。

### B-RT-05 远古饰品 manifest

- 材料：消息 358。消息 359 第 202787 行：行为包 manifest 多一个 `}`，整个行为包被跳过。PR #135。`historical_assistant_claim`。
- 用户随后又上传 UI zip（消息 366），问题不止 manifest 这一条。不要把后面的 Lore、槽位都算进 manifest 这一条。
