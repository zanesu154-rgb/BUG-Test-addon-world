# 基岩版重塑 Bedrock Reimagined

原包放在这个文件夹里（附加包放 .mcaddon / .mcpack，地图放 .mcworld）。大于 100MB 的放进仓库 Release 附件，在这里写一下附件名。

## 相关修复（tianji-turn-addon）

- [#28](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/28) 修复：按语言分开登记的脚本翻译字典没有分离（Bedrock Reimagined）
- [#29](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/29) 无法本地化报告去噪（误报、技术标记、重复行）
- [#30](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/30) 脚本翻译字典：忽略残留旧键，无英文时优先拉丁字母原文
- [#31](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/31) 修复：event entity 等命令被当成文本提取
- [#54](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/54) 调试输出、开发备注、内部标识不再提取
- [#64](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/64) 内置原版名称对照表；支持把 ID 拼成英文名的脚本函数
- [#70](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/70) 名称里引用了别的 %键时，只把自己的文字换成 %新键
- [#72](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/72) 基岩版重塑：界面比较用的文字保持原文；manifest 包设置与子包名称
- [#73](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/73) 基岩版重塑：准星方块名翻译、界面悬停提示
- [#74](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/74) 固定写入简体中文（仅简体中文界面）：名字标签等纯文字位置
- [#75](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/75) 再次转换沿用已翻译的 lang；需人工翻译下载后再改也能写回
- [#76](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/76) 基岩版重塑：任务奖励物品名、自定义效果动作栏、任务章节界面、悬停提示
- [#77](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/77) 导入翻译表后标记已修改；放回的 lang 里已用不到的旧键自动删除
- [#78](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/78) lore 写成翻译键后，脚本读回 lore 时还原成原文，避免反复追加
- [#79](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/79) 拼名字用只有名字的键：名字键带说明行时不再重复显示“基岩版重塑”
- [#84](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/84) 处理日志按界面语言显示（繁中 / 英 / 日 / 韩 / 俄）
- [#88](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/88) 不再提取装备栏位名（Mainhand）和 command 字段里的 function 命令
- [#93](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/93) 脚本运行时登记跳过库带来的文字：许可证、编译器辅助报错、模拟提示、日志标签、全大写枚举值
- [#94](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/94) 消息里的单词标签（Requires:）补上；日志加“可能的版本上限”
- [#102](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/102) 只用来拼 ID 的参数值不再当作文字提取
- [#103](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/103) 只放回译文 lang 重新转换时整体对齐上次的键，修复译文错位
- [#104](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/104) ID 列表经拼名函数做成的选项登记翻译
- [#105](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/105) Molang 表达式、竖线数据记录、按键枚举不再提取
- [#106](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/106) 表达式里拼的物品名套 H；括号里斜杠分隔的固定小词逐段翻译
- [#107](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/107) 选中标记等分隔的词逐段翻译、大写选项、附魔 ID 对照表、setLore 固定写入
- [#109](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/109) 一个词的开放句式不做模糊匹配；对象键名当下拉选项登记翻译
- [#111](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/111) 包作者自己的 localizeText(player, …)：按玩家语言换成已有译文
- [#114](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/114) 存进常量再 runCommand 的命令不再提取
- [#115](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/115) 原版名字对照表加入 17 种语言
- [#116](https://github.com/zanesu154-rgb/tianji-turn-addon/pull/116) 调试输出识别更全；改了会坏的 ASCII HUD 字段不再列入需人工翻译

## 回归检查项

（待整理：修好之后应该是什么样）
