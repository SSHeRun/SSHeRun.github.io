---
title: 'Agent Skills 五大设计模式：从工具到队友的进化'
description: 'Google Cloud 的五种 Agent Skill：包装工具、按模板生成、按清单审查、先问再做，以及每一步都要确认的管道。'
pubDate: '2026-03-19'
heroImage: '../../assets/cover-agent-skills-five-design-patterns.jpg'
tags: ['Agent', 'Skills']
---

Google Cloud Tech 在 "Advent of Agents Season 2" 这个系列里，发布了一块很重要的内容：Agent Skills 的五大设计模式。

Agent Skills 规范（agentskills.io）定义了技能怎么打包。一个 SKILL.md，再加上 references/、assets/、scripts/ 这几个目录。格式只是容器。真正的问题是：里面应该放什么？

五种设计模式回答的就是这个问题。

![五种技能工件](../../assets/inline-agent-skills-five-design-patterns-01.jpg)

## 什么是 Agent Skill？

先把一个常见的混淆说清楚。Tool 和 Skill 不是一回事。

Tool 是一个函数：`readFile()`、`calculator()`、`gitCommit()`。它没有状态，结果是确定的。你告诉它做什么，它就做什么。

Skill 是一种认知上的模式。它包含判断、记忆，以及纠正自己的能力。一个 Skill 知道什么时候该问问题，什么时候该停下来，什么时候该从缓存里读，而不是重新算一遍。

## 五大设计模式

### 1. Tool Wrapper（工具包装器）

这是最简单的，也是用得最广的。

把一个库或框架的约定，打包成需要时才拿出来的知识。指令里写清楚要遵守什么规则。`references/` 里放详细文档。没有模板，也没有脚本。

Google 的 ADK Core Skills、Vercel 的 React 最佳实践、Supabase 的 Postgres 指南，都是这个模式。

适用的场景：你只需要让 Agent 知道某个工具的正确用法。

### 2. Generator（生成器）

用 `assets/` 里可以复用的模板，填出结构化的输出。`references/` 里放质量规则。

每次结构相同，内容不同。技术报告、API 文档、提交说明，这些重复的、有结构的输出，都适合用 Generator。

适用的场景：你需要 Agent 按固定的格式来生成。

### 3. Reviewer（审查器）

按 `references/` 里的检查清单来评估代码，再按严重程度把发现分组。

关键的设计是把两件事分开。「检查什么」放在清单文件里。「如何检查」放在审查协议里。换一份清单，同一个 skill 就能给出完全不同的审查结果。

有一个实际的例子。Giorgio Crivellari 用 ADK 的治理 skill，把代码质量从 29% 提到了 99%。

适用的场景：你需要 Agent 按标准去评估代码，或者评估内容的质量。

### 4. Inversion（反转模式）

Skill 在动手之前，先来采访你。

它按定义好的阶段做结构化的提问，并且设一道硬门：「所有阶段完成之前，不要开始构建。」

这个模式解决的是一个常见问题。Agent 太急着行动，根据假设而不是真实需求，生成一大堆输出。Inversion 强制它先问清楚，再动手。

适用的场景：任务很复杂，需要先把需求收集完整。

### 5. Pipeline（管道模式）

步骤是按顺序来的，而且有明确的门。「在用户确认之前，不要进入步骤 3。」

这是最复杂的模式，也是唯一能防止 Agent 跳过验证步骤的模式。

适用的场景：流程有很多步，每一步都要确认，才能继续。

## 模式可以组合

这五种模式并不互相排斥。一个 Pipeline 里可以包含 Reviewer 的步骤。一个 Generator 可以用 Inversion 来收集输入。

根据一篇 arXiv 论文里的数据，生产系统中，每个 skill 平均使用 2 种模式。

## 三种认知模式

Google Cloud Community 的 Shuva Jyoti Kar，进一步把 Skills 映射成三种认知模式。他用具体的场景，说明了 Skill 和 Tool 的差别在哪里。

### The Scout（侦察兵）

问题：开发者让 Agent「把代码库画出来」。Agent 执行 `ls -R`，5000 个文件路径涌进来，上下文溢了，然后开始幻觉。

解决办法是渐进式披露。Agent 先展示顶层目录，问「要深入哪一个？」，再一层一层地看。如果新的一层和上一层看起来一样，就自动停下来。那说明已经到底了。

这时候 Agent 做的是导航。它不再是把文件从头读到尾。

### The Resilient Patcher（弹性修补器）

问题：配置文件有语法错误，工具直接崩溃。

解决办法是，Skill 接到错误的输入之后去修它，而不是把输入拒掉。先尝试严格的 JSON 解析。失败之后，用宽松的解析器去修常见的错误，比如单引号、尾部的逗号。

用户甚至不会注意到曾经出过问题。这就是「能力」的意思。

### The Librarian（图书管理员）

问题：分析一个 500MB 的 CSV 要 30 秒。用户问第二个问题，Agent 又把文件读了一遍。

解决办法是维护一份本地缓存。先检查文件的哈希。如果已经分析过，就直接从缓存里读。从 30 秒降到 0 秒。

Agent 可以回答「你已经知道什么」。那就是它的长期记忆。

![分层档案探索](../../assets/inline-agent-skills-five-design-patterns-02.jpg)

## 选择模式的决策树

简单说，是这样。

- 只需要把知识或约定传过去？用 Tool Wrapper。
- 需要生成有结构的输出？用 Generator。
- 需要评估或审查代码？用 Reviewer。
- 需要先收集需求，再行动？用 Inversion。
- 需要多步，而且每步都要验证？用 Pipeline。

## 为什么这很重要

Agent Skills 正在变成一个跨平台的标准。agentskills.io 上的规范，已经被 26 个以上的平台采用，包括 Claude Code、OpenAI Codex、Gemini CLI、GitHub Copilot、Cursor。

Google 官方的 ADK Skills，可以一行命令装上：

```bash
npx skills add google/adk-docs -y -g
```

当我们把 Agent 从「更快的命令行」升级成「有认知能力的队友」，设计模式就是中间那一层。它告诉你的是：不要去写更多代码，去设计更好的模式。让 Agent 像高级工程师那样行动。先看，再跳。自己把错修掉。从经验里学习。

## 参考资源

- [Google Cloud Tech 推文](https://x.com/GoogleCloudTech/status/2033953579824758855)
- [认知模式实现 - Google Cloud Community](https://medium.com/google-cloud/beyond-tool-use-implementing-cognitive-patterns-with-google-antigravity-skills-c0eea90fa430)
- [Reddit 讨论](https://www.reddit.com/r/agentdevelopmentkit/comments/1rqq414/5_design_patterns_for_structuring_agent_skills/)
- [Agent Skills 规范](https://agentskills.io)
- [代码仓库](https://github.com/shuvajyotikar13/agent-design-patterns)

## 相关文章

- [[agent-skills-hub|Agent Skills Hub：发现和管理优质 AI Agent Skills]]
- [[ai-multi-advisor-decision-system|把德鲁克、芒格、乔布斯装进 AI 系统：一套多顾问决策架构]]
- [[dual-entry-human-agent-design|产品的两个入口：为什么 AI 时代要同时为人类和 Agent 设计]]
- [[anthropic-skills-lessons|Anthropic 内部数百个 Skills 的经验：九大类型和写好 Skill 的秘诀]]
- [[hello-world|做一个对 Agent 友好的博客]]
