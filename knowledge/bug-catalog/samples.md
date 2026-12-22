# 样包清单

只收录档案里出现过上传标题，或用户后来点名的材料。仓库文件夹是后来放进去的副本，本表不把它的存在当成「当时测过」。

类别：

- `named_regression`：用户在消息 392 第 223517–223526 行把这个名字和一个问题绑在一起，或这个包在多个回合里被反复拿来对比。
- `one_off`：为了某一个问题上传，之后没有再被用户指定为长期样本。
- `fixture`：当时做出来的小测试材料，不是别人的附加包。
- `mentioned`：对话里点到名字，但没有单独上传，或上传和问题对不上。

## 用户点名、值得留作核心样本

这些名字出现在消息 392。用户是在整理样包仓库时做的归类，不是当时第一次发现 Bug 的那条消息。第一次发现在更早的消息里。

| 样包 | 类别 | 档案里第一次能对上的材料 | 用户指定的问题 | 文件夹 |
| --- | --- | --- | --- | --- |
| 基岩版重塑 Bedrock Reimagined | `named_regression` | 消息 80，第 35044 行 `[附加包]基岩版重塑.mcaddon`；之后消息 183、185 又上传转换后和原版 | 消息 392 没有把它收成单一 Bug。它在后续几十个回合里被反复重转，助手多次说「提取结果没变」 | `ADD-ON/基岩版重塑 Bedrock Reimagined/`。档案本身没有核对哈希。2026-11-22 登记的文件夹副本是 1.0.6，SHA-256 `1dd39f1424881a94348805984818f5073acd23f45bdb83ec418bb29fdbfa4be9`，见 `knowledge/samples/registry.json`。正式回归结果也写在那里。助手说的「提取结果没变」仍只是历史声明 |
| 五号化合物 Compound V | `named_regression` | 消息 267，第 154375 行 `5号化合物模组.mcaddon`；消息 372、378 又上传 zip 和 UI | 消息 392 第 223517 行：正则和判断式 | `ADD-ON/五号化合物 Compound V/` |
| YTAUN Skill Tree | `named_regression` | 消息 88 `技能树 1.mcaddon`（第 39644 行）；消息 90 第 41667 行原包 | 漏提取、职业列表、`or` 连接。用户没有在消息 392 再点名，但是同一包上连续修了多轮 | `ADD-ON/YTAUN Skill Tree/` |
| 符文工艺 RuneCraft | `named_regression` | 消息 364，第 207823 行 `符文工艺.zip`。消息 362 第 207163 行先写了 HUD 被破坏，附件是另一份包 | 消息 392 第 223519 行：`hud.js` 和自定义 UI。消息 360 的 `scripts.zip` 是另一条 `%键` 问题，见 B-LANG-05，用户没有在消息 392 把它归到这个包 | `ADD-ON/符文工艺 RuneCraft/` |
| 帕鲁工艺 PalCraft | `named_regression` | 消息 139 提到 PalCraft 的 `animation-data`。英文名还出现在消息 140、144 | 消息 392 第 223520 行：ASCII 不能提取。更早的 ASCII HUD 修复没有写出这个包名，见 `unresolved.md` | `ADD-ON/帕鲁工艺 PalCraft/` |
| 破碎之径 Broken Path | `named_regression` | 消息 314，第 187007 行 `破碎之径.mcworld` | 消息 314 第 186996 行：盔甲架生成了，房间没有。消息 392 第 223522 行事后写成 summon。两句的证据范围见 B-WORLD-03 | `WORLD/破碎之径 Broken Path/` |
| 后室 | `named_regression` | 消息 392 第 223523 行用户指定。消息 314 里的「后室」是破碎之径里的关卡，用户第 223521 行说两者不是同一个 | name= 同步，以及重复、无效包删除 | `WORLD/后室/`。和消息 216 的 `范例地图.zip` 是否同一张地图，见 `unresolved.md` |
| Universe-467 | `named_regression` | 只在消息 392 第 223524 行出现这个名字 | 自定义 NPC | `ADD-ON/Universe-467/`。更早的 NPC 修复没有写出这个名字 |
| 高级附魔台 Advanced Enchanting | `named_regression` | 消息 269，第 157073 行 `高级附魔台.mcaddon` | 消息 392 第 223525 行：槽位名称 | `ADD-ON/高级附魔台 Advanced Enchanting/` |
| 遗落之旅 Forsaken Odyssey | `named_regression` | 消息 281，第 168395 行 `遗落之旅 1.mcaddon`。战利品表成书的原文例子在消息 232，当时还没上传这个包 | 消息 392 第 223526 行：loot table 书页 | `ADD-ON/遗落之旅 Forsaken Odyssey/` |
| Night of restlessness | `named_regression` | 只在消息 392 第 223518 行出现 | 单独问号，以及 spawn_point 动作栏 | `WORLD/Night of restlessness/`。标点和 spawn_point 的原始消息没有写出这个地图名 |

