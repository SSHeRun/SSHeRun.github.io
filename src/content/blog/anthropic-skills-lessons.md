---
title: "Anthropic 数百个 Skills 的经验：九大类型与写好 Skill 的秘诀"
description: 'Anthropic 内部有数百个 Skill。Thariq 的经验是：有用的 Skill 是一个文件夹，里面有脚本、资产和数据，不只是一篇 Markdown。'
pubDate: '2026-03-20'
heroImage: '../../assets/cover-anthropic-skills-lessons.jpg'
tags: ['Skills', 'Claude Code', 'Agent']
---

Anthropic 内部有数百个 Skill 在实际使用。最近，他们的工程师 Thariq 写下了团队在用的过程里学到的东西。

一个常见的误解是，Skill「只是 Markdown 文件」。实际上，最有意思的 Skill 是一个文件夹。里面有脚本、资产和数据。Agent 可以发现它们，探索它们，也可以操作它们。

![技能抽屉档案](../../assets/inline-anthropic-skills-lessons-01.jpg)

## 九大 Skill 类型

把所有 Skill 理一遍之后，Anthropic 发现它们聚成几个反复出现的类别。最好的 Skill 干净地落在其中一个类别里。最让人困惑的，则横跨好几个。

### 1. Library/SDK：库和 SDK 的使用指南

讲清楚某个库、命令行或 SDK 应该怎么用。里面有参考代码，也有一份 Claude 经常犯的错误清单。比如你们内部的计费库有哪些边界和陷阱。内部命令行的每个子命令，该在什么时候用。

### 2. Verification：验证

描述怎么测试、怎么确认代码确实能工作。通常会配合 Playwright、tmux 这类外部工具。

Anthropic 认为验证类的 Skill 极其有用，值得让工程师花一整周专门打磨。技巧包括：让 Claude 把输出录成视频，方便回看测试过程；每一步都做程序化的断言。

### 3. Data & Monitoring：数据与监控

接到数据和监控系统上。里面有凭证、看板的编号，以及常见的查询流程。比如哪些事件必须连在一起，才能看见从注册到激活、再到付费的漏斗。

### 4. Workflow：工作流

把重复的工作收成一条命令。一个关键技巧是：把历史结果存进日志。这样模型在多次执行之间，能保持一致。

### 5. Scaffolding：脚手架

为代码库里的某个功能生成框架。特别适合这种场景：需求是自然语言写的，纯代码模板盖不住。

### 6. Code Quality：代码质量

强制执行代码质量的标准。可以包含确定的脚本，也可以做成钩子，或者 GitHub Action，自动跑。最有意思的例子是 adversarial-review。它生成一个全新视角的子 Agent 来批评代码，实施修复，再迭代，直到发现降级成吹毛求疵。

### 7. CI/CD：持续集成与部署

帮助获取代码、推送代码、部署代码。比如 babysit-pr：盯着合并请求，重试不稳定的持续集成，解决合并冲突，然后打开自动合并。

### 8. Debugging：调试

从症状出发。一条 Slack 讨论、一条告警、一个错误签名。经过多个工具的调查，产出一份有结构的报告。

### 9. Maintenance：维护

做常规的维护和运维。破坏性的操作要有护栏。比如发现孤立的资源，发到 Slack，等一段确认期，用户确认之后，再做级联清理。

## 写好 Skill 的九个秘诀

### 聚焦 Claude 不知道的信息

Claude 已经懂很多编码知识，也有很多默认的偏好。如果你的 Skill 主要是知识，重点写那些能把它推出常规思路的信息。

Anthropic 内部的 frontend-design Skill 就是一个例子。它专门避开 Inter 字体和紫色渐变。那是 Claude 的默认审美。

### Gotchas 是信号最强的部分

一个 Skill 里信号最强的，通常是 Gotchas 这一节。它从 Claude 使用这个 Skill 时的常见失败点积累起来，并且随时间一直更新。

### 用文件夹做渐进式披露

把详细的接口签名放到 `references/api.md`。把模板放到 `assets/`。告诉 Claude 有哪些文件。它会在合适的时候自己去读。整个文件系统，就是一种上下文工程，也是一种渐进式披露。

### 给灵活性，不要写得太死

Skill 是要反复用的。指令太具体，适用的范围就会变窄。把 Claude 需要的信息给它，同时留出空间，让它适应眼前的情况。这和之前看过的 YC CEO 的 plan-ceo-review 是同一个想法：定义姿态，而不是定义内容。

### 用 config.json 存放用户的配置

如果 Skill 需要用户自己的上下文，比如一个 Slack 频道，就存到 config.json。配置不存在的时候，让 Agent 去问用户。

### Description 是触发条件，不是摘要

Claude 启动的时候，会扫所有 Skill 的 description，决定要不要触发。所以 description 应该写清楚「什么时候该触发这个 Skill」，而不是「这个 Skill 是什么」。

### 给 Skill 加记忆

在 Skill 的目录里存数据。日志、JSON，甚至 SQLite。比如 standup-post 这个 Skill 会保存每次发布的历史。下次运行的时候，Claude 能看见什么变了。

### 给 Claude 代码，而不是只给指令

脚本和库让 Claude 把精力放在组合和决策上，而不是去重写样板代码。

### 用 Hooks 做安全护栏

比如 `/careful` 会拦住 rm -rf、DROP TABLE 和 force-push。`/freeze` 只允许编辑指定的目录。需要的时候再打开，不要全局都开着。

![护栏下打磨技能](../../assets/inline-anthropic-skills-lessons-02.jpg)

## 分发：从仓库到市场

小团队可以把 Skill 提交到仓库的 `.claude/skills/` 目录。规模变大之后，每一个 Skill 都会占模型的上下文。这时候需要一个内部的插件市场。

Anthropic 的做法是有机地发现。先在 sandbox 文件夹里试用。有了牵引力，再正式上架。没有一个中央团队决定哪些 Skill 可以上架。但仍然需要策展。因为质量低的、重复的 Skill，太容易被造出来。

他们还用 PreToolUse 这个钩子追踪 Skill 的使用。看出哪些是热门的，哪些几乎没被触发。

## 和前面几篇放在一起

这篇文章和前面几篇，合起来是一套 Agent Skills 的知识。

- Google 的五大设计模式，定义了 Skill 的架构形状。
- YC CEO 的 plan-ceo-review，展示了顶级 Skill 在真实任务里能做什么。
- Anthropic 这篇给出的是方法：怎么分类，怎么写，怎么发出去。

三篇放在一起，大致覆盖了「什么是好的 Skill、怎么写、怎么用」。

## 参考

- [原文推文](https://x.com/i/status/2033949937936085378)
- 作者：Thariq (@trq212)，Anthropic 工程师

## 相关文章

- [[agent-skills-five-design-patterns|Agent Skills 五大设计模式：从工具到队友的进化]]
- [[agent-skills-hub|Agent Skills Hub：发现和管理优质 AI Agent Skills]]
- [[ai-multi-advisor-decision-system|把德鲁克、芒格、乔布斯装进 AI 系统：一套多顾问决策架构]]
- [[dual-entry-human-agent-design|产品的两个入口：为什么 AI 时代要同时为人类和 Agent 设计]]
- [[hello-world|做一个对 Agent 友好的博客]]
- [[top-skill-yc-ceo-review|顶级 Skill 长什么样：YC CEO 的 600 行提示词为什么能审查一切]]
