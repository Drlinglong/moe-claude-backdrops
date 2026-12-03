# Moe Claude Backdrops · Claude 桌面端萌系背景主题

给 Claude 桌面端（Code 标签页）用的萌系背景主题。一个插件里放多个场景，用 `/moe` 命令切换。

| 浅色 | 深色 |
| --- | --- |
| ![light](docs/demo-light.gif) | ![dark](docs/demo-dark.gif) |

上图是 `chibi-library`，其余场景的录屏在下面各自的介绍里。完整录屏：[浅色](docs/demo-light.mp4) · [深色](docs/demo-dark.mp4)。录屏里的小螃蟹是在作者本机上用下文的脚本加上的，对话内容已打码。

## 场景

### `chibi-library` 小书房

暖色调的小书房，左下角的 Q 版 Claude 娘会慢慢眨眼，发丝、缎带和流苏随风轻摆。浅色模式是白天；深色模式是夜晚，窗外有月亮，屋里亮着一盏灯。

还可以选择加上三只像素小螃蟹 Clawd：
- 书桌上一只，会走来走去、挥手、敲电脑、跳舞；
- 左上角搁板上一只，在冥想；
- 窗帘杆上吊着一只，在看月亮。

Clawd 是 Anthropic 的美术素材，本仓库**不附带**。安装时由脚本从你自己电脑上的 Claude 桌面端里提取，见 [INSTALL.md](INSTALL.md)。

### `reading-library` 读书的书房

正常比例的 Claude 娘捧着一本书，站在暖色调的书房里。

![reading-library](docs/demo-reading-library.gif)

深色模式录屏，[完整 MP4](docs/demo-reading-library.mp4)。

### `sunflower-field` 向日葵花田

小路穿过一望无际的向日葵花田，远处一棵孤树。浅色模式是黄昏；深色模式是夜晚，有月牙、星星和萤火虫。近处的向日葵随风摇摆。

![sunflower-field](docs/demo-sunflower-field.gif)

深色模式录屏，[完整 MP4](docs/demo-sunflower-field.mp4)。

### `datacenter` 机房

两排黑色机柜夹着的走廊，金色描边，天花板上挂着线槽和管道。机柜上的风扇在转，指示灯一明一灭，浅色深色各一版。

![datacenter](docs/demo-datacenter.gif)

深色模式录屏，[完整 MP4](docs/demo-datacenter.mp4)。

## 安装

**最简单：把下面这段话发给你的 Claude**（桌面端 Code 标签页里），它会帮你装好，连小螃蟹一起：

> 请按 https://github.com/Drlinglong/moe-claude-backdrops/blob/main/INSTALL.md 里 “Steps for Claude” 一节的步骤，帮我安装 moe-backdrops 背景主题，包括 Clawd。

手动安装，或者只装不带小螃蟹的版本，见 [INSTALL.md](INSTALL.md)。

## 切换场景

- `/moe`：列出所有场景，并标出当前用的是哪个。
- `/moe <场景名>`：立刻切换。选择会记住，以后新开的会话也用它。

## 特点

- 纯矢量 SVG 加 CSS 动画，不用图片，也不联网。
- 画得够轻：桌面端会给背景计时，画一帧太慢就把它定住不动。每个场景都按这个标准压过，被聊天栏虚化、被侧栏挡住的地方画得简单，露出来的地方画得细。
- 按窗口比例分层钉住：人物钉在左下角，搁板钉在左上角，房间和书桌靠右。2K、4K、宽屏，开不开侧栏，都不会把谁挤出屏幕。
- 系统开启“减少动态效果”时，画面会静止，静止时也是完整的一幅画。
- 每一处摆动都绕着自己的支点转，被挡住的部分也画全了，所以甩开时底下不会露空。

## 致谢与许可

- **角色设定**：Claude 娘形象来自 **ZipZipPipe（胖次狐）**（https://space.bilibili.com/4168597），以 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可二次创作。参考设定图：[lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets)。
- **本仓库的美术**（场景、Q 版头像 `art/chibi-head.svg`、演示录屏）是上述形象的衍生作品，同样以 **CC BY-NC-SA 4.0** 发布：须署名、不可商用、以相同方式共享。见 [LICENSE.md](LICENSE.md)。
- **Clawd**：Anthropic 的素材，不在本仓库中，也不受上述许可约束。提取脚本只在你自己的电脑上读取你已安装的桌面端，提取结果也只留在你本机。请不要把加了 Clawd 的场景文件再公开分发。
- `plugins/moe-backdrops/hooks/make-colors.js` 来自 Claude 桌面端的 mod 工具包，按其说明原样附带。
- 制作：玲珑（Drlinglong）与 Claude；Q 版头像的分层矢量稿和花田、机房的背景由 Codex（gpt-6.2-astra）手绘。

本项目与 Anthropic 无关，非官方。

---

## English

Moe (anime-style) backdrop scenes for the Claude desktop app (Code tab). It is one plugin with several scenes; `/moe` lists them and `/moe <scene>` switches. The choice is kept for new sessions.

Scenes: **`chibi-library`**, **`reading-library`** (Claude-chan holding a book in a warm reading room), **`sunflower-field`** (a path through a sunflower field, sunset by day, moon and fireflies by night) and **`datacenter`** (an aisle of black server racks with gold trim, spinning fans and blinking lights). Each is light enough that the app's draw-time check never holds it still.

The first scene, **`chibi-library`**, is a cosy library. A chibi Claude-chan in the corner blinks slowly while her hair, ribbons and tassel sway. Light mode shows day; dark mode shows night, with a moon and a lamp. Three pixel Clawds can be added too. They are Anthropic's artwork, so this repository doesn't ship them: a script copies them from the Claude desktop app installed on your own computer. See [INSTALL.md](INSTALL.md); the quickest way is to ask your Claude to follow it.

The character design is by ZipZipPipe (胖次狐), used under CC BY-NC-SA 4.0, and the art in this repository is licensed the same way. The Clawds are not included and not covered by that licence. This project is unofficial and not affiliated with Anthropic.
