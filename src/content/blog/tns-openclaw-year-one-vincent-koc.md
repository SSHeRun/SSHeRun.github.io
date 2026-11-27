---
title: 'The New Stack：OpenClaw 一周年——首席架构师 Vincent Koc 访谈'
description: 'Warelay→基金会；Meta Muse 抄同款 workspace 文件名；Enterprise + ClawScan；2.0 降摩擦与 Multiplayer。开源个人 agent 与消费托管不是一条路。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-tns-openclaw-year-one-vincent-koc.jpg'
tags: ['OpenClaw', 'Agent', '开源']
lang: zh
translationKey: 'tns-openclaw-year-one-vincent-koc'
---

来源：[OpenClaw at one: its chief architect on a year of explosive growth…](https://thenewstack.io/openclaw-vincent-koc-interview/)（The New Stack · Paul Sawers · 2026-11-24）

恰逢 Warelay 首 commit 一周年，The New Stack 采访 OpenClaw Foundation 首席架构师 Vincent Koc：从龙虾狂热到企业试点，从 Meta Muse「抄文件名」到 Multiplayer。

## 一年：中继 → 基金会

![个人 agent 与企业治理](../../assets/inline-tns-openclaw-year-one-vincent-koc-01.jpg)

2025-11-24，Peter Steinberger 提交 Warelay——用 WhatsApp 遥控本机。短暂叫过 Clawd（Anthropic 礼貌要求改名）、Moltbot，2026 年 1 月底定名 OpenClaw。2 月 Peter 进 OpenAI，项目走独立基金会；7 月基金会成型，Koc 任首席架构师。赞助与参与方包括 OpenAI、GitHub、Nvidia，维护者来自 Microsoft、Tencent、Atlassian 等。吸引力常被概括成：独立、开源、非 VC——「另一个 Linux / Mozilla」。

## Meta Muse：重度灵感，文件名照抄

Muse 被称「给普通人的个人 AI agent」。Vibecode CEO 截图显示它自比 workspace 与 OpenClaw 一致：`SOUL.md`、`MEMORY.md`、`USER.md`、`IDENTITY.md`、`TOOLS.md`、`HEARTBEAT.md`、`AGENTS.md`、`BOOTSTRAP.md`。Nat Friedman 承认 heavily inspired，并说 Peter「把那些东西想对了」。

Koc 反而松一口气：hype 和 lobster fever 退了，才能专心做产品。

## 为何上钩

Koc 在 Comet 时装上试用：bug 多，但连用四五天。能按指令改自身代码；更重要的是手感——像 WhatsApp 聊朋友，不像跟 ChatGPT/Claude「还在跟 agent 说话」。他先报安全洞引起注意，后来成为第二大代码贡献者，再全职进基金会。Peter 仍深度参与工程方向。

## 企业：Autopilot、NemoClaw、ClawScan

Microsoft 的 Scout（后并入 Copilot 系 **Autopilot**）基于 OpenClaw 加身份与合规，并把 policy-conformance 送回上游。Nvidia 的 NemoClaw 叠加 OpenShell。基金会推出 **OpenClaw Enterprise**（开源、自托管、厂商中立，pre-1.0）：Control Plane 管多租户、权限与隔离；Slack/WhatsApp 等拆成插件——不用不装。

技能安全研究更扎心：VirusTotal / 静态分析 / SkillSpector 对公开 skill 的标记高度不一致——仅 **0.69%** 三者皆标，**81.9%** 只被一方标中。合并成 ClawScan 并公开数据集。企业起初像禁 ChatGPT：「关掉，危险」；现已有 Fortune 100 与政府侧使用。下一硬题：个人 agent 与工作 agent 如何协作日历又不越界——Koc 不想看到「买生态才能互操作」的世界。

## 下一步：降摩擦，不做 Muse

![多人共驾同一 agent](../../assets/inline-tns-openclaw-year-one-vincent-koc-02.jpg)

2.0 起持续朝 click-and-go：装、配、可选本地模型。不会做成 Muse 那种托管消费产品——开源、不背用户基建、你决定跑哪/用哪模型。**Multiplayer**：多人共驾同一 agent、共享上下文；基金会约 50 人已在用。3.0 仍模糊，原则清楚：**什么拖慢自己做 OpenClaw，就先解什么，再还给社区。**

## 可拿走

1. Workspace md 套件已被大厂验证为产品心智模型。  
2. 开源个人 agent ≠ 消费托管；治理、插件化、扫描才是企业入场券。  
3. 安全没有银弹——多信号合并优于迷信单一扫描器。  
4. 个人 vs 工作 agent 边界，比再多一个 skill 更硬。  
5. Dogfood 驱动路线图。

## 相关文章

- [[lenny-openclaw-executives-1pct|How I AI：OpenClaw 高管版]]
- [[lenny-pm-first-principles-ai-era|AI 时代 PM 第一性原理]]
- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots 软文]]
