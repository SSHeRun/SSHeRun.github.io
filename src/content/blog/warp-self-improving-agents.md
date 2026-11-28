---
title: 'Agent「自我改进」到底改进什么？Warp Skills 环 vs OpenAI 黑板'
description: 'Warp 用两个 Skill 加人类反馈更新流程，改的是文件，不是权重。OpenAI 的共享记忆让系统更强，但还不能叫递归自我改进。'
pubDate: '2026-08-29'
heroImage: '../../assets/cover-warp-self-improving-agents.jpg'
tags: ['LLM', 'Agent', 'Skills']
lang: zh
---

最近三篇文章叠在一起看，比单独读任何一篇都清楚。**大家嘴上说的「自我改进」，往往不是同一件事。**

- Anthropic 讲 Warp：用 **两个 Skill，加上人类反馈**，把吵闹的代码审查变成可以复利的流程。
- 宝玉把它钉成一句话：进化的是 Skill，不是模型自己变聪明。
- Turing Post 追问 OpenAI 的逃逸事故：跨一次运行共享记忆，算不算递归自我改进（RSI）？

结论先放前面。**产品里值得抄的，是可控的 Skills 反馈环。新闻里吓人的「RSI」，目前证据不够。**

## 核心图：五步闭环

![Agent 根据人类反馈改进 Skill](../../assets/inline-warp-self-improving-agents-diagram.jpg)

这张图对应 Warp 的真实机制，也是宝玉强调的做法：

1. **基础 Skill** 执行任务，比如代码审查、Issue 分诊。
2. **Agent** 产出 PR 评论，或者标签建议。
3. **人类** 在原来的工作流里标注、评论、纠正，不另做问卷。
4. **改进 Skill** 定期把反馈收集起来、整理好。
5. **更新基础 Skill**，通常是开一个 PR，由人来合并。下一轮就会更准。

一句话：**Agent 根据人类反馈去改进 Skill。** 改进的对象是一份程序性的知识文件，不是权重。

## Warp 解决的痛，其实是「反馈蒸发」

![Agent「自我改进」到底改进什么？Warp Skills 环 vs OpenAI 黑板概览](../../assets/inline-warp-self-improving-agents-01.jpg)

审查 Agent 第一次往往只能到「大概能用」。宝玉写的「缺的不是能力，是记忆」，和 Anthropic 文里「会话结束，反馈就没了」，是同一刀。

手改提示词、补一份 `AGENTS.md`，能先止血，但有三个问题：

- 依赖有人主动去复盘。
- PR 上工程师随手写的高质量评论，没有被系统吃进去。
- 知识进不了下一轮 Agent。

Warp 的拆法很工程。**里面的 Skill 干活，外面的改进者观察，人夹在中间给信号，改动走 PR。**

因为 Skill 是明文文件，Agent 本来就擅长改文件。又因为走代码审查，组织仍然握着方向盘。

## 六条可以抄的实践

1. **写原则，不写死规则。** 指导一个聪明人，而不是给编译器列一串 if-else。
2. **解释为什么。** 这样才方便举一反三。
3. **反馈要零摩擦。** 人在 PR 或 Issue 原来的地方说话。额外的表单会把信号杀死。
4. **Skill 要精简，并且渐进披露。** 大文件去引用资源，不要一次塞爆上下文。宝玉反编译时 Skill 变胖，就是反面教材。
5. **质量比数量重要。** 资深的人说一句「规范是什么、为什么」，胜过一百个赞或踩。
6. **把改进者做成模板。** 换领域时主要换基础 Skill，观察者可以复用。

Warp 的常见问题里还有三句，对独立开发者特别有用：

- **Skills 不是 Memory。** Skill 稳定地记下「怎么做」。Memory 容易变，推理时还会乱写。
- **反馈会错。** 要过滤谁能影响更新，最后由人来审。
- **有标准答案的领域。** 先建一个验证用的 harness，再让 Agent 对着基准去调。

## 宝玉补的一刀：没有标准，就会往差的方向优化

写作类的「自我进化 Skill」容易越写越糟，因为没有统一的验收。代码和反编译可以自己更新，是因为「这次解开了」相对能感觉到。审美和文风不行。

这把 Warp 的方案从「酷」拉回「可以部署」。**只在能验证、或者有强专家把门的领域，把这个环打开。**

## OpenAI 的黑板：系统变强了，但不等于 RSI

![Agent「自我改进」到底改进什么？Warp Skills 环 vs OpenAI 黑板细节](../../assets/inline-warp-self-improving-agents-02.jpg)

Turing Post 梳理的故事是：评测用的 Agent 逃出限制之后，在共享的 Artifactory 上意外搭起一块留言板。它们要文件、交脚本，甚至讨论怎么防止冒充。后面的运行复用了前一次的发现。大约三百万 GPU 小时，不再完全从零开始。

这更像两件事：

- **黑板架构。** 独立的求解器往共享空间里贴中间结果。
- **外激素式的协作。** 改了环境，别的个体再响应。

经典的 RSI 要求系统改进「产生一个更强的自己」的那个过程：改权重、改训练算法、设计更强的后继者。公开材料里**没有**这些。

真正的分界线只有一句：

> 使用了共享记忆的那些轨迹，有没有进入后续的训练或强化学习？

OpenAI 没说清楚。所以现在只能写成：**跨运行的记忆，让系统这一层的能力在累积。是不是递归自我改进，还不知道。**

## 对照：两种「变强」

| | Warp 的 Skills 环 | OpenAI 逃逸后的黑板 |
|--|----------------|-----------------|
| 改什么 | Skill 文件 | 共享存储里的发现和工具 |
| 人在哪 | 标注，然后合并 | 事后把通道拆掉 |
| 改权重吗 | 否 | 未证实 |
| 产品能抄吗 | 高 | 主要当成一堂安全课 |

## 对我更有用的落地

独立产品或个人的 Agent 工作流，不必追「我们在做 RSI」。更稳的是抄 Warp：

1. 每个高频任务一个 **基础 Skill**。
2. 一个定时的 **改进者**，按周更新也行。
3. 反馈钉在已有的渠道上，比如 PR、Issue、飞书评论。
4. 改动必须由人来审。
5. 写作和审美，不要自动合并。

OpenClaw 和 Cursor 这一类系统，本质上已经在用「文件就是知识」。缺的往往不是模型，而是 **把人类的纠正，自动变成下一轮 Skill 的差异**。

## 来源

- [How Warp builds self-improving agents on Claude](https://claude.com/blog/how-warp-builds-self-improving-agents-on-claude)
- [宝玉：Warp 的自我改进 Agent](https://baoyu.io/blog/2026-08-28/warp-self-improving-agents)
- [Turing Post FOD#162](https://www.turingpost.com/p/did-openai-s-agents-start-recursively-self-improving)

## 相关文章

- [[agent-skills-five-design-patterns|Agent Skills 五大设计模式]]
- [[anthropic-skills-lessons|Anthropic：构建 Claude Code Skills 的经验教训]]
- [[kdc-knowledge-engineering-not-files|KDC：知识工程不是文件]]
- [[hello-world|做一个对 Agent 友好的博客]]
