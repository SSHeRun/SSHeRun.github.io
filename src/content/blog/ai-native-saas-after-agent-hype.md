---
title: 'Agent 热潮退烧后：传统 SaaS 没戏，牌桌留给 AI-native'
description: 'Atlassian 财报把软件叙事又炒起来了。Agent 当员工撞上账单和评测之后，记录系统、评测和判断重新值钱。旧产品加聊天框不够。'
pubDate: '2026-09-07'
heroImage: '../../assets/cover-ai-native-saas-after-agent-hype.jpg'
tags: ['创业', 'Agent']
lang: zh
---

> 观点整理，并对照 [Atlassian FY26 Q4 股东信](https://www.atlassian.com/blog/announcements/shareholder-letter-q4fy26)、[Anthropic multi-agent 工程文](https://www.anthropic.com/engineering/multi-agent-research-system)、[Agent evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)、[METR time horizons](https://metr.org/time-horizons/)。

## 核心观点

SaaS 股疲软了大半年，又被讲起来了。看 Atlassian FY26 Q4：总收入同比增加 28%，云收入增加 31%。这不是「传统席位软件王者归来」。

更贴近现实的判断是：年初那波 **「Agent 即员工」** 的叙事，终于碰到真实的企业环境了。账单来了，等待来了，重试也来了。行业数据和评测还得自己做。**system of record 绕不过去。** 于是工作流、上下文、判断、行业基准，又有价值了。

结论先说清楚：**传统 SaaS 继续按老逻辑做，我不看好。未来属于 AI-native SaaS。** 在旧产品上加一个聊天框，解决不了。

![企业上下文与 Agent 工作流隐喻](../../assets/inline-ai-native-saas-after-agent-hype-01.jpg)

## 软件叙事为什么回来了

资本市场最爱大家一起炒一个叙事。先是要证明自己是 AI-native，再是 token 烧了一大堆，开始追问效果。世间事分分合合。

Atlassian 股东信里真正用力的，也不是「我们有个聊天框」，而是 **Teamwork Graph / System of Work**。模型可以按 token 雇，上下文雇不来。图上的 grounding 能让答案更准，token 更省。人类和 Agent 共用同一套工作系统。这和企业侧正在发生的回摆是同一个方向。

年初从 OpenClaw 到 Claude Code，很容易一路外推：大模型可以完成一切任务，自己探索工作流，自己调用工具，自己生成界面。那还要这些软件干什么？跑到现在才发现，能跑一个任务，和能当「员工」，中间隔着一整座企业现实。

## 四条仍成立的判断

4 月份跟团队说过，现在还是这个判断。

### 1. Token 成本会成为最大的关注点之一

每百万 token 便宜，不代表把一件事做对的总成本便宜。

Anthropic 在工程文章里披露过。那是他们当时的系统数据，不是所有 Agent 的固定倍数。Agent 的 token 用量大约是普通对话的 **4 倍**。多 Agent 系统大约是 **15 倍**。

还有一种成本经常被漏算。如果你面前开了 10 个终端，一整天都在盯每个任务，这部分**监督劳动**也得算进去。

### 2. 评测才是瓶颈

除了写代码，很多公司连自己业务里的评测怎么做都还没搞清楚。行业基准当然已经有了。可是「模型在榜单上得了多少分」，和「这个决策对我们公司到底对不对」，是两回事。

写代码的反馈相对明确。测试通过了，也不等于万事大吉。

### 3. 能跑任务，不等于 Agent 员工

后者需要企业上下文。需要可信任、前后一致的判断。需要知道什么能自己决定，什么必须找人。

问题是：企业过去为什么做这个决策，放弃了哪些选项，背后有什么约束，这些东西到底有没有写下来？如果没有，接上客户关系系统也不会凭空长出来。

还有长周期的循环：失败怎么恢复，状态怎么保存，结果怎么验收。不能靠一句「让它一直跑」。METR 自己也提醒，**任务跨度不能直接等同真实岗位的工作能力**。

### 4. 需要更强的可观测性

要看轨迹：token 烧到哪里，哪里失败，哪里反复绕圈。哪些已经验证过的路径，可以固定成工作流、技能和经验，以后不用每次重新探索？同一个流程，每次都花钱让模型重新摸索一遍，这个成本迟早有人来算。

![Token、Eval 与可观测性](../../assets/inline-ai-native-saas-after-agent-hype-02.jpg)

## AI-native SaaS 长什么样

我认为它至少应该是这样：

1. **业务数据默认让 Agent 在权限范围内读取和操作。**
2. **人类要看的界面，每个用户可以自己和 Agent 一起定制，随时调整。**
3. **决策、依据和结果，是数据里面最重要的一环。**
4. **数据、分析、行动是一体的。** 比传统 SaaS 更垂直，也更纵深。一个场景的上下游都做进去。
5. **最后会做自己的行业模型。** 模型加应用会成为标配。可以微调，可以蒸馏，不等于每家公司都从零训练基础模型。

所以真正做深的垂类应用，会成为新的 neo labs。真实任务、行业数据、评测、结果反馈都在手上。模型怎么改才有用，它们最清楚。

这和「软件不值钱」并不矛盾。贬值的是人人都能随手做出来的功能壳。**值钱的部分迁到了记录系统、上下文、判断、行业闭环，以及能反哺模型的垂类深度。** 形态上，必须是 Agent 可以读、可以写，人类界面也可以改的那一类，而不是席位订阅再加一个对话框。

## 传统厂商为什么危险

企业当然还需要助手、界面和审批。这些需求不会突然消失。但老公司还要保护原来的产品、席位收入和交付方式。我赌它们改不过来，至少没有 AI-native 公司快。

## 两个总的提醒

1. **管他资本在炒什么。真正解决客户的问题，你才能留在牌桌上。**
2. **留在牌桌上，才是最重要的。**

## 相关文章

- [[software-not-valuable-ai-era|AI 时代软件不值钱了？斩杀线以下会，定制也可能跟着贬]]
- [[lovable-future-saas-agent-capabilities|Lovable：未来 SaaS 是 Agent 可调用的 Capabilities]]
- [[muse-fast-code-slow-delivery|AI 写代码飞快，交付却没变快：小红书 Muse 的 Agentic 架构]]
