# Figma 桌面操作与交付

## 项目目录和插件清单

项目里通常保留少量独立文件。

```text
figma/
  manifest.json
  plugin.js
  code.js
```

`plugin.js` 为实际生成逻辑。有独立素材时，`code.js` 是包含素材的构建产物。没有打包需求时，清单可直接指向源文件。以下字段适用于只在 Figma Design 运行、素材全来自现有文件或本地打包的插件。

```json
{
  "name": "项目名 · 画板名",
  "id": "<Figma 分配给该开发插件的 ID>",
  "api": "1.0.0",
  "main": "code.js",
  "editorType": ["figma"],
  "documentAccess": "dynamic-page",
  "networkAccess": { "allowedDomains": ["none"] }
}
```

已有项目插件沿用其清单 ID。需要新 ID 时，可以在 Figma 桌面端通过 `Plugins → Development → New plugin` 创建项目开发插件，保留生成清单中的 ID 再更新入口。示例中的占位值需要替换。运行本地插件也需要有权编辑当前文件。[Plugin Manifest](https://developers.figma.com/docs/plugins/manifest/) · [Plugin Quickstart](https://developers.figma.com/docs/plugins/plugin-quickstart-guide/)

## 本地素材打包

可以用技能里的脚本把文件内容打包进 `code.js`。SVG 保留文本，PNG 或 JPEG 使用 Base64。每个素材使用唯一键。脚本不运行插件，也不改 Figma 文件。

```text
python <技能目录>/scripts/bundle_plugin.py --source figma/plugin.js --output figma/code.js --asset "hero=assets/hero.png" --asset "chevron=assets/chevron.svg"
node --check figma/code.js
```

脚本仅使用 Python 标准库。允许有空格的路径，给整个 `键=路径` 加引号。PNG 适合透明素材，照片可用 JPEG。WebP 等其他格式请先转成 Figma 支持的格式。每次更新打包素材或插件源码后，重新执行打包。

## 桌面操作

1. 打开有编辑权的 Figma Design 文件。在文件可见且前台时确认文件名和目标页面。若环境间存在多个浏览器或桌面窗口，按界面中可见的文件标识核对。
2. 打开 `Figma 菜单 → Plugins → Development → Import plugin from manifest…`。在文件选择器选择项目的 `manifest.json`。清单已经在 Development 菜单中注册时，可直接进入下一步。
3. 从同一 Development 菜单或 Actions 的开发插件列表，按项目插件名运行。插件以当前文件为目标。记录生成后的页面和画板名。若运行失败，查看提示或开发控制台，先确认有无半成品，再针对该次生成的内容修复。
4. 放大查看主要画板，实际进入 Prototype 验证滚动或点击。使用 `File → Save local copy…` 保存 `.fig`。核对输出文件存在且大小合理，必要时检查 Figma 原生归档内的 `canvas.fig` 和 ZIP 完整性。归档结构检查不代表已重新导入验证。
5. 区分本地与云端。桌面端若提示更改保存在本地、等待重新连接，以已保存的 `.fig` 交付，并注明云同步待确认。使用此流程无需通过 MCP 二次读取来证明桌面文件已生成。只有用户确实需要云端稿时才另行核对云同步。

插件使用 Figma 编辑器中的 Plugin API。独立的 REST 或 MCP 请求按各自的调用政策执行。使用本地插件不代表文件自动上传成功。[Figma 插件运行机制](https://developers.figma.com/docs/plugins/how-plugins-run/) · [MCP 额度](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)
