---
name: christmas-tree
description: 当用户输入「生成圣诞树」「打开圣诞树」「给我一棵圣诞树」时直接使用，自动在本机浏览器展示。生成可离线打开的交互式 3D 圣诞树网页、个性化圣诞贺卡或动态圣诞祝福。Use for interactive Christmas tree HTML with rotating branches, ornaments, snow, photo ornaments, music, touch gestures and gifts.
---

# 生成 3D 圣诞树

## 直接触发

用户说「生成圣诞树」「给我一棵圣诞树」「打开圣诞树」或仅调用本技能时，直接执行，无需用户提供参数或运行命令。

- 无定制要求时，将技能目录内的 examples/tree.html 复制到当前工作区，命名为 christmas-tree.html。已有同名文件时使用新的编号，保留旧文件。立即用系统默认浏览器打开副本，交付可点击的绝对路径后结束。此路径不需要 Python。
- Windows 使用 Start-Process -FilePath 加副本的绝对路径，macOS 使用 open，Linux 桌面使用 xdg-open。需要桌面权限时按宿主要求申请。用户要求不打开时跳过。无法打开浏览器时说明原因并提供文件链接。
- 有自定义标题、照片、祝福、主题或音乐等要求时走下方生成器流程。生成器会自行打开浏览器，避免重复打开。

## 定制生成

从用户描述提取标题、祝福语、配色和动效。未指定时使用经典红金、飘雪和自动旋转。保留用户提供的祝福原文。

使用当前技能目录下的 scripts/generate.py，将独立 HTML 写到用户工作区。使用绝对脚本路径，以下示例从技能目录运行。

```powershell
python scripts/generate.py "圣诞快乐.html" --theme ice --title "小雨，圣诞快乐" --message "愿你今冬温暖。" --message "明年一起看雪吧。"
```

- 主题可选 classic、ice、rose。自定义时传入 --colors "#176b45" "#ffd700" "#071426" "#e63946"，依次代表松枝、灯光、夜空、彩球。
- 标题宜短。多条 --message 按点击顺序循环。--no-snow 关闭雪花，--still 初始暂停，仍可手动旋转。
- 默认保护已有文件。仅在明确要覆盖时使用 --force。
- 超出参数范围的视觉需求，在工作区副本中修改 assets/templates/base.html，保留 __CONFIG__ 注入点和离线运行能力。生成仅需 Python 3.9+ 标准库。

确认输出文件完整，条件允许时离线打开并检查旋转、照片、音乐、彩球祝福、礼物、手机布局和脚本错误。修改模板后可重新生成 examples/tree.html，使用装有 Playwright 和 Edge 的环境运行 python scripts/validate.py 测试默认示例。

交付 HTML 链接并说明拖动和点击方式。单指拖动旋转，双指或滚轮缩放，双击空白复位。默认动态飘雪，加载时自动尝试播放音乐，若受浏览器限制则首次点击启动，也可直接点音乐按钮。


## 照片与音乐

用户提供素材时，用重复的 --photo 嵌入最多 12 张 JPG、PNG 或 WebP，用 --music 嵌入循环播放的 MP3 或 WAV。示例：

```powershell
python scripts/generate.py card.html --photo "合影.jpg" --photo "雪景.png" --music "铃声.mp3"
```

素材会以原文件形式包含在 HTML 中，分享前提醒用户接收者可提取原文件及元数据。少于四张时自动用默认图补到四张，未提供素材时使用 assets/winter.png 中的四张冬日照片和内置循环音乐盒旋律。网页的照片按钮可以一次多选替换整组照片，点击挂件可看大图。页面选图只在本次打开期间有效，不会上传或写回文件。



## 自动预览

定制交付时使用生成器默认行为，写入成功后自动在系统浏览器打开 HTML。需要桌面权限时通过工具申请。测试、中间产物或用户明确要求不打开时才使用 --no-open。若浏览器启动失败，提供本地文件链接。浏览器可能限制有声播放，保留音乐按钮。
页面可用「定制」修改主题、标题和祝福语，用「照片」替换挂件。网页修改仅当次有效。

