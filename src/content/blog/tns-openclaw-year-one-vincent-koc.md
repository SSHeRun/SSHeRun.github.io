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

几处细节：Clawd 这个名字是拿 Claude 和它的龙虾吉祥物玩的谐音，所以 Anthropic 的法务才来「礼貌」地请他改名。Peter 去 OpenAI 时写道，他完全看得出 OpenClaw 能变成一家大公司，「但这对我没什么吸引力，我骨子里是个做东西的人」。基金会除了上面这些公司，还在和多家实验室以及亚洲、欧洲的科技公司合作。

```mermaid
flowchart TD
  A["2025-11-24 · Peter 提交 Warelay：用 WhatsApp 遥控本机"] --> B["Clawd → 被请改名 → Moltbot"]
  B --> C["2026-01 底 · 定名 OpenClaw"]
  C --> D["2026-02 · Peter 加入 OpenAI，项目转向独立基金会"]
  D --> E["2026-06 · Microsoft 发布 Scout；技能安全研究发表"]
  E --> F["2026-07 · 基金会正式成立，Koc 任首席架构师"]
  F --> G["2026-08 底 · OpenClaw 2.0 发布"]
  G --> H["2026-09 · Meta Muse 上线；OpenClaw Enterprise 发布；Scout 改名 Autopilot"]
  H --> I["2026-11-24 · 一周年"]
```

## Meta Muse：重度借鉴，文件名原样沿用

在开源社区之外，大厂也跟进了类似思路。Meta 的 Muse 被包装成「给普通人的个人 AI agent」。Vibecode CEO 贴出的截图显示，Muse 自己把工作区结构拿来和 OpenClaw 对照，文件名几乎一模一样：`SOUL.md`、`MEMORY.md`、`USER.md`、`IDENTITY.md`、`TOOLS.md`、`HEARTBEAT.md`、`AGENTS.md`、`BOOTSTRAP.md`。Nat Friedman 回应称 Muse 是从零构建的，但承认深受启发，还评价说 Peter「把那些东西想对了」。

OpenClaw 用的是 MIT 许可证，任何人基本都可以随意使用，包括围绕它做自己的产品和服务。Muse 9 月上线，和 OpenClaw 一样，能跨应用替用户办事、保留个人上下文、通过浏览器执行任务。Vibecode 联合创始人兼 CEO Ansh Nanda 直接说它「就是给普通人用的 OpenClaw」，截图里 Muse 还说自己的 `SOUL.md` 有部分内容和 OpenClaw 的高度相似。前 GitHub CEO、现负责 Meta AI 产品与应用研究的 Friedman 说，他 1 月用过 OpenClaw 之后，给 MSL 团队买了几百台 Mac mini；Meta 的目标是把类似 OpenClaw 的体验做得足够安全、足够简单，让更多人能用。

对 Koc 来说，这反而让人松了一口气：外面的炒作和「龙虾热」退潮之后，团队终于能静下心来打磨产品。

## 为何上钩

聊回自己入坑的经过，Koc 当时在 Comet 工作，出于好奇装上试用。早期版本 bug 不少，但他一连用了四五天就停不下来。它不仅能按指令修改自身代码，更关键的是交互手感——用起来像在 WhatsApp 上跟朋友聊天，不像在 ChatGPT 或 Claude 里那样总觉得「还在跟一个 agent 对话」。他最初因为提交安全漏洞引起项目注意，之后成长为第二大代码贡献者，最终全职加入基金会。中间他先成了安全维护者，职责再慢慢扩到整个项目的架构。Peter 至今依然深度参与工程方向的把控。

## 企业：Autopilot、NemoClaw 与 ClawScan

当个人工具开始走进公司，治理与安全就成了必答题。Microsoft 的 Scout（后来并入 Copilot 系的 **Autopilot**）在 OpenClaw 之上补齐了身份与合规能力，并把策略合规性（policy-conformance）代码回馈给了上游；Nvidia 的 NemoClaw 则在其上叠加了 OpenShell。基金会自己也推出了 **OpenClaw Enterprise**——一款开源、可自托管、厂商中立的企业版（目前处于 pre-1.0 阶段），核心是用控制平面（Control Plane）管理多租户、权限与隔离，同时把 Slack 和 WhatsApp 等通道拆成插件，不用就可以不装。