## 反复使用、但不是消息 392 那张清单

| 样包 | 类别 | 证据 |
| --- | --- | --- |
| 范例地图 | `one_off` 但被多次复用 | 消息 216，第 120174 行 `范例地图.zip`。消息 222 第 124540 行只问 Mainhand 是不是误提取（B-FP-03）。函数命令是下一条助手补上的（B-FP-08）。六个槽位值的只读登记（B-FP-07）不是这条错误。之后消息 219、225、241、245、247、249、254 继续用它看重复包和二次转换。用户没有在消息 392 给它单独命名 |
| Déesse UI | `one_off` | 消息 72 的两个 JSON，消息 78 第 33675 行 `Desse-UI-v1.3.96.mcpack`，消息 80 上传基岩版重塑时说上一个 UI 问题显示正常 |
| Verity | `one_off` | 消息 19 起讨论它的 `s`/`v` 和正则。消息 27 第 12174 行 `Verity_i18n.mcaddon.zip` |
| RPG++ | `one_off` | 消息 132 第 60733 行 `RPG 1.mcaddon`，消息 157 `RPG.mcaddon`，消息 362 `RPG.zip` |
| 轻松建造 | `one_off` | 消息 271、277 上传 mcaddon，消息 368 再上传 zip |
| Saiyan Block | `one_off` | 消息 283，第 169818 行 |
| UtilityCraft | `mentioned` | 消息 244 第 133174 行标题是 `__bundle.js`。用户正文说这是 UtilityCraft。消息 391 又提到名字 |

## 单次材料

| 上传标题 | 消息 | 行号 | 当时在看什么 | 类别 |
| --- | --- | --- | --- | --- |
| `tianji-turn-addon-main.zip` | 1 | 26 | LFMC 自己的初始代码 | `fixture` |
| `[转换]方可梦`、`[原始]方可梦` | 11 | 6222、6237 | 两个模组混在一次转换里 | `one_off` |
| `测试世界.mctemplate` | 31 | 14791 | 告示牌、命令方块、成书、盔甲架、NPC | `fixture` |
| `ancient_terror.json` | 52 | 25638 | Boss 血条字段 | `fixture` |
| `Dlcraft_translation.zip` | 58 | 26974 | 脚本没被选中、传送石帮助。屏幕上的 `%3` 是 B-LANG-02，不是 `%键` 误提取 | `one_off` |
| `extension_packs.json`、`compatibility.json` | 72 | 32835、32848 | JSON UI 表达式 | `one_off` |
| `MythsAndMagic1.0.9.mcaddon` | 118 | 54296 | 隐藏物品、二次提取、配方提示 | `one_off` |
| `2个示例.zip` | 139 | 62783 | 用户同时提到 PalCraft 的大数据文件 | `one_off` |
| `报错.zip`、`遗漏.zip`、`scripts.zip` | 143、145、147 | 67932、69858、70655 | 提取报错、未映射、行为包脚本 | `one_off`。文件名不是包名 |
| `Hypixel-Pocket-ALPHA-Summer.mcworld` | 175 | 91498 | `/me` 和告示牌截断 | `one_off` |
| `how_to_play_screen.json` | 257 | 144728 | UI 表格漏提取 | `one_off` |
| `误提取.log`、`main.js` | 234、236 | 130716、131292 | 误提取日志和一个大脚本 | `one_off` |
| `flamethrower.js` | 293 | 175641 | `function flamethrower` 被提取 | `one_off`。用户消息 392 说不记得是哪个包 |
| `更好的结构.mcaddon` | 297 | 177106 | 调试输出和 HUD | `one_off` |
| `GetOut_v7.0.mcworld` | 324 | 190353 | `t is not a function` | `one_off` |
| `阈限.mcworld` | 340 | 195245 | `Cannot read properties of null` | `one_off` |
| `远古饰品.mcaddon` 及后续 zip | 358、366 | 202670、208584 | manifest 多一个 `}`、Lore、槽位 | `one_off` |
| `沉浸式工作台.mcaddon`、`沉浸式合成工具V1.2 BETA.mcaddon` | 382、384 | 221591、221964 | 转换后右图显示异常；384 是删了贴图的原版 | `one_off` |
| `塞尔达传说_untranslatable.csv` | 301 | 180142 | 多行译文导不进去 | `one_off`。消息 366 又把一条动作栏 `@s` 归到「塞尔达传说：时之笛」 |

