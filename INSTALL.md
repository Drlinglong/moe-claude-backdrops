# 安装指南 / Install

需要：Claude 桌面端，并且有 Code 标签页（主题 mod 只在桌面端生效）。

主题插件之间会互相覆盖。装这个之前，请先停用其他主题类插件。

有三种装法：

| 装法 | 小螃蟹 | 适合 |
| --- | --- | --- |
| A. 让 Claude 帮你装 | 有 | 大多数人 |
| B. 手动装，带小螃蟹 | 有 | 想自己动手 |
| C. 只装场景 | 没有 | 不想跑脚本 |

---

## A. 让 Claude 帮你装

在桌面端 Code 标签页开一个会话，把下面整段发给 Claude：

> 请帮我安装 moe-backdrops 背景主题，包括 Clawd 小螃蟹。按 https://github.com/Drlinglong/moe-claude-backdrops/blob/main/INSTALL.md 里 “Steps for Claude” 一节的步骤做，遇到需要装软件或停用其他插件的地方先问我。

### Steps for Claude

You are installing a backdrop theme for the user's Claude desktop app. The Clawd sprites are
Anthropic's artwork. They are not in this repository. `clawds/add_clawds.py` copies them from the
desktop app installed on this computer into the local copy of the plugin. Keep the result on this
machine: don't commit it, upload it, or share it.

1. **Python.** Check `python --version` or `python3 --version`; the script needs Python 3.8+ and uses
   only the standard library. If Python is missing, ask the user before installing it (Windows:
   `winget install Python.Python.3.12`; macOS: `brew install python` or python.org).
2. **Get the repository** into a permanent folder the user agrees to, for example
   `~/Documents/claude-mods/moe-claude-backdrops` (Windows: `%USERPROFILE%\Documents\claude-mods\moe-claude-backdrops`).
   The plugin is loaded from this folder, so it must not be moved or deleted later.
   Use `git clone https://github.com/Drlinglong/moe-claude-backdrops.git <folder>`, or without git,
   download and unzip `https://github.com/Drlinglong/moe-claude-backdrops/archive/refs/heads/main.zip`.
   Read `clawds/add_clawds.py` before running it. It only reads the desktop app's `app.asar` and
   writes `plugins/moe-backdrops/hooks/scenes/chibi-library.ts` in this folder.
3. **Add the Clawds.** In that folder run `python clawds/add_clawds.py --check`, then
   `python clawds/add_clawds.py`. It finds the app by itself on Windows (Store and installer
   versions) and macOS. If it can't, find the app's `app.asar` and pass `--asar <path>`.
   - Windows (Store): `(Get-AppxPackage -Name "*Claude*").InstallLocation` + `\app\resources\app.asar`
   - Windows (installer): `%LOCALAPPDATA%\AnthropicClaude\app-*\resources\app.asar`
   - macOS: `/Applications/Claude.app/Contents/Resources/app.asar`

   If it says the sprites are missing, the app version has changed its Clawd engine. Tell the
   user, and install without Clawds by skipping this step.
4. **Other themes.** Run `claude plugin list`. If another theme or backdrop plugin is enabled, ask the
   user whether to disable it, because only one theme can be active.
5. **Install** from the local folder:
   ```
   claude plugin marketplace add "<folder>"
   claude plugin install moe-backdrops@moe-claude-backdrops
   ```
   If the command-line `claude` reports that the plugin failed to load, it may be too old to know
   theme mods. Run `claude update`, or use the newer `claude` that ships with the desktop app, then
   check again with `claude plugin list`.
6. **Tell the user** to fully quit the desktop app (from the tray or menu bar icon, not just the
   window) and reopen it, then start a new session. Also tell them the folder location, and the
   commands to remove the theme (see Uninstall below).

---

## B. 手动装，带小螃蟹

1. 把仓库放到一个以后不会动的文件夹，比如 `文档\claude-mods\moe-claude-backdrops`。可以用 `git clone`，也可以下载 ZIP 解压。
2. 在这个文件夹里运行：
   ```powershell
   python clawds/add_clawds.py
   ```
   需要 Python 3.8 以上，不用另装任何库。脚本会自动找到你电脑上的 Claude 桌面端，从里面取出小螃蟹动画，写进插件。整个过程不联网，结果只留在你本机。
3. 安装（把路径换成你的文件夹）：
   ```powershell
   claude plugin marketplace add "C:\Users\你\Documents\claude-mods\moe-claude-backdrops"
   ```
   ```powershell
   claude plugin install moe-backdrops@moe-claude-backdrops
   ```
4. 从托盘图标彻底退出桌面端，再重新打开，新开一个会话。

## C. 只装场景，不带小螃蟹

```powershell
claude plugin marketplace add Drlinglong/moe-claude-backdrops
```
```powershell
claude plugin install moe-backdrops@moe-claude-backdrops
```

彻底退出桌面端，重开即可。以后想加小螃蟹，按 B 的步骤从本地文件夹重装。

---

## 更新

- **装法 A、B**：在文件夹里运行 `git pull`，或者重新下载覆盖。然后再跑一次 `python clawds/add_clawds.py`，再运行：
  ```powershell
  claude plugin marketplace update moe-claude-backdrops
  ```
- **装法 C**：只需运行上面这条 `marketplace update`。

## 卸载

```powershell
claude plugin uninstall moe-backdrops@moe-claude-backdrops
```
```powershell
claude plugin marketplace remove moe-claude-backdrops
```

如果只想去掉小螃蟹，保留场景，运行 `python clawds/add_clawds.py --remove`。

## 常见问题

- **装完看不到背景**：确认已经从托盘彻底退出过桌面端，确认没有别的主题插件同时启用，再运行 `claude plugin list` 看它是否显示已启用。
- **提示“加载失败”**：多半是命令行里的 `claude` 版本太旧，不认识主题 mod。先运行 `claude update`。
- **画面不动**：系统开了“减少动态效果”时，动画会停下，这是正常的。
- **人物或小螃蟹被对话栏挡住**：布局是按“右侧栏常开”调的。窗口特别窄时，书桌左端可能被对话栏遮住一部分。
