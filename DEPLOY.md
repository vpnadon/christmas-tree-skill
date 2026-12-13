# 在 Codex 安装并使用

在本机 Codex 输入框粘贴整行并发送。

```text
$skill-installer 请从 https://github.com/vpnadon/christmas-tree-skill 安装仓库根目录的技能，路径为 .，安装名为 christmas-tree（--path . --name christmas-tree）。
```

安装完成后，下一条消息只需输入 **生成圣诞树**。默认会打开本机浏览器。若未识别，重启 Codex 并输入 `$christmas-tree 生成圣诞树`。若出现安装或浏览器权限提示，请按需授权。仅访问 GitHub 网页不会自动安装。

以下为手动安装和开发部署说明。已经通过对话安装的用户无需重复安装。


## 手动安装与部署

| 目标 | 选择 |
| --- | --- |
| 打开现成的圣诞树 | 下载 ZIP，解压后双击 `examples/tree.html` |
| 在 Codex 中反复调用 | 按第 1 节安装技能 |
| 制作自己的离线贺卡 | 按第 2 节运行 Python |
| 通过网址分享 | 按第 3 节发布静态网页 |

## 1. 安装到 Codex

需要 Git 和 Python 3.9+。生成贺卡无需安装第三方包或配置 API 密钥。Windows PowerShell 示例使用 Codex 的个人技能目录。

```powershell
git --version
python --version
$skills = Join-Path $HOME ".agents/skills"
New-Item -ItemType Directory -Force -Path $skills | Out-Null
git clone https://github.com/vpnadon/christmas-tree-skill.git "$skills/christmas-tree"
Set-Location "$skills/christmas-tree"
```

macOS 或 Linux 可使用以下命令，后续将 python 换成 python3。

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/vpnadon/christmas-tree-skill.git ~/.agents/skills/christmas-tree
cd ~/.agents/skills/christmas-tree
```

没有 Git 时，可在仓库首页选择 **Code → Download ZIP**，解压后把包含 SKILL.md 的那层目录命名为 christmas-tree，放到用户主目录的 .agents/skills 中。若已经在 .codex/skills/christmas-tree 安装过同名技能，请更新原副本，避免重复安装。

新开 Codex 会话，输入 `$christmas-tree 生成一棵冰雪蓝圣诞树`。若未识别，请重启 Codex，检查 SKILL.md 是否直接位于 christmas-tree 目录下。通过 Git 安装的用户可在技能目录运行 `git pull --ff-only` 更新。

参考 [Codex Skills 官方文档](https://developers.openai.com/codex/skills/)。

## 2. 生成、定制和验收

进入含有 SKILL.md 的目录。已有本地项目的 Windows 用户可直接执行以下命令。

```powershell
Set-Location "D:\Skills\christmas-tree-skill"
python scripts/generate.py output/default.html
```

若从第 1 节安装，保持在刚才的安装目录，只运行第二行。自定义时先把照片和音频放入项目下的 private 文件夹，按实际文件名修改命令。

```powershell
python scripts/generate.py output/gift.html --theme rose --title "给小雨" --message "愿你岁岁平安" --message "明年一起看雪" --photo "private/合影.jpg" --music "private/冬日.mp3"
```

| 参数 | 用法 |
| --- | --- |
| --theme | classic 默认红金、ice 冰雪蓝、rose 玫瑰粉 |
| --title、--message | 设置标题和祝福。重复 --message 可依次展示多条 |
| --photo | 每张图写一次，支持 JPG、PNG、WebP。少于 4 张自动补齐，最多 12 张 |
| --music | MP3 或 WAV。省略时播放内置音乐盒旋律 |
| --colors | 依次提供四个带引号的 #RRGGBB 色值，设置松枝、灯光、底色和彩球 |
| --no-snow、--still | 分别关闭雪花、初始暂停动画 |
| --no-open | 只生成文件，适用于无桌面的构建环境 |
| --force | 明确需要替换已有 HTML 时使用 |

生成后浏览器自动打开。若没有打开，请双击终端打印的文件路径对应的 HTML。断网刷新后应能看到居中的树和照片。拖动树，点击照片或礼物，确认祝福可见。若没有声音，请点音乐按钮并检查标签页静音状态。系统开启减少动态效果时，可点播放恢复动画。

网页中的「定制」和「照片」只改变当前页面。要保存修改，请使用对应参数再次生成。发送时只需发送生成的 HTML 文件。请先确认收件人可以访问所有素材，包括照片的原始元数据。

## 3. 部署静态网页

### GitHub Pages

以下步骤发布仓库自带的示例。仓库管理员需要单独启用 Pages。发布前确认仓库和页面内容都适合公开。

1. 打开仓库 **Settings → Pages**。
2. 在 **Build and deployment** 下将 **Source** 设为 **Deploy from a branch**。
3. 选择 **main** 分支和 **/ (root)**，点击 **Save**。
4. 在 **Actions** 中等待 Pages 构建成功。以 Pages 设置页显示的站点地址为准，在地址末尾加上 `examples/tree.html`。默认地址为 [圣诞树示例](https://vpnadon.github.io/christmas-tree-skill/examples/tree.html)。
5. 在无痕窗口打开完整地址并测试照片、音乐和触控。若首页展示说明，请检查链接是否包含 examples/tree.html。

参考 [GitHub Pages 发布源配置](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)。

### 其他静态托管服务

```powershell
python scripts/generate.py output/index.html --no-open
```

只上传生成的 index.html 到站点发布目录，避免上传 private、虚拟环境或整个开发目录。服务器按 UTF-8 的 text/html 返回文件即可。无需 Python 后端。发布新版本后检查浏览器缓存。

## 4. 开发者回归测试

安装桌面版 Microsoft Edge，在项目根目录运行以下命令。Playwright 仅供测试使用。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install playwright
.\.venv\Scripts\python.exe scripts/validate.py
```

测试读取 examples/tree.html，正常时会打印 1280 OK 和 390 OK。修改模板后先确认示例没有个人素材，再运行 `python scripts/generate.py examples/tree.html --no-open --force` 重新生成默认示例。