| 产品 | 谁做的 | 在 OpenClaw 之上加了什么 |
|---|---|---|
| Scout → Autopilot | Microsoft | 6 月发布，面向 Microsoft 365 的常驻个人 Agent；补上身份、凭据、访问与安全控制；策略合规检查回馈上游，可对照安全与合规要求生成可审计的结果；9 月随 Copilot 产品线改名 Autopilot |
| NemoClaw | Nvidia | 通过 OpenShell 运行时加上安全、隐私与策略控制 |
| OpenClaw Enterprise | 基金会 | 9 月发布，pre-1.0，目前用于内部试点；让 IT 决定谁能部署 Agent、Agent 能访问什么、行为怎么审计；模型、运行框架和基础设施由企业自选 |

拆成插件的不止 Slack 和 WhatsApp，还有 Matrix 和 Amazon Bedrock：它们都移出了核心依赖路径，只有真正装上这些能力时才会拉进对应依赖。

技能安全的排查结果则更让人警醒。团队对比了 VirusTotal、静态分析与 SkillSpector 三种检测方式，发现它们对公开 skill 的告警高度不一致：只有 **0.69%** 的样本被三者同时标出，高达 **81.9%** 只被其中一方命中。为此团队把多路信号合并成 ClawScan，并公开了数据集与溯源信息。

这项研究由 Koc 和 OpenClaw、Nvidia 的研究者在 6 月发表，覆盖了数万个公开 skill 版本；三种方式分别是 VirusTotal、OpenClaw 自己的静态分析和 Nvidia 的 SkillSpector。Koc 的说法是：「没有一种办法能让一切绝对安全，安全会一直演化，没有一刀切。」

```mermaid
flowchart LR
  A["VirusTotal"] --> S["ClawScan"]
  B["OpenClaw 静态分析"] --> S
  C["Nvidia SkillSpector"] --> S
  D["来源与溯源"] --> S
  E["元数据"] --> S
  F["审核历史"] --> S
  S --> G["合并判断"]
  S --> H["底层数据集公开给外部研究者"]
```

企业里的用法也在变：有的是跨团队、跨项目部署，有的是员工个人自己跑一个实例。企业态度的变化也很有意思：一开始像当年封禁 ChatGPT 一样直接喊「关掉，太危险」，如今已有 Fortune 100 企业和政府部门开始试用。接下来更硬的难题，是个人 agent 与工作 agent 如何在协作日历的同时不越过组织边界——Koc 并不希望看到一个「必须买同一套生态才能互操作」的世界。

## 下一步：降低摩擦，但不做 Muse

![多人共驾同一 agent](../../assets/inline-tns-openclaw-year-one-vincent-koc-02.jpg)

从 2.0 版本开始，团队的发力方向一直是降低上手门槛，做到即点即用（click-and-go）：安装、配置、可选本地模型尽量顺手。但 OpenClaw 不会做成 Muse 那种消费级托管产品——它坚持开源、不替用户背基础设施，由用户自己决定跑在哪里、接哪个模型。

2.0 在 8 月底发布，起初只想简化安装、重做浏览器体验，后来扩成一次大翻修，覆盖记忆、技能、原生应用、插件和安全。之后又陆续推出了更简单的原生安装器和引导流程。目标是装好、配好、需要时接上本地模型就能用，不必花时间配服务器和依赖。

Koc 自己用得比大多数用户都激进，有时会把邮箱、手机、电脑和其他个人数据都交给它。他承认这有风险，但觉得既然在做这种前沿产品，就得比别人更愿意拥抱未知，亲自吃狗粮才能真正理解它。Meta 能替用户管基础设施、把复杂度藏起来；OpenClaw 则想在变简单的同时，保留用户选择运行位置、模型和控制程度的权利。

另一条主线是 **Multiplayer**，支持多人共驾同一个 agent 并共享上下文，基金会内部已有约 50 人在日常使用。这个功能本身就来自基金会内部共享 Agent 会话的实验。至于 3.0 长什么样目前还比较模糊，但决策原则很明确：**什么拖慢了自己开发 OpenClaw，就先解决什么，再把成果回馈给社区。**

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
