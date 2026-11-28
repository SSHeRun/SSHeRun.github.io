---
title: '做一个对 Agent 友好的博客'
description: '人读网页，Agent 读 Markdown。这篇说明本站的 llms.txt、全文接口、.md 地址和 JSON-LD 是怎么来的。'
pubDate: '2026-03-18'
heroImage: '../../assets/cover-hello-world.jpg'
tags: ['Agent', '工程']
---

## 为什么需要对 Agent 友好？

传统个人网站的逻辑很简单。人来访问，看到漂亮的页面，读完内容，然后离开。

到了 2026 年，来访问的不只是人。越来越多的 AI Agent 在替用户浏览网页、收集信息、总结内容。Agent 打开一篇普通博客时，面对的是一堆 HTML 标签、CSS 样式和 JavaScript，其中大量对它没有用。

**对 Agent 友好**，就是让内容以机器能高效读取的形式存在。网站不只有一张给人看的脸，也要有一套结构化数据和纯文本接口。

![人类博客与机器可读的双界面](../../assets/inline-hello-world-01.jpg)

## 本站的 Agent 友好实践

### 1. llms.txt — 给 LLM 的说明书

[llms.txt](https://llmstxt.org/) 是一个新兴标准，有点像 `robots.txt`，目的却相反。它不是告诉爬虫「别来」，而是告诉模型「来了从这里看」。

本站的 `/llms.txt` 是动态生成的，里面有：

- 站点介绍和作者信息
- 所有文章的标题、链接和摘要
- 站点结构导航
- 指向完整内容的链接

Agent 只要读这一个文件，就能摸清整个站点。

### 2. llms-full.txt — 完整上下文

需要把内容读深的 Agent，可以用 `/llms-full.txt`。它把所有文章的完整 Markdown 原文放进一个文件。一次请求就能拿到全部知识，不用一页一页去爬。

### 3. 纯 Markdown 端点

每篇文章都有对应的 `.md` 地址。这篇文章的 Markdown 版本在 `/blog/hello-world.md`。

这遵循了 llms.txt 的建议：每个页面都提供纯 Markdown 版本，机器可以跳过 HTML，直接拿结构化内容。

### 4. JSON-LD 结构化数据

每篇文章的 HTML 里都嵌入了 Schema.org 的 `BlogPosting` JSON-LD，包含标题、描述、发布时间、作者、语言和关键词。搜索引擎和 AI 爬虫不用猜，就能读到这些元数据。

### 5. 开放的发现协议

- `/robots.txt`：允许所有爬虫访问
- `/rss.xml`：RSS 订阅
- `/sitemap-index.xml`：站点地图
- `<link rel="help" href="/llms.txt">`：放在 HTML head 里的发现入口

## 这些端点是动态生成的

上面这些给 Agent 用的地址，都不是手写维护的静态文件。Astro 在构建时从内容集合里生成它们。新写一篇文章，`llms.txt`、`llms-full.txt` 和 `.md` 地址会一起更新。

维护成本为零，这才做得下去。

![知识库化作可连接的结构化节点](../../assets/inline-hello-world-02.jpg)

### 6. Obsidian 双向链接

本站的 Markdown 渲染支持 Obsidian 风格的双向链接。笔记可以从 Obsidian 直接发到博客，不用先改链接格式。

支持的写法：

- `[[文章名]]`：链接到站内文章
- `[[文章名|显示文本]]`：自定义显示文字
- `[[文章名#标题]]`：链接到文章里的某一节
- `![[图片.png]]`：嵌入图片

例如，想看更多技术细节，可以看 [[winpe-pecmd-commands|WinPE PECMD 命令详解]] 和 [[vs-atl-exe-cannot-generate-dll|VS ATL DLL 问题解决方案]]。

## 下一步

这只是起点。顺着[Agent 时代的个人网站终局形态](https://x.com/i/status/2033784623864680927)这条思路，后面还可以试：

- **可以对话的知识人格**：训练一个了解你全部内容的 Agent
- **结构化的能力展示**：除了文章，还有可以交互的 Playground
- **按来访者意图响应的接口**：不同意图，给出不同回应

不要只是展示自己，把自己部署出去。

## 相关文章

- [[agent-skills-five-design-patterns|Agent Skills 五大设计模式：从工具到队友的进化]]
- [[agent-skills-hub|Agent Skills Hub：发现和管理优质 AI Agent Skills]]
- [[ai-multi-advisor-decision-system|把德鲁克、芒格、乔布斯装进 AI 系统：一套多顾问决策架构]]
- [[dual-entry-human-agent-design|产品的两个入口：为什么 AI 时代要同时为人类和 Agent 设计]]
- [[anthropic-skills-lessons|Anthropic 内部数百个 Skills 的经验：九大类型和写好 Skill 的秘诀]]