消息 392 第 223527 行：用户不记得「脚本函数名被误提取」是哪个包。不要把 `flamethrower.js` 自动写成那个包的正式名字。


## 2026-11-29 样本身份

下面的摘要按 PR 原文分开。这次归档重新计算了仓库里找得到的文件。找不到的文件不写入 `registry.json`，避免编造字节数。

| 身份 | SHA-256 | 这次核对 |
| --- | --- | --- |
| 咒术回战原包 `[原版]咒术回战.mcaddon` | `474f39ee85bdf71a50858d9a1e8c67c192bfeb2e44780ac7a2721213b0efda9e` | 仓库文件 17,299,789 字节，哈希一致。`CONFIRMED`。manifest 为 1.0.0。转换结果仍是 PR #184 的 `REPORTED` |
| BTA6 世界 `WORLD_BTA6.mcworld` | `5c95a9d1ee2b60c4539aa66032bdb8f62ed19359d3f8d0a20b6656063487a4f1` | 仓库文件 20,948,176 字节，哈希与 #188、#196、#199、#208、#202 公布的摘要一致。包内 BP/RP manifest 为 2.7.0。对象是这个 mcworld，不是另拆的压缩包。`CONFIRMED` |
| 载具工坊 1.0.0 | `4c2e480aa8ed5d7e47a8c84ed65ad7024925dceeae81c21328dc455a6fc981ad` | 只出现在 PR #186。知识库树里没有这份文件，字节数未登记 |
| PR #221 原包 | `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f` | 与上一行 BTA6 世界不是同一个摘要。文件不在本次树中 |
| PR #221 更正双语样本 | `79ff4bcf420591a181702dec6f45f61199791d42f36876b62e1c733a0c695520` | 文件不在本次树中 |
| PR #221 仅中文样本 | `00388f73035f7a7ae3c8ae066838abd5fb3f60824b23602533064dd36d5023de` | 文件不在本次树中 |

空岛生存的仓库文件这次只有 2 字节，不能当作样本。星际穿越和脑腐劫案的仓库文件哈希分别是 `796e8a1f963b1d914296e5a2cab1d9b14f011b33d21466e872db97234c20cee2` 与 `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82`。它们没有对应的已合并修复，不写入正式回归登记。


## 2026-12-21 样本身份

这次重新计算了仓库里的样本文件。下面只登记哈希能对上的文件。Release 附件另列在下节。

