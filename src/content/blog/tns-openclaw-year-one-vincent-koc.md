---
title: 'The New Stack：OpenClaw 一周年——首席架构师 Vincent Koc 访谈'
description: 'OpenClaw 首席架构师 Vincent Koc 一周年访谈：拆解从 Warelay 到基金会、Meta Muse 同名文件、企业治理与多人协作。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-tns-openclaw-year-one-vincent-koc.jpg'
tags: ['OpenClaw', 'Agent', '开源']
lang: zh
translationKey: 'tns-openclaw-year-one-vincent-koc'
---

来源：[OpenClaw at one: its chief architect on a year of explosive growth…](https://thenewstack.io/openclaw-vincent-koc-interview/)（The New Stack · Paul Sawers · 2026-11-24）

恰逢 Warelay 首次提交代码满一周年，The New Stack 采访了 OpenClaw Foundation 首席架构师 Vincent Koc。对话覆盖了过去一年从「龙虾狂热」到企业试点的起伏，也谈到了 Meta Muse 沿用同款文件名以及多人协作功能 Multiplayer。

## 一年：从中继工具到独立基金会

![个人 agent 与企业治理](../../assets/inline-tns-openclaw-year-one-vincent-koc-01.jpg)

时间线从 2025-11-24 起步。那天 Peter Steinberger 提交了 Warelay，用来通过 WhatsApp 远程控制本机。项目随后短暂叫过 Clawd（后来 Anthropic 礼貌要求改名），又改名 Moltbot，直到 2026 年 1 月底才正式定名为 OpenClaw。2 月 Peter 加入 OpenAI，项目随之转向独立基金会运作；7 月基金会正式成型，由 Koc 出任首席架构师。目前赞助与参与方包括 OpenAI、GitHub 和 Nvidia，核心维护者来自 Microsoft、Tencent、Atlassian 等公司。外界常把它的吸引力概括为独立、开源、非 VC（风险投资）驱动——就像「另一个 Linux 或 Mozilla」。

## Meta Muse：重度借鉴，文件名原样沿用

在开源社区之外，大厂也跟进了类似思路。Meta 的 Muse 被包装成「给普通人的个人 AI agent」。Vibecode CEO 贴出的截图显示，Muse 自己把工作区结构拿来和 OpenClaw 对照，文件名几乎一模一样：`SOUL.md`、`MEMORY.md`、`USER.md`、`IDENTITY.md`、`TOOLS.md`、`HEARTBEAT.md`、`AGENTS.md`、`BOOTSTRAP.md`。Nat Friedman 回应称 Muse 是从零构建的，但承认深受启发，还评价说 Peter「把那些东西想对了」。

对 Koc 来说，这反而让人松了一口气：外面的炒作和「龙虾热」退潮之后，团队终于能静下心来打磨产品。

## 为何上钩

聊回自己入坑的经过，Koc 当时在 Comet 工作，出于好奇装上试用。早期版本 bug 不少，但他一连用了四五天就停不下来。它不仅能按指令修改自身代码，更关键的是交互手感——用起来像在 WhatsApp 上跟朋友聊天，不像在 ChatGPT 或 Claude 里那样总觉得「还在跟一个 agent 对话」。他最初因为提交安全漏洞引起项目注意，之后成长为第二大代码贡献者，最终全职加入基金会。Peter 至今依然深度参与工程方向的把控。

## 企业：Autopilot、NemoClaw 与 ClawScan

当个人工具开始走进公司，治理与安全就成了必答题。Microsoft 的 Scout（后来并入 Copilot 系的 **Autopilot**）在 OpenClaw 之上补齐了身份与合规能力，并把策略合规性（policy-conformance）代码回馈给了上游；Nvidia 的 NemoClaw 则在其上叠加了 OpenShell。基金会自己也推出了 **OpenClaw Enterprise**——一款开源、可自托管、厂商中立的企业版（目前处于 pre-1.0 阶段），核心是用控制平面（Control Plane）管理多租户、权限与隔离，同时把 Slack 和 WhatsApp 等通道拆成插件，不用就可以不装。

技能安全的排查结果则更让人警醒。团队对比了 VirusTotal、静态分析与 SkillSpector 三种检测方式，发现它们对公开 skill 的告警高度不一致：只有 **0.69%** 的样本被三者同时标出，高达 **81.9%** 只被其中一方命中。为此团队把多路信号合并成 ClawScan，并公开了数据集与溯源信息。企业态度的变化也很有意思：一开始像当年封禁 ChatGPT 一样直接喊「关掉，太危险」，如今已有 Fortune 100 企业和政府部门开始试用。接下来更硬的难题，是个人 agent 与工作 agent 如何在协作日历的同时不越过组织边界——Koc 并不希望看到一个「必须买同一套生态才能互操作」的世界。

## 下一步：降低摩擦，但不做 Muse

![多人共驾同一 agent](../../assets/inline-tns-openclaw-year-one-vincent-koc-02.jpg)

从 2.0 版本开始，团队的发力方向一直是降低上手门槛，做到即点即用（click-and-go）：安装、配置、可选本地模型尽量顺手。但 OpenClaw 不会做成 Muse 那种消费级托管产品——它坚持开源、不替用户背基础设施，由用户自己决定跑在哪里、接哪个模型。另一条主线是 **Multiplayer**，支持多人共驾同一个 agent 并共享上下文，基金会内部已有约 50 人在日常使用。至于 3.0 长什么样目前还比较模糊，但决策原则很明确：**什么拖慢了自己开发 OpenClaw，就先解决什么，再把成果回馈给社区。**

## 可拿走

1. 这套工作区 Markdown 文件套件，已经被大厂的跟进验证成了一套成立的产品心智模型。
2. 开源个人 agent 和托管消费产品走的是两条不同的路；权限治理、插件化与安全扫描才是进企业的入场券。
3. 安全检测没有银弹，把多种扫描信号合并起来，比迷信单一扫描器更靠谱。
4. 厘清个人 agent 与工作 agent 之间的边界，比再多写一个 skill 难得多。
5. 用内部重度自用（dogfood）来驱动产品路线图。

## 相关文章

- [[lenny-openclaw-executives-1pct|How I AI：OpenClaw 高管版]]
- [[lenny-pm-first-principles-ai-era|AI 时代 PM 第一性原理]]
- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots 软文]]
