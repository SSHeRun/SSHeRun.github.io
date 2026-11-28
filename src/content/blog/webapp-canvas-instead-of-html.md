---
title: '为什么你可能想用 Canvas 而不是 HTML 做 WebApp'
description: 'Google Docs、Sheets、Canva 和 Miro 把核心界面画在 Canvas 上，换来的是控制权。界面仍然像文档时，不该这么做。'
pubDate: '2026-08-26'
heroImage: '../../assets/cover-webapp-canvas-instead-of-html.jpg'
tags: ['工程', '设计', '效率']
lang: zh
---

## 核心观点

Canvas **不是** HTML 的更快替代品。它是更底层的渲染工具。你拿到更多控制权，也要自己扛起浏览器原本免费给你的那些能力。界面不再像一份文档，而像一块可以缩放、可以平移的场景时，Canvas 才值得选。

![空间画布与调度网格意象](../../assets/inline-webapp-canvas-instead-of-html-01.jpg)

## 大厂为什么这么干？

Google Docs 的文档区是 Canvas。Google Sheets 和 Excel 网页版的表格区也是。Canva 和 Miro 的画板同样如此。Hivekit 的调度界面，也是一块可以缩放、可以平移的 Canvas。

这些产品要在旗舰机上能用，也要在很弱的机器上能用。作者认为值得琢磨的一点是：他们把**本来该用 DOM 做的功能**，改用 Canvas 画了出来。

## Canvas 到底是什么？

Canvas 已经存在二十多年。它是 HTML 里的一块空白画布，用 JavaScript 来画。你可以用 `fillRect()` 这种高层接口，也可以用 `getImageData()` 去碰像素。

画出来的东西，本质上是一张**静态位图**。对习惯 DOM 的人来说，这意味着没有元素树帮你管布局，没有事件冒泡，也没有回流和重绘的管线替你消化设备差异。这些都要自己做。

![像素级绘制与图层叠加](../../assets/inline-webapp-canvas-instead-of-html-02.jpg)

## 为什么还要用？

- **速度。** 解析 HTML、建立 DOM、套上 CSS、再处理交互，都很重。复杂应用里，浏览器的负担会暴涨。一个「笨」的绘图接口，往往意味着更少的中间层，以及更高的帧率。
- **控制。** 无限白板、海量网格、可以缩放的工作区，你本来就要做虚拟滚动，或者动态增删节点。到了这一步，不如直接拥有整条渲染管线。
- **一致性。** 跨设备时，输出更接近「你指定什么就画什么」。响应式、渐变和过渡，在不同系统上仍然可能长得不一样。
- **可移植。** Flutter Web 和一部分 WASM 会把帧缓冲画到 Canvas 上。也可以反过来，把 Canvas 风格的接口接到原生绘制上。

## 为什么大多数时候不该用？

反例比正例多得多。一个普通的 `<input type="text">` 就白送给你这些：清晰的文字、焦点和选区、方向键、国际化，以及读屏无障碍。

对多数 WebApp，DOM 加上成熟的框架，在可维护性、团队协作和无障碍上仍然更划算。

## 什么时候 Canvas 更合适？

1. **大量绝对定位、不规则形状、复杂的层叠顺序。** 界面已经脱离常规的文档流。
2. **只渲染需要的那一部分。** 缩放、平移、相机变换、裁剪、瓦片、按距离降低细节，以及虚拟化。
3. **已经有一套强的内部模型。** 状态、几何、焦点和交互都成型了，缺的只是把它画出来。

## Hivekit 的可复用实践

### 统一调度渲染

中央的 `Renderer` 去调用分层的渲染器，分别画背景、行和任务。子模块只调用 `scheduleRender()`，用 `requestAnimationFrame` 把多次请求合并成下一帧的一次绘制。他们每一帧都清空整块 Canvas，再全量重画。理论上有点浪费，但实现简单，实践里很少成为瓶颈。

### 多层 Canvas

底层画相对静止的计划内容。上层的 `InteractionRenderer` 高频刷新悬停和高亮，只画少量边框，更轻。

### 样式、坐标与像素密度

- 像把 CSS 抽出来一样，把颜色和字号放到独立的样式对象里。
- 领域坐标，比如列索引、工作区里的 x 和 y，转换到像素时，集中写成转换函数。
- 按 `devicePixelRatio` 放大物理像素，再用 `ctx.scale` 抵消，这样画面清晰，业务代码也少去碰缩放。

### 命中检测与事件

事先建好屏幕空间里的包围盒索引。数量大的时候，可以再做按轴的索引，或者用 R-Tree。全局监听鼠标和键盘，用注册和注销来管理每个元素上回调的生命周期。

## 怎么选？

默认选 DOM。只有当应用的核心是一块大型的空间工作区，定位复杂，需要缩放和平移，视觉元素又非常多，并且你愿意自己建交互、命中检测、缩放和渲染管线时，再上 Canvas。

不要因为「听起来更快」就选 Canvas。界面像文档，就用文档模型。界面像场景，再用场景模型。

> 原文：[Why you might want to build your WebApp in Canvas instead of HTML](https://hivekit.io/blog/why-you-might-want-to-build-your-webapp-in-canvas-instead-of-html/)（Hivekit）

## 相关文章

- [[design-without-designing|Design Without Designing]]
- [[ai-ui-design-workflow|AI 生成 UI 为什么不能直接用]]
- [[stitch-claude-ai-design-workflow|Google Stitch 2.0 + Claude Code]]
- [[software-engineering-splits-three|软件工程正在分裂为三层]]