| 文件 | 大小 | SHA-256 | 这次核对 |
| --- | --- | --- | --- |
| 冒险工艺 `ADDON_冒险工艺.mcaddon` | 22,182,084 | `6795f8f032bc98f075d11e641ed3f67232af8a5b1fdd22494cfb61ba45827b42` | 与 PR #304、#360 正文中的摘要一致。manifest 1.0.6。`CONFIRMED` |
| 灵魂工艺 `ADDON_灵魂工艺.mcaddon` | 11,362,487 | `0f853ec8c55f4128e3c2da5283a50d1b4bc6a267cd337a40f36aff90bad4cb75` | 与后续灵魂工艺 PR 正文中的摘要一致。manifest 1.0.9。`CONFIRMED` |
| 五号化合物带译文包 | 8,132,666 | `68fb73d733d0d52d3017c019b55780a5ff570061b196c58b07c9cf6d0b45b4f4` | 与原包 `202f534c…` 不是同一个文件。manifest 仍为 19.1.819。`CONFIRMED` |
| 星际穿越 `ADDON_Galactic_Horizons.mcaddon` | 592,979 | `796e8a1f963b1d914296e5a2cab1d9b14f011b33d21466e872db97234c20cee2` | PR #291 正文引用。manifest 1.2.0。`CONFIRMED` |
| 脑腐劫案 `ADDON_Brainrot_Heist.mcaddon` | 1,289,359 | `a0a470b7ff0e26bc2a85434a9075fcd8cf68ea9db56fc76b39f5af61a4265b82` | 后续脑腐劫案 PR 正文引用。manifest 1.0.0。`CONFIRMED` |
| 轻松建造 `ADDON_Effortless.Building.mcaddon` | 4,702,536 | `2ca7dec20afe663b1b3e858711a99ddbbe849e582c93cc46982eb41bdffc5020` | PR #361 正文引用。manifest 5.0.0。`CONFIRMED` |

### Sample Release 附件

以下文件从 [Sample Release](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/tag/Sample) 下载，逐个复算 SHA-256、核对字节数并读取包内 manifest。登记表中的 `release_assets` 单列远端附件，使用 `download_url` 下载，不拼接仓库路径。版本按包内声明记录，FULL 采用 BTA6 包版本。文件身份为 `CONFIRMED`，本次未重跑转换或实机测试。

| 样本 | 附件 | 字节数 | SHA-256 | 用途 |
| --- | --- | ---: | --- | --- |
| BTA6 原始世界 | [Original.BTA.mcworld](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/Original.BTA.mcworld) | 42,367,735 | `355c13aa0129371b0eca3498ce2bcb4a548e3db5f459d828058841727536527f` | 原脚本首次转换，与 Git 树中 5c95a9d1 开头的世界分开使用 |
| BTA6 双语 | [ZH+EN.BTA.mcworld](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/ZH%2BEN.BTA.mcworld) | 42,493,606 | `79ff4bcf420591a181702dec6f45f61199791d42f36876b62e1c733a0c695520` | 原脚本配中英历史译文，供双语回填 |
| BTA6 仅中文 | [ZHOnly.BTA.mcworld](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/ZHOnly.BTA.mcworld) | 42,435,063 | `00388f73035f7a7ae3c8ae066838abd5fb3f60824b23602533064dd36d5023de` | 原脚本配中文历史译文，供仅中文回填 |
| BTA6 FULL | [FULL.BTA6.mcworld](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/FULL.BTA6.mcworld) | 43,835,205 | `9e9f09b1edcd0d432db0428bed54c932d2fa09db28872b44960ddc7d5a96c62e` | 已转换产物，供 #205 对照，不能替代原包 |
| 载具工坊 | [ADDON_Build-Your-Vehicle.mcaddon](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/ADDON_Build-Your-Vehicle.mcaddon) | 5,789,864 | `4c2e480aa8ed5d7e47a8c84ed65ad7024925dceeae81c21328dc455a6fc981ad` | #171 教程面板及输入设备切换 |
| 空岛生存 | [WORLD_.mcworld](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/WORLD_.mcworld) | 2,400,807 | `94af670300e2b0cb645c4a4d332940eda14209a223d76d46be1a080e262e92d5` | #220 首次进服提示，按哈希识别原世界，勿使用树内两字节占位文件 |
| 音乐播放器 | [Music-Player-v0.61.mcaddon](https://github.com/zanesu154-rgb/BUG-Test-addon-world/releases/download/Sample/Music-Player-v0.61.mcaddon) | 164,375 | `3aede969444239845c75b18559f678fe35c1d7c8d1ae9e5ca026430655394022` | #223 DDUI 动态提示及下拉选项 |

#205 的早期整包 `3bc3cb5f…`、`14e73bc5…` 仍未找回。现有 FULL 的结果不能证明早期整包的行为。
