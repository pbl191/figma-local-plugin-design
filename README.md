# Figma 桌面原生设计 · Agent Skill

**把页面需求交给智能体，让它写一个 Figma 插件。插件在桌面版 Figma 里运行，把页面画成可编辑的图层。**

这个仓库随附的是智能体能读的制作说明、Plugin API 示例和可选的素材打包脚本。每次任务要运行的插件，由智能体根据你给的需求和 Figma 文件生成。

## 一次使用是怎么走的

1. **给需求。** 告诉智能体要做什么页面、有哪些模块、从哪份 Figma 文件复用组件。可以一起给参考图、品牌素材或画板尺寸。
2. **生成插件。** 智能体写出 `manifest.json` 和 JavaScript 入口。清单告诉 Figma 要运行哪个文件，JavaScript 决定要在画布上创建哪些图层。
3. **在 Figma 里运行。** 打开有编辑权限的目标文件，从 **Plugins → Development → Import plugin from manifest** 导入清单，再从同一菜单运行插件。有桌面操作能力的智能体可以代做这一步。[详细的桌面操作](skills/figma-local-plugin-design/references/desktop-workflow.md)
4. **检查并交付。** 在画布上确认文字、图片、间距及组件实例。根据需要导出 PNG，或用 **Save local copy** 保存可编辑的 `.fig`。

## 适合做什么

- 从页面需求、参考图或现有网页规格制作可编辑的 Figma 画板。
- 在已有 Figma 文件中加页面，直接复用原有的导航、卡片或设计变量。
- 同时制作默认、选中、收藏等状态，交付组件变体和预览图。

这个流程以制作页面和组件为主。设计转代码、批量提取 Token、可访问性审计或 JSON 导出，可以按任务另写脚本或选用对应工具。

## 与 Figma MCP 的区别

| 方式 | 智能体怎么和 Figma 配合 |
| --- | --- |
| 本技能 | 智能体生成本地插件文件，Figma 编辑器通过内置 Plugin API 在当前文件里执行。这个流程无需配置 MCP 连接、常驻桥接服务或 Figma REST API 密钥。 |
| 官方 Figma MCP | 智能体连接已配置的 MCP 服务，调用该服务提供的工具，例如读取设计上下文，或在受支持的环境里写入画布。官方提供远程与桌面两种服务，具体能力和额度按官方规则。 |

本地插件运行不计入 Figma Starter 的 MCP 调用次数。Figma 文件能否打开、编辑和同步，仍取决于你的账号权限和桌面端状态。[Figma 插件运行机制](https://developers.figma.com/docs/plugins/how-plugins-run/) · [官方 Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) · [MCP 调用额度](https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/)

## 安装

在 Codex 中发送下面这句话。

> 用 $skill-installer 安装 https://github.com/pbl191/figma-local-plugin-design/tree/main/skills/figma-local-plugin-design

也可以从本仓库复制 [技能文件夹](skills/figma-local-plugin-design)到 Codex 的 `skills` 目录，再启动一个新任务。

## 使用

> 用 $figma-local-plugin-design 在这个 Figma 文件里按我的设计规格制作页面。根据需求设置画板尺寸，复用已有组件，保留可编辑图层，并导出本地 .fig。

## 使用条件

- **Figma 桌面端和编辑权限。** 在 Windows 或 macOS 上打开有编辑权限的 Figma Design 文件，注册并运行项目的开发插件。[Figma 桌面端](https://help.figma.com/hc/en-us/articles/5601429983767-Guide-to-the-Figma-desktop-app) · [Figma 插件快速入门](https://developers.figma.com/docs/plugins/plugin-quickstart-guide/)
- **本地文件访问。** 智能体需要能读取设计规格和素材，并在工作区写出 `manifest.json` 和 JavaScript 入口。若使用附带的素材打包脚本，需要 Python 3。Node.js 可用于 `node --check` 语法检查。
- **桌面执行能力。** 智能体能控制 Figma 桌面端时，可以完成导入、运行、验证和导出。只有终端或云端工作区时，它可以生成插件包，由使用者下载到本机，在 Figma 桌面端运行。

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
