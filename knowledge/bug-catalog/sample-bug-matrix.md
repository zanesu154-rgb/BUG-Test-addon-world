# 样包与 Bug 对应

只写档案里能指到的对应。格子里的标记见 `README.md`。空着表示没有证据，不是「没有这个 Bug」。

| 样包 | Bug | 证据 |
| --- | --- | --- |
| 基岩版重塑 | B-MISS-03 的验证、B-FP-02、B-LANG-01、B-FP-05 的失败尝试 | 消息 80 第 35033 行是 `user_confirmed_fix`，确认的是上一个 UI 问题；消息 86–87 命令误提取；消息 81 多语言字典；消息 294 短变量误伤属于 B-FP-05，不是 B-FP-03。之后多次重转是 `historical_assistant_claim`。2026-11-22 的正式回归另见 `knowledge/samples/registry.json`：字典、event entity、短变量、二次转换是 PASS，ASCII HUD 是 UNCOVERED。UNCOVERED 不是 PASS |
| 五号化合物 | B-FP-04 | 消息 267 上传，消息 268 报 2288 条，消息 392 第 223517 行用户归类 |
| YTAUN Skill Tree | B-MISS-02 | 消息 88、90 上传，消息 89 先否决，消息 95 改口 |
| Déesse UI | B-MISS-03、B-LANG-04 | 消息 72–79；用户确认在消息 80，当时新上传的是基岩版重塑 |
| Dlcraft | B-MISS-01、B-LANG-02 | 消息 58–61 |
| ancient_terror / 测试血条 | B-BOSS-01 | 消息 52、54、55 |
| 测试世界 | B-WORLD-01、B-CMD-01 的前半 | 消息 31、43–44 |
| 范例地图 | B-FP-03、B-FP-08、B-WORLD-02、B-WORLD-04 | 消息 222 第 124540 行只问了 Mainhand，是 `user_confirmed_symptom`。函数命令是消息 223 的 `historical_fix_claim`，见 B-FP-08。B-FP-07 的六个槽位值不是这条错误。消息 216、224–225 是二次转换和清理。和「后室」文件夹的关系未确认 |
| 破碎之径 | B-WORLD-03 | 消息 314 第 186996 行：盔甲架有了，房间没生成。`user_confirmed_symptom`。消息 316 第 188731 行「地图修好了」只覆盖这个现象。summon 机制是消息 315 第 187128 行的 `historical_fix_claim`。消息 392 第 223522 行是事后的 `user_confirmed_sample` |
| 后室 | B-WORLD-04 | 只有消息 392 第 223523 行。消息 314 的「后室」是关卡名 |
| 符文工艺 | B-UI-02。`%键` 见 B-LANG-05，不归 B-LANG-02 | HUD：消息 362 是 `user_confirmed_symptom`，附件发错；消息 364 和消息 392 第 223519 行是 `user_confirmed_sample`。`%键`：消息 360 的文件名是 scripts.zip，消息 361 第 204485 行引用里有 `item.runecraft`。没有 `user_confirmed_sample` |
| 遗落之旅 | B-MISS-04 | 消息 281 上传；归类在消息 392 第 223526 行。消息 232 的片段是否同一包未在文件名上写明 |
| 高级附魔台 | B-RT-02 | 消息 269、392 第 223525 行 |
| GetOut | B-WORLD-06a | 消息 324–326 |
| 阈限 | B-WORLD-06b | 消息 340–341，缺用户验证 |
| 沉浸式工作台 | B-RT-04 | 消息 382–385，缺用户验证 |
| 远古饰品 | B-RT-05 | 消息 358–359。后续 zip 是别的问题 |
| RPG | B-FP-06 的上下文 | 消息 180 承认 `%%`；包的边界是助手叙述 |
| PalCraft | B-MISS-06 | 消息 392 第 223520 行归类。消息 146–148 引用 Palbox 和 ASCII HUD，文件名不是帕鲁工艺 |
| Night of restlessness | B-MISS-05 | 消息 392 第 223518 行。消息 336、338 没有地图名 |
| Universe-467 | B-RT-03 | 消息 392 第 223524 行。没有更早的文件名 |
| `flamethrower.js` | B-FP-05 | 消息 293–294。包名用户说不记得 |
| 体内世界命令粘贴 | B-FP-01 | 消息 15–16。不是样包文件 |
| Myths and Magic | B-RT-01 | 消息 118–119。第 3 点当时留给用户确认 |
| Verity | 与 B-LANG-01 不同的键损坏 | 消息 19–28，PR #8。不要和基岩版重塑的字典混成一条 |

