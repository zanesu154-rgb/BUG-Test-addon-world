# 待确认

这里的条目都不要补进 `bug-index.md` 的「已对应」栏。

## 样包和更早修复对不上

| 缺口 | 档案里有的 | 缺什么 |
| --- | --- | --- |
| Night of restlessness | 消息 392 第 223518 行的归类；消息 336–339 的标点和 `Spawnpoint_Save` | 消息 336、338 没有地图文件名。不能把 PR #129、#130 写成「已用这张地图验证」 |
| 帕鲁工艺的文件名 | 消息 139 第 62773 行点名 PalCraft；消息 146 第 69951 行引用 Palbox；消息 148 PR #57；消息 392 第 223520 行归类 | 中间上传的标题是 `遗漏.zip`、`scripts.zip`。没有一份文件名同时写着帕鲁工艺和 ASCII。归类用消息 392，技术过程用消息 146–148 |
| Universe-467 与自定义 NPC | 只有消息 392 第 223524 行 | PR #46 的消息 117 没有这个包名。修复编号不能挂上去 |
| 后室文件夹与范例地图 | 消息 216 的 `范例地图.zip` 做了重复包和二次转换；消息 392 把 name= 和删包归到后室 | 没有文件名或哈希对照。消息 314 的「后室」是破碎之径的关卡，用户已说不是同一个 |
| 遗落之旅与消息 232 的战利品表 | 两边都关于书页；用户在消息 392 归到遗落之旅 | 消息 232 是粘贴，消息 281 才是 mcaddon。是否同一份文件未说明 |
| 函数名误提取的包 | 消息 293 `flamethrower.js`，B-FP-05；消息 392 第 223527 行用户说不记得 | 不要把这个 js 文件算成某个文件夹的正式样本。消息 223 的 `function ants_spawner1` 是 B-FP-08，用户没有确认那条现象 |
| 六个装备槽位值 | 消息 223 第 124656 行只点名 Mainhand、Offhand，并且说以后不会再出现 | 机制已确认：其他位置可以登记成只读映射。跨样本是否必要尚未验证。见 B-FP-07。不得把它们补进「必须删除的错误键」 |
| B-LANG-05 的包名 | 消息 360 文件名是 `scripts.zip`；消息 361 第 204485 行引用含 `item.runecraft` | 消息 392 只把符文工艺归到 HUD。不要把 B-LANG-05 写成用户确认的样包归属 |
| `ADD-ON/*/notes.md` 里的 PR 列表 | 文件夹是后来建的 | 列表不是 Claude 档案。和上表冲突时以档案和消息 392 为准 |

## 有修复声明、没有用户验证

- B-UI-02 符文工艺 `hud.js`：消息 365 声明修好。消息 392 只确认样包归属，没有「游戏里 HUD 已恢复」。
- B-WORLD-03：消息 316 第 188731 行确认的是房间能生成。summon 同步是消息 315 的修复声明。消息 392 第 223522 行是事后归类，不是第二次游戏内复测。
- B-WORLD-02 范例地图二次转换：消息 225 写明 5929 条是模拟，没进游戏。
- B-WORLD-06b 阈限：消息 341 声明修好。
- B-RT-04 沉浸式工作台：消息 385 收回第一次判断并给了 PR #144。消息 386 换了话题。
- B-RT-05 远古饰品 manifest：消息 359 声明。后面的 zip 是别的问题。
- B-MISS-02 的 `or` 列表：消息 95 声明 PR #35。`knowledge/current-spec/README.md` 不把它算进已复核行为。
- 基岩版重塑「提取结果没变」：多次出现，全是助手声明。2026-11-22 的正式回归没有把这句话改成用户确认。
- 基岩版重塑的 ASCII HUD：正式回归是 UNCOVERED，不是 PASS，也不是 FAIL。B-UI-02 的游戏内恢复仍然没有用户复述。

## 助手曾经说错、不能再引用

