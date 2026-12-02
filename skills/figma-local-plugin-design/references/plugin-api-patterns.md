# Plugin API 写法和兼容要点

适用于注册后在 Figma Design 桌面编辑器里执行的 JavaScript。 `figma` 由编辑器提供。按需查询 [Figma Plugin API](https://developers.figma.com/docs/plugins/api/api-reference/) 的节点签名。

## 在第一次写入前

- 解析目标页面和主件。清单采用 `documentAccess: "dynamic-page"` 时，跨页查询前按需使用 `page.loadAsync()` 或 `figma.loadAllPagesAsync()`。使用 `figma.setCurrentPageAsync(page)` 切换页面，使用 `figma.getNodeByIdAsync(id)` 读取已知节点。
- 根据 `figma.listAvailableFontsAsync()` 选择文档可用字体。按实际文字字重执行 `figma.loadFontAsync(font)`，再写入字体和 `characters`。明显的替代字体在验收时记录。已有文本包含多种字体时，先加载将被修改范围使用的每种字体。
- 为本次生成的独立画板标记插件数据，例如 `frame.setPluginData("design-task", taskKey)`。重跑按任务标记精确复用或修复。失败后先观察画布，修复范围限定在可确定属于本次运行的内容。分区放置的主件也应作可追踪命名。

## 可编辑的基础结构

```js
const frame = figma.createFrame();
frame.name = "页面 / 默认状态";
frame.resize(390, 640);
frame.layoutMode = "VERTICAL";
frame.primaryAxisSizingMode = "FIXED";
frame.counterAxisSizingMode = "FIXED";
frame.paddingLeft = frame.paddingRight = 16;
frame.paddingTop = frame.paddingBottom = 16;
frame.itemSpacing = 12;

const title = figma.createText();
const font = { family: "Inter", style: "Semi Bold" };
await figma.loadFontAsync(font);
frame.appendChild(title);
title.fontName = font;
title.fontSize = 24;
title.characters = "Profile";
```

- 重复单元格、按钮和导航用 Component + Instance。跨状态的可编辑差异使用变体或公开的组件属性。复用正式组件时，定位明确的主件与变体并调用 `component.createInstance()`；调整实例属性时保留主件关联。
- Auto Layout 下的填充宽度、绝对定位等依赖父级和节点类型。先把节点加入正确父级，再设置 `layoutSizingHorizontal` 或在支持的父级下设置 `layoutPositioning = "ABSOLUTE"`。独立的装饰图层可覆盖前景，交互原型的可点击层需避开装饰遮挡。
- 将多个组件组合成变体后，给每个变体分配独立坐标和间距，便于审阅。若多条文案必须随变体独立变化，保留各主件的文本，或给实例明确覆写实际的文本属性 ID。避免不同变体错误共享同一个文本默认值。检查已有实例是否仍继承旧值。
- 改动组件属性引用时，以当前对象为基础更新字段。解绑某项时删除对应键，写回对象。当映射为空时写回 `{}`，避免把整个映射设置成 `null`。

## 本地矢量和位图

使用技能的打包脚本时，素材来自全局常量 `LOCAL_DESIGN_ASSETS`。

```js
const icon = figma.createNodeFromSvg(LOCAL_DESIGN_ASSETS.chevron.svg);
icon.name = "箭头";
frame.appendChild(icon);

const asset = LOCAL_DESIGN_ASSETS.hero;
const image = figma.createImage(figma.base64Decode(asset.base64));
const photo = figma.createRectangle();
photo.name = "封面素材";
photo.resize(160, 100);
photo.fills = [{ type: "IMAGE", imageHash: image.hash, scaleMode: "FILL" }];
frame.appendChild(photo);
```

- 构建时为本地图像准备合适的透明 PNG 或照片 JPEG。渲染时分别检查背景透明、比例与裁切。
- SVG 导入后验收渐变、描边和剪裁。需要修改的文字用独立 TextNode。背景、徽章、图标与文本各自分层，便于编辑和状态切换。
- 单一品牌素材在一份文档多次使用时，尽量复用组件实例或同一图像哈希。

## 滚动与实跑

- 长页设计需要固定栏时，可以在尺寸固定的外框内放置同宽同高、开启 `clipsContent` 的滚动子框，将内容长页放进子框，将固定栏作为滚动子框的同级元素放置。设置 `scrollFrame.overflowDirection = "VERTICAL"`。横向滚动对应 `"HORIZONTAL"`。给长页末尾留出固定栏及设备安全区所需空间。
- 如需原型反应，使用当前 API 中与动态页访问兼容的方法，例如 `setReactionsAsync`，在 Figma 的 Present 中实际验证。若滚动框只包住可见视口但内容未超出，演示时不会产生滚动。
- `node --check` 只验证 JavaScript 语法。实跑后选中代表性的文字、实例和组件，检查是否可编辑、有主件关联，以及默认状态和替代状态是否都渲染准确。
- 异步入口应等待生成和验证完成再调用 `figma.closePlugin()`。失败提示应包含具体异常。需要重新运行时保留可定位的画板名和任务标记。

[FrameNode API](https://developers.figma.com/docs/plugins/api/FrameNode/) · [Plugin API Reference](https://developers.figma.com/docs/plugins/api/api-reference/)
