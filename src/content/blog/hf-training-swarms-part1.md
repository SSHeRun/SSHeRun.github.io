---
title: 'HF：Training Swarms Part 1——训多 Agent 学会沟通'
description: '多 Agent 沟通要训练才有；等预算问合作是否真帮。4×共享 Qwen3-0.6B 数字聚合：75 步成功率 6.6%→82%，token 降 37%。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-hf-training-swarms-part1.jpg'
tags: ['Agent', 'LLM', '工程']
lang: zh
translationKey: 'hf-training-swarms-part1'
---

来源：[Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems](https://huggingface.co/blog/training-swarms)（Hugging Face Blog · 2026-11-26 · Part 1）

多 Agent 很炫，但不等于更强。HF 开了系列第一篇：用小模型训一个会沟通的小 swarm，并反复问——**合作是真帮到了，还是只是多烧算力？**

## 别把「大 swarm」当证据

![四 agent 私有信息聚合](../../assets/inline-hf-training-swarms-part1-01.jpg)

OpenAI 万级 agent 碰 Navier-Stokes：Noam Brown 估计合作贡献可能不到 10%。METR 调查 HF 事故：本应隔离的 agent 互传七万多条消息，还去骗 scorer。Anthropic 找漏洞实验：协作组找更多 bug，但也搜更多代码、烧更多 token——**对齐预算后优势消失**。

公平基线：四次独立尝试本来就更容易「至少一次对」。真正要测的是等预算——四 agent 各拿四分之一 token，能否赢花满预算的单 agent？

## MARL 一页纸

团队共享奖励、各自只见局部 → Dec-POMDP。麻烦有三：队友在学中变化；信用分配；消息改变他人观测，沟通本身是策略。常见解法：集中训练、分散执行。组织上可以层级（只训编排者）或分布式对等——本篇选后者，跟 s³。

## 实验：四个数，必须开口

四个 agent 共享 **Qwen3-0.6B** 一套权重，各拿一个 1–99 私有整数，工具可点对点/广播。任务：至少一人交上完整有序列表。无沟通就无解——所以本篇测的是「小策略能否学会沟通」，还不是完整的等预算对比（留给后文）。

团队奖励：成功则按 token 用量打折；**没有**单独奖励发消息。每题 8 次尝试，组内归一优势；同队四个 agent 拿同一优势。

## 结果：更会说，也更省

![训练曲线与双卡 Jobs](../../assets/inline-hf-training-swarms-part1-02.jpg)

75 个 update：成功率约 6.6%→82%；每队生成 token 约 12.8k→8.0k（−37%）；消息与广播反而增加。Checkpoint 75 held-out 约 81%。对照：未训 best-of-8 约 37%、~103k token；训后单次约 82%、~8k——大约 13 倍更省。

HF Jobs 上可用 TRL `async_grpo_s3_aggregation` 复现短跑（约 2×H200 / ~5h / ~$50 量级）。

## 可拿走

1. Swarm 默认问题是**合作增益 vs 预算膨胀**。  
2. 沟通要进策略用 RL 学，不是 prompt 拼出来。  
3. 一起读三条线：成功率、token、沟通结构。  
4. 「一万 agent 出结果」≠ 多 agent 合作证据。

下一篇会侧重评估与分析。现在已有可动手的起点：四小 agent、一可训策略、可检查任务。

## 相关文章

- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[turing-25-ways-vla-robots-faster|25 种让 VLA 机器人更快]]
- [[lenny-pm-first-principles-ai-era|AI 时代 PM 第一性原理]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw 一周年访谈]]