| 原话位置 | 后来怎样 |
| --- | --- |
| 消息 2 第 404 行，Boss 不支持翻译键 | 消息 54 用户游戏内看到测试血条，消息 55 改成 `boss_name` |
| 消息 75 第 33372 行，UI 原因标成推测 | 消息 79 改成按模板；消息 80 用户确认显示正常 |
| 消息 89，职业名不是漏翻 | 消息 95 对 `or` 列表改口 |
| 消息 294 第一版短变量规则 | 同一包上误伤 4 条后收紧 |
| 消息 385 之前对沉浸式工作台的判断 | 消息 385 第 222031 行写明「上一条的判断错了」 |
| 消息 223 第 124656 行，栏位名以后都不会再出现 | 只覆盖直接 API 参数（B-FP-03）。其他位置的六个槽位值见 B-FP-07，不得当成必须删除的错误键 |
| 消息 44，say 默认改成 tellraw | 用户要的是 titleraw。档案没有用户接受 titleraw 被换成 tellraw 的原话。默认值在当前源码里仍是 tellraw，这是实现事实，不是用户点头 |

## 当前源码这次没有复核的

- `setLore` 在较新脚本 API 上还能不能写回。消息 59 助手已标不确定。
- 作者给隐藏物品起的名字是否仍提取。消息 119 把这一点留给游戏内确认。
- `or` 连接的职业列表。见上。
- `hud.js` 的当前改写位置。Bug 编号 B-UI-02 只保留历史，不写源码行号。
- 任何「当时 N 项测试通过」。产品仓库的 `test/run-tests.js` 行数会变，以 `knowledge/regression/history-to-tests.md` 里点名的断言为准。

## 图片

档案里的 image 块没有像素。用户说「截图里仍是英文」时，能引用的只有旁边的文字。看不到图就不能补具体哪一行 UI。


## 2026-11-29 仍开放的问题

这些 Issue 在 2026-11-29 核对时是开放的。状态记 `OPEN`。不能写入上面的已修复编号。没有在这里重跑复现，现象来自 Issue 标题，等级是 `REPORTED`。

### BTA6

