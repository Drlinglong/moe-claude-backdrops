# Chibi Library · Claude 桌面端背景主题

给 Claude 桌面端（Code 标签页）用的一套背景主题：暖色调的小书房，左下角的 Q 版 Claude 娘会眨眼，发丝、缎带和流苏随风轻摆。浅色模式是白天，深色模式是夜晚：窗外有月亮，房间里亮着一盏灯。

还可以选择加上三只像素小螃蟹 Clawd：
- 书桌上一只，会走来走去、挥手、敲电脑、跳舞；
- 左上角搁板上一只，在冥想；
- 窗帘杆上吊着一只，在看月亮。

Clawd 是 Anthropic 的美术素材，本仓库**不附带**。安装时由一个脚本从你自己电脑上的 Claude 桌面端里提取出来，见 [INSTALL.md](INSTALL.md)。

| 浅色 | 深色 |
| --- | --- |
| ![light](docs/preview-light.png) | ![dark](docs/preview-dark.png) |

*（预览图不含 Clawd）*

## 安装

**最简单：直接把下面这段话发给你的 Claude**（桌面端 Code 标签页里），它会帮你装好，连小螃蟹一起：

> 请按 https://github.com/Drlinglong/claude-chibi-library/blob/main/INSTALL.md 里“让 Claude 帮你装”一节的步骤，帮我安装 chibi-library 背景主题，包括 Clawd。

手动安装，或者只装不带小螃蟹的版本，见 [INSTALL.md](INSTALL.md)。

## 特点

- 纯矢量 SVG 加 CSS 动画，整个场景不到 6 万字符，不用图片，也不联网。
- 按窗口比例分三层钉住：人物钉在左下角，搁板钉在左上角，房间和书桌靠右。2K、4K、宽屏，开不开侧栏，都不会把谁挤出屏幕。
- 系统开启“减少动态效果”时，画面会静止，静止时也是完整的一幅画。
- 每一处摆动都绕着自己的支点转，被挡住的部分也画全了，所以甩开时底下不会露空。

## 致谢与许可

- **角色设定**：Claude 娘形象来自 **ZipZipPipe（胖次狐）**（https://space.bilibili.com/4168597），
  以 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可二次创作。
  参考设定图：[lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets)。
- **本仓库的美术**（场景、Q 版头像 `art/chibi-head.svg`）是上述形象的衍生作品，同样以
  **CC BY-NC-SA 4.0** 发布：须署名、不可商用、以相同方式共享。见 [LICENSE.md](LICENSE.md)。
- **Clawd**：Anthropic 的素材，不在本仓库中，也不受上述许可约束。提取脚本只在你自己的电脑上读取你已安装的桌面端，提取结果也只留在你本机。请不要把加了 Clawd 的 `scene.ts` 再公开分发。
- `plugins/chibi-library/hooks/make-colors.js` 来自 Claude 桌面端的 mod 工具包，按其说明原样附带。
- 制作：玲珑（Drlinglong）与 Claude；Q 版头像的分层矢量稿由 Codex（gpt-6.2-astra）手绘。

本项目与 Anthropic 无关，非官方。

---

## English

A cosy library backdrop for the Claude desktop app (Code tab). A chibi Claude-chan sits in the corner: she blinks, and her hair, ribbons and tassel sway. Light mode shows day, dark mode shows night with a moon and a lamp.

You can also add three pixel Clawds. One walks, waves and types on the desk, one meditates on the shelf, and one dangles from the curtain rod. They are Anthropic's artwork, so this repository doesn't ship them. A script copies them from the Claude desktop app installed on your own computer. See [INSTALL.md](INSTALL.md); the quickest way is to ask your Claude to follow it.

The character design is by ZipZipPipe (胖次狐) and is used under CC BY-NC-SA 4.0. The art in this repository is licensed the same way. The Clawds are not included and are not covered by that licence. This project is unofficial and not affiliated with Anthropic.
