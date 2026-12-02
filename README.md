# Figma 桌面原生设计 · Codex Skill

使用自写 Figma 桌面开发插件，把设计规格和独立素材生成可编辑的 Figma 页面。支持复用原文件里的组件与变体，导出 PNG 和本地 `.fig`。

A Codex skill for creating editable Figma Design pages with a local desktop development plugin.

## 安装

在 Codex 中发送下面这句话。

> 用 $skill-installer 安装 https://github.com/pbl191/figma-local-plugin-design/tree/main/skills/figma-local-plugin-design

也可以从本仓库复制 [技能文件夹](skills/figma-local-plugin-design)到 Codex 的 `skills` 目录，再启动一个新任务。

## 使用

> 用 $figma-local-plugin-design 在这个 Figma 文件里制作 390px 的个人中心页面。复用已有底栏组件，保留可编辑的文字、变体和 Auto Layout，并导出本地 .fig。

## 使用条件

- **Figma 桌面端和编辑权限。** 在 Windows 或 macOS 上打开有编辑权限的 Figma Design 文件，注册并运行项目的开发插件。[Figma 桌面端](https://help.figma.com/hc/en-us/articles/5601429983767-Guide-to-the-Figma-desktop-app) · [Figma 插件快速入门](https://developers.figma.com/docs/plugins/plugin-quickstart-guide/)
- **本地文件访问。** 智能体需要能读取设计规格和素材，并在工作区写出 `manifest.json` 和 JavaScript 入口。若使用附带的素材打包脚本，需要 Python 3。Node.js 可用于 `node --check` 语法检查。
- **桌面执行能力。** 智能体能控制 Figma 桌面端时，可以完成导入、运行、验证和导出。只有终端或云端工作区时，它可以生成插件包，由使用者下载到本机，在 Figma 桌面端运行。
- **Figma MCP 额度。** 此制作流程在编辑器内使用 Plugin API，安装或运行本地开发插件无需配置 Figma MCP，也不占 Starter 的 MCP 调用次数。[Figma 插件运行机制](https://developers.figma.com/docs/plugins/how-plugins-run/) · [Figma MCP 调用额度](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)

## 在其他智能体中使用

技能的核心使用通用的 `SKILL.md` 格式。请复制完整的 [`figma-local-plugin-design` 目录](skills/figma-local-plugin-design)，连同 `references/` 和 `scripts/`。其中 `agents/openai.yaml` 用于 Codex 的展示和调用入口。[Agent Skills 规范](https://agentskills.io/specification)

| 智能体 | 项目级放置位置 | 调用方式 |
| --- | --- | --- |
| Codex | 使用上面的 `$skill-installer` | `$figma-local-plugin-design`。 |
| Claude Code | `.claude/skills/figma-local-plugin-design/` | `/figma-local-plugin-design`。[Claude Code 文档](https://code.claude.com/docs/en/skills) |
| Cursor | `.cursor/skills/figma-local-plugin-design/` | 在 Agent Chat 输入 `/`，选择该技能。[Cursor 文档](https://cursor.com/docs/skills) |
| GitHub Copilot（VS Code） | `.github/skills/figma-local-plugin-design/` | 在 Chat 中输入 `/`，选择该技能。[VS Code 文档](https://code.visualstudio.com/docs/agent-customization/agent-skills) |

其他支持 Agent Skills 的平台可以使用其各自的技能目录。没有自动加载功能时，可让智能体先读取 `SKILL.md`，再按需读取引用文档并生成项目插件。在 Codex 与 Figma 桌面端已完成实跑。上表其他客户端的安装方式依据其官方文档，端到端的桌面操作取决于所在环境的工具与权限。

## 图片案例

**Field Notes** 是一个虚构的移动端手记应用。下面两张图由本地开发插件生成原生 Figma 画板，再从 Figma 桌面端导出。

### 完整页面

390px 逻辑宽度，展示原生文本、周视图 Auto Layout、矢量插画和复用的手记列表组件。

<a href="docs/images/field-notes-page.png"><img src="docs/images/field-notes-page.png" width="320" alt="Field Notes 移动端页面，含每日提示、周进度和最近手记"></a>

### 组件状态

同一个手记行组件的 Default 与 Saved 两个变体，分别显示线框和填充书签。

<a href="docs/images/field-notes-components.png"><img src="docs/images/field-notes-components.png" width="720" alt="Field Notes 手记行组件的默认和已收藏状态对照"></a>

## 源文件

- [技能入口](skills/figma-local-plugin-design/SKILL.md)包含制作、复用和验收流程。
- [桌面操作与交付](skills/figma-local-plugin-design/references/desktop-workflow.md)说明怎样注册开发插件和导出源文件。
- [Plugin API 写法](skills/figma-local-plugin-design/references/plugin-api-patterns.md)包含 Auto Layout、组件属性和滚动容器的示例。
- [素材打包脚本](skills/figma-local-plugin-design/scripts/bundle_plugin.py)使用 Python 标准库，将 SVG、PNG 和 JPEG 同插件入口一起打包。

[MIT License](LICENSE)