| Issue | 状态 | 还没有修复的范围 |
| --- | --- | --- |
| [#199](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/199) | OPEN | PR #207 只处理了工资、当前职业和 HUD 日期。仍开放：声望、拆钞、每日奖励、护送动作栏、上岗提示、Wanted、市民对话、鸣笛 |
| [#201](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/201) | OPEN | GPS、手机地图和护送目标的动态地点名保留原文 |

### 载具工坊

| Issue | 状态 | 还没有修复的范围 |
| --- | --- | --- |
| [#197](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/197) | OPEN | 灯光预设和车轮的 CustomForm 纯字符串入口漏译。#169 只覆盖已确认的只读 Observable |
| [#170](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/170) | OPEN | 材料和朝向等动态显示标签漏译。同一张 Issue 还点到轻松建造的楼板模式 |
| [#171](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/171) | OPEN | 教程资源和提示文本。仍是调查 |

### 咒术回战

| Issue | 状态 | 还没有修复的范围 |
| --- | --- | --- |
| [#174](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/174) | OPEN | 成就弹窗 Progress Complete 未提取。不是 #168 的 ACHV 表单路由标记 |
| [#172](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/172) | OPEN | 自定义表单 `G:`、`C:`、`A:`、`L:` 可见载荷漏译 |
| [#173](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/173) | OPEN | 技能 HUD 与轮盘名称漏译 |

### 五号化合物

CV 专项表里的待处理项仍然有效。2026-11-29 这些 Issue 仍开放：

| Issue | 状态 | 对应的未完成项 |
| --- | --- | --- |
| [#175](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/175) | OPEN | CV-1 补充：Directions 展示标签 |
| [#176](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/176) | OPEN | CV-2 补充：Laser Eyes 动态主题 |
| [#177](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/177) | OPEN | CV-5：分页折行后的最大能力提示 |
| [#178](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/178) | OPEN | CV-4：学习监控与 Torch 多行，待复现 |
| [#179](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/179) | OPEN | CV-6：多行奖励前缀与参数，待复现 |

### 空岛生存、脑腐劫案、星际穿越

这些是新开的调查或缺陷。知识库里对应文件有的只有占位字节，不能当成已验证样本。

| Issue | 状态 | 标题里的问题 |
| --- | --- | --- |
| [#218](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/218) | OPEN | 空岛生存任务与成就表单的协议前缀和可译载荷相混 |
| [#219](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/219) | OPEN | 空岛生存 JSON UI 动态 HUD 及指南片段未提取 |
| [#220](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/220) | OPEN | 空岛生存首次进服提示曾显示裸翻译键 |
| [#214](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/214) | OPEN | 脑腐劫案收藏详情的表单正文转换后生成非法 JS |
| [#215](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/215) | OPEN | 脑腐劫案 BP 目标语言只写入包名及简介 |
| [#216](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/216) | OPEN | 脑腐劫案纯颜色前缀被拆成四个翻译参数 |
| [#217](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/217) | OPEN | 脑腐劫案 ActionBar 拼接后丢失锁定状态译文 |
| [#211](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/211) | OPEN | 星际穿越语言子包没有生成目标语言文件 |
| [#212](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/212) | OPEN | 星际穿越的三个语言名称共用一个翻译键 |
| [#213](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/213) | OPEN | 星际穿越动态警告及追踪器表单有原文漏译 |

### 跨样本

| Issue | 状态 | 标题里的问题 |
| --- | --- | --- |
| [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205) | OPEN | 历史语言文件回填未沿用已有译文，部分显示回退原文 |
| [#203](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/203) | OPEN | 动态 nameTag 显示文案未进入人工翻译清单 |
| [#193](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/193) | OPEN | manifest 已引用语言键时，目标语言包名与简介未补全 |
| [#195](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/195) | OPEN | 数组格式的新版 Script API 版本绕过 Lore 转换 |

以上 Issue 的游戏内复现这次都没有做，实机为 `UNCOVERED`。


## 2026-12-21 仍开放的问题

2026-12-21 核对产品仓库时，开放 Issue 只有下面四张。上一节记录的是 2026-11-29 当时仍开放的清单，不改写。其后关闭的 Issue 不在这里重复写成 OPEN。关闭只说明跟踪单已关，不表示 Minecraft 实机已经通过。

| Issue | 状态 | 已合并的相关 PR | 仍未关闭的范围 |
| --- | --- | --- | --- |
| [#205](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/205) | OPEN | #368、#375、#377、#379、#385、#427 等，正文或评论点名了这张集中追踪单 | 评论写明该单保留。早期整包 `3bc3cb5f…`、`14e73bc5…` 仍未取得。购房确认未找到实际弹窗路径。客户端呈现 UNCOVERED。不能把全部诊断候选计作丢失译文 |
| [#171](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/171) | OPEN | [#369](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/369) 处理了配对教程文字 | 评论写明车轮、车灯选择页和操作提示仍是图内文字。本地覆盖包未上传。资源优先级、输入方式和切换语言后的显示没有实机结果 |
| [#220](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/220) | OPEN | 没有以这张 Issue 为标题的已合并修复 | 评论要求客户端复现首次进服是否显示裸键。Node 回放不能确认首帧资源加载。原包 `structure_spawns.js` 的语法问题单独存在 |
| [#223](https://github.com/zanesu154-rgb/tianji-turn-addon/issues/223) | OPEN | #336、#341 等已合并 | 评论写明开发、脚本回放和只读复核已完成，但按该 Issue 的验收条件保留开放，因为当时环境没有 Minecraft 客户端 |

#199 于 2026-12-18 关闭，#201 于 2026-12-18 关闭。关闭前的剩余项分别由后续 PR 处理，记录在 B-M-232 起的条目里。实机仍是 UNCOVERED。
