---
title: 'Linear 说 Issue Tracking 已死：COO Cristina 谈 Agent 开发系统'
description: 'Linear COO 访谈：Agent 创建的 issue 已过半，产品正从看板转向 Agent 编排开发系统，并拆解 MCP、定价与 40% 研发占比。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-latent-linear-issue-tracking-dead.jpg'
tags: ['创业', 'Agent', '产品']
lang: zh
translationKey: 'latent-linear-issue-tracking-dead'
---

来源：[Why Linear says Issue Tracking is Dead — Cristina Cordova, COO](https://latent.space/p/why_linear_says_issue_tracking_is_dead_cristina_cordova_coo/)（Latent Space · 2026-11-19 · 约 84 分钟）· [YouTube](https://www.youtube.com/watch?v=x0VSm6IjcDQ)

Linear 本是为做更好的 issue tracker 而生。走过七年、融资约 1.34 亿美元后，CEO Karri 发文称「Issue tracking is dead」。曾历任 Stripe、Notion 与 First Round、并于 2023 年加入的 COO Cristina Cordova 解释：他们卖的不再是看板，而是**以人为协调、以 Agent 为执行主体的产品开发系统**。

她在 Stripe 待了七年半，在 Notion 负责平台与合作，之后在 First Round 做合伙人。Linear 的创始人们则是在 Coinbase、Airbnb 和 Uber 受够了老一代 issue tracker 才动手做的，产品最早靠 Vercel、Ramp 这类创业公司自助传开。

```mermaid
flowchart TD
  A["2023 · Cristina 加入：约 40 人、1 名销售"] --> B["入职三周 · 划掉「冲企业」目标"]
  B --> C["2025-05 · MCP Server 上线"]
  C --> D["2025 · 企业路线图让位给 Agent 平台与集成"]
  D --> E["2026-03 · Karri 发文 Issue tracking is dead"]
  E --> F["2026-06 · Coding sessions 上线，结束纯席位定价"]
  F --> G["2026-11 · Agent 建单过半，约 170 人"]
```

## 数字与转折

![产品开发系统与 Agent 编排](../../assets/inline-latent-linear-issue-tracking-dead-01.jpg)

先看节目里的公开口径：Linear 的 ARR（年度经常性收入）已过 $1 亿，付费客户超 4 万家，NRR（净收入留存率）达 177%；2025-08 的要约收购（tender）估值来到 $25 亿。更关键的转折在 2025-05 上线 MCP（模型上下文协议）之后——Agent 创建的 issue 从约 3% 涨到了**超过一半**。Coding sessions 和 Loops 引入 AI credits 后，也结束了「几乎纯席位」的时代。

```mermaid
xychart-beta
  title "Linear 上由 Agent 创建的工作占比（%）"
  x-axis ["一年前", "现在"]
  y-axis "占比 %" 0 --> 100
  bar [3, 50]
```

按原文，「现在」一栏是「超过一半」，图里按 50% 下限画。8 月那次要约收购里，员工以 25 亿美元估值卖出了 9900 万美元股票。

## 逐段对话：GTM 与自我蚕食

公司在 40 人规模招 COO 时，团队仅 1 名销售。Cristina 的入职试用题（work trial）是写出 6 到 12 个月的 GTM（市场进入策略）方案，写完即刻按此上岗。入职三周后，她划掉了「冲企业」目标，改为先打愿意直接替换旧工具的增长期客户。这个打法来自 Stripe：Stripe 也是先赢下新公司，很久之后才开始赢「换供应商」的客户。

喊出「Issue tracking is dead」后，客户常会先点头，再追问「那我买什么」。答案是编排系统：把建单、打标、分配、关闭尽量移出人工操作。前沿实验室催着提速，Ramp 和 Coinbase 这类团队则需要 API 接入自建 Agent。小公司敢自我蚕食，大厂面对「AI 答案与广告」的冲突时难得多。她举的例子是 Google：在每条搜索结果上方放一个 AI 答案，看广告的人就会变少。

## 只当 MCP 数据库是死路

![Agent 用量与 App 用量双曲线](../../assets/inline-latent-linear-issue-tracking-dead-02.jpg)

接入 Agent 后，她紧盯两条线：Agent 用量与 App 用量。Agent 涨、App 不涨，产品就会商品化。产品内的 Agent 工作流必须强过「外面随便一个 Agent 接 API」，人依然会回到 App 里**看见并协调工作**。在 Linear，这两条线目前都在往右上走。

她认为，甘心只做「MCP 背后的数据库」的 SaaS 公司是在犯大错：如果产品里的 Agent 工作流不比外面的好，就没人有理由打开你的 App。

```mermaid
flowchart LR
  A["Agent 用量 ↑"] --> B{"App 用量呢？"}
  B -->|"也在涨"| C["人回到 App 里看见并协调工作<br/>产品仍是工作中枢"]
  B -->|"不涨"| D["只剩 MCP 背后的数据库<br/>被商品化"]
```

AI 也不一定非得做成 Agent。Linear 的 Triage Intelligence 会给新进来的 issue 建议标签、找出重复项，就是这类例子。

## 销售、支持与工程边界

团队划清了几条硬边界。从不招 SDR（销售开发代表），资格筛查只会浪费客户时间，由 AE（客户经理）自做个性化触达。不做驻场定制（Forward Deployed Engineering）——产品应易用到不进客户系统；SE（解决方案工程师）可以花一夜做个 ServiceNow 集成演示证明「能接」，但不会驻场替客户写代码。客服同样克制：**AI 可起草，人不让 LLM 独自发出**。

意见鲜明的工具还会给 Agent 带来更干净的数据，比如「bug」的定义不会因团队不同而漂移。

## AI 预算、一夜 $100M 与定价

采购加速常来自客户**新划出的 AI 预算**，不必跟传统 IT 抢盘子。部分「几个月做到 $100M」的案例，其实是少数 $30–40M 的大单，和 Linear 的 4 万席位客户完全不同。买家多签 1 年期合同或付费试点，续约时才看得出 ARR 真假。那几单大合同的买家多是国防公司或大型律所；而 Linear 直到今年 6 月还完全按席位收费。买家不签三年约，是因为谁也不知道两年后自己想要什么。

定价上，她想学 Intercom Fin 按结果收费，但「自动分流」的价值难统一。现状很务实：对自己有成本的功能收费，其余先免。Agent chat 免费；coding sessions 透传模型 API 价加小幅加价；新功能先免费 beta 并预告收费，**先高后降**，不对已免费项回头收费。

Intercom Fin 的价格是每解决一次对话 $0.99。可 Linear 把一个 bug 自动分给对的团队，值多少钱？有的公司认为这本来就是 PM 的活，有的公司不这么看，价值没法统一。眼下 Linear 的收费方式是：

| 项目 | 怎么收 |
|---|---|
| 席位 | 照收 |
| Linear Agent chat | 免费，哪怕跑的是前沿模型 |
| Coding sessions | 用户自选 OpenAI 或 Anthropic 的模型与运行框架，按公开 API 价透传加小幅加价 |
| Loops（周期性 Agent 任务） | 消耗 AI credits |
| 新 AI 功能 | 先免费 beta 并预告收费，价格先高后降 |

## 组织：扔掉企业路线图、40% 规则

2025 年的企业功能大多没做完，Linear 却抢先落地了 MCP、Agents 平台以及 Cursor、Codex 和 Copilot 集成；竞品观望时，它反而进了大企业 shortlist。公司约 170 人，高管层（C-suite）仅创始人与她，人数约同阶段同行一半。她沿用了 Stripe 的习惯：**至少 40%** 留在工程、产品、设计和数据岗位——销售想加人，先帮着招工程师。

Linear 没有把这条写成硬规定，但她入职后最早做的事之一，就是建一张按职能拆分的人数表，至今仍盯着这个比例。在她看来，销售团队一旦比公司其他部分都大，工程团队对销售的信任就保不住了。回头看 2025 年：公司先宣布要冲企业，路线图上排满了大组织需要的功能；然后 Agent 来了。MCP Server、带一整套新 API 的 Agents 平台、各家编程工具的集成，没有一样在原计划里。

## 可拿走

1. MCP 是标配，不是护城河；必须同时盯紧 Agent 用量与 App 用量。
2. 叙事上卖「开发与编排系统」，别再硬撑着讲「更好用的 Jira」。
3. 意见鲜明的设计有利于 Agent 数据质量与采纳。
4. AI 定价先走成本透传加预告收费；按结果定价难统一时，诚实按成本收。
5. 控住销售占比，用真实 work trial 慢招人，避免卖得比做得快。

## 相关文章

- [[lenny-pm-first-principles-ai-era|AI 时代 PM 第一性原理]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw 一周年访谈]]
- [[hf-training-swarms-part1|HF：训多 Agent 学会沟通]]
- [[jcg-coding-agents-browser-verify|编程 Agent 浏览器验证]]
