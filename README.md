# Figma 桌面原生设计 · Codex Skill

使用自写 Figma 桌面开发插件，把设计规格和独立素材生成可编辑的 Figma 页面。支持复用原文件里的组件与变体，导出 PNG 和本地 `.fig`。

A Codex skill for creating editable Figma Design pages with a local desktop development plugin.

## 安装

在 Codex 中发送下面这句话。

> 用 $skill-installer 安装 https://github.com/pbl191/figma-local-plugin-design/tree/main/skills/figma-local-plugin-design

也可以从本仓库复制 [技能文件夹](skills/figma-local-plugin-design)到 Codex 的 `skills` 目录，再启动一个新任务。

## 使用

> 用 $figma-local-plugin-design 在这个 Figma 文件里制作 390px 的个人中心页面。复用已有底栏组件，保留可编辑的文字、变体和 Auto Layout，并导出本地 .fig。

实际运行需要 Figma 桌面端和目标文件的编辑权限。技能会在目标文件中通过原生 Plugin API 创建图层。这个制作流程不占 Figma Starter 的 MCP 调用次数。[Figma 插件运行机制](https://developers.figma.com/docs/plugins/how-plugins-run/) · [MCP 调用额度](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)

## 源文件

- [技能入口](skills/figma-local-plugin-design/SKILL.md)包含制作、复用和验收流程。
- [桌面操作与交付](skills/figma-local-plugin-design/references/desktop-workflow.md)说明怎样注册开发插件和导出源文件。
- [Plugin API 写法](skills/figma-local-plugin-design/references/plugin-api-patterns.md)包含 Auto Layout、组件属性和滚动容器的示例。
- [素材打包脚本](skills/figma-local-plugin-design/scripts/bundle_plugin.py)使用 Python 标准库，将 SVG、PNG 和 JPEG 同插件入口一起打包。

[MIT License](LICENSE)