## 按现象反查

| 看到的现象 | 先看 |
| --- | --- |
| 命令、方块状态进了 lang | B-FP-01、B-FP-02 |
| `getEquipmentSlot("Mainhand")` 进了 lang | B-FP-03。六个槽位值出现在其他位置见 B-FP-07，那不是必须删除的错误键 |
| 命令列表里的 `function 路径` | B-FP-08 |
| 脚本里大段符号、Molang、管道数据 | B-FP-04，样包五号化合物 |
| 字符串值是 `function 名字` | B-FP-05，包名未确认 |
| 普通百分号变多 | B-FP-06 |
| 屏幕上剩一个 `%3`，同一句里 `%s` 和 `%1$s` 混用 | B-LANG-02 |
| `%item.xxx` 这类键引用被写进 lang，变成 `%%` | B-LANG-05 |
| 职业名、`or` 列表仍是英文 | B-MISS-02，样包 YTAUN。当前源码未复核 |
| 自定义 UI 整屏英文或布局坏了 | B-MISS-03，然后 B-UI-02 |
| 书页在战利品表里 | B-MISS-04 |
| 只有一个问号，或 `Spawnpoint_Save` | B-MISS-05，样包名只在消息 392 |
| Boss 条仍是英文 | B-BOSS-01。消息 2 的「不支持」已作废 |
| 再转一次译文丢了，或说话人变成一句正文 | B-WORLD-02、B-CMD-01 |
| 地图转换直接报错 | B-WORLD-06a、B-WORLD-06b、B-RT-04 |
| 包名显示成内部 id | B-LANG-03 |

## 五号化合物 CV 阶段补充

| 样包 | Bug | 证据 |
| --- | --- | --- |
| 五号化合物 | CV-2、CV-2 配套、CV-1、CV-3B、CV-3A-1 | 产品 PR #163–#167 已合并。#164 有用户实机通过记录，#165 有局部验收记录，#166 有游戏内审核通过记录。#163 单独实机验收和 #167 实机均为 UNCOVERED |
| 五号化合物 | CV-3A-2、CV-4、CV-5、CV-6、CV-1 补充、CV-2 模板变体 | 归档稿列为待处理，截图与独立复现为 UNCOVERED |

[CV 专项追踪](bug-index.md#五号化合物-cv-专项追踪) · [样本登记](../samples/registry.json)


## 2026-11-29 增量

| 样包 | 已合并记录 | 仍开放 |
| --- | --- | --- |
| 咒术回战 | B-ACHV-01，PR #184，Issue #168 | #174、#172、#173 |
| 载具工坊 | B-ORE-01，PR #186，Issue #169 | #197、#170、#171 |
| BTA6 2.7.0 世界文件 | B-JS-01、B-CHAT-01、B-TPL-01、B-HUD-01、B-FORM-01 | #199 的剩余项、#201 |
| PR #221 的三份商店样本 | B-SHOP-01，Issue #200 | 不并入上一行的世界文件哈希 |

[开放清单](unresolved.md#2026-11-29-仍开放的问题)


## 2026-12-21 增量

已合并修复按 PR 记在 [B-M-232 起的条目](bug-index.md#2026-12-21-已合并修复)。样本哈希按文件分开，见 [2026-12-21 样本身份](samples.md#2026-12-21-样本身份)。

| 仍开放 | 相关样本 |
| --- | --- |
| #205 | BTA6 原包、双语、仅中文、FULL 分别用于首次转换、两种回填和产物对照 |
| #171 | 载具工坊 `ADDON_Build-Your-Vehicle.mcaddon` |
| #220 | 空岛生存 `WORLD_.mcworld`，SHA-256 以 `94af6703` 开头 |
| #223 | 音乐播放器 `Music-Player-v0.61.mcaddon` |

四项均有 [Release 附件与校验值](samples.md#sample-release-附件)。取得样本不代表已完成实机验收。
