# Christmas Tree Skill · 交互式圣诞树

用一句祝福、几张照片生成一份可离线分享的圣诞贺卡。网页使用 Canvas 绘制旋转的三维松枝，包含雪夜村庄、飘雪、音乐盒和可点击的照片挂件。

![桌面预览](examples/check.png)

[安装与部署指南](DEPLOY.md) · [手机预览](examples/mobile.png) · [技能说明](SKILL.md)

## 快速体验

下载仓库 ZIP，解压后双击 `examples/tree.html`。拖动旋转，滚轮或双指缩放，双击空白复位。点击照片、彩球或礼物查看祝福。浏览器阻止声音时点击「开启音乐」。

## 生成自己的贺卡

安装 Python 3.9 或更高版本，在项目根目录运行以下命令。生成器仅使用标准库，完成后自动打开默认浏览器。

```powershell
python scripts/generate.py output/card.html --theme ice --title "圣诞快乐" --message "愿我们明年一起看雪。"
```

安装技能后也可以在 Codex 中输入以下请求。

> $christmas-tree 用我上传的两张照片制作玫瑰粉圣诞树，祝福语写“愿你平安喜乐”。

网页内修改只在当前页面有效。要让收件人看到你的定制内容，请用生成器嵌入素材后发送 HTML。**照片、音乐及其原始元数据可被提取**，请勿把私人贺卡提交到公开仓库。

