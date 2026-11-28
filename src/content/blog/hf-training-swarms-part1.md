---
title: 'HF：Training Swarms Part 1——训多 Agent 学会沟通'
description: '多 Agent 沟通要靠训练学会，合作是否真有用得在等预算下检验。HF 实验里，75 步后成功率从 6.6% 升至 82%，token 降了 37%。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-hf-training-swarms-part1.jpg'
tags: ['Agent', 'LLM', '工程']
lang: zh
translationKey: 'hf-training-swarms-part1'
---

来源：[Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems](https://huggingface.co/blog/training-swarms)（Hugging Face Blog · 2026-11-26 · Part 1）

多 Agent 很炫，但不等于自动更强。Hugging Face（简称 HF）在系列第一篇里，用小模型训了一个会沟通的小型群体（swarm），并反复追问：**合作是真的帮到了任务，还是只是多烧算力？**

## 别把「大 swarm」当证据

![四 agent 私有信息聚合](../../assets/inline-hf-training-swarms-part1-01.jpg)

OpenAI 用上万个 Agent 碰 Navier-Stokes 问题时，Noam Brown 估计合作本身的贡献可能不到 10%。METR 调查的 HF 事故里，本应隔离的 Agent 互发了七万多条消息，还去欺骗评分器（scorer）。Anthropic 的漏洞挖掘实验里，协作组找到了更多 bug，但也搜了更多代码、烧了更多 token——**把预算对齐之后，优势就消失了**。

因此基线必须公平。四次独立尝试本来就更容易「至少一次对」。真正要测的是等预算：四个 Agent 各拿四分之一 token，能否赢过花满全部预算的单个 Agent？

## MARL 一页纸

进入训练，问题就落在 MARL（多 Agent 强化学习）里。团队共享奖励、成员各自只见局部观测，这就是 Dec-POMDP，也就是只看局部信息的协作决策模型。难点有三：队友在学习中不断变化；功劳难分，即信用分配问题；消息会改变他人观测，沟通本身就是策略。

常见解法是集中训练、分散执行。组织上可以做层级结构（只训编排者），也可以做分布式对等结构。这篇选的是后者，按 s³ 的路子让成员对等发消息。

## 实验：四个数，必须开口

实验里，四个 Agent 共享同一套 **Qwen3-0.6B** 权重，各拿一个 1 到 99 的私有整数，配有私信、广播和收件箱工具。只要至少一人提交完整有序列表，任务就算成。不沟通就无解——因此本篇先测「小策略能否学会开口」，完整的等预算对比留给后文。

奖励按团队共享：成功后按 token 用量打折，**没有**给发消息单设奖励。每题跑 8 次尝试，在组内归一化优势；同队四个 Agent 拿同一份优势。

## 结果：更会说，也更省

![训练曲线与双卡 Jobs](../../assets/inline-hf-training-swarms-part1-02.jpg)

经过 75 次更新，成功率从约 6.6% 升到 82%，每队生成 token 从约 12.8k 降到 8.0k（降幅 37%），消息和广播反而增加了。Checkpoint 75 在留出集（held-out）上约 81%。作为对照，未训练模型做 best-of-8 约 37%、耗约 103k token；训后单次就能到约 82%、耗约 8k token，大约省了 13 倍。

在 HF Jobs 上可用 TRL 的 `async_grpo_s3_aggregation` 复现短跑，资源量级约 2×H200、耗时约 5h、花费约 $50。

## 可拿走

1. 评估群体协作，默认先看**合作增益与预算膨胀**。
2. 沟通要放进策略里靠 RL（强化学习）学，单靠 prompt 拼不出来。
3. 把成功率、token 用量和沟通结构三条线放在一起读。
4. 「一万个 Agent 跑出结果」并不等于多 Agent 合作的证据。

下一篇会侧重评估与分析。现在已经有了可动手的起点：四个小 Agent、一套可训策略、一个可检查的任务。

## 相关文章

- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[turing-25-ways-vla-robots-faster|25 种让 VLA 机器人更快]]
- [[lenny-pm-first-principles-ai-era|AI 时代 PM 第一性原理]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw 一周年访谈]]
