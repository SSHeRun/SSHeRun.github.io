---
title: "Lovable CTO：SaaS 的未来是 Agent 能调用的 Capabilities"
description: 'Lovable ARR 超 5 亿美元后转向 MCP Capabilities，CTO Fabian Hedin 谈公司大脑、双接口与权限安全。'
pubDate: '2026-08-27'
heroImage: '../../assets/cover-lovable-future-saas-agent-capabilities.jpg'
tags: ['Agent', '产品', '创业']
lang: zh
---

Lovable 最早出名，是因为用户用自然语言就能生成 Web 应用。

但 CTO Fabian Hedin 最近在 Latent Space 的访谈里讲了一个有些反直觉的方向：**Lovable 正在为一个「越来越少人直接打开传统 App」的世界做准备。** 这并不意味着应用本身会消失，真正变化的是用户进入软件的入口。

![AI 与 SaaS 能力网络抽象图](../../assets/inline-lovable-future-saas-agent-capabilities-01.jpg)

## 一个应用，两个接口

为了适应这种入口变化，Lovable 现在会把已发布应用里的选定函数，通过**托管 MCP Server**（MCP 即模型上下文协议）暴露成工具接口。

他们把这种功能单元叫做 **Capability**，指的是应用里对 Agent 有直接价值、可以被直接调用的部分。人类用户不必专门打开图形界面，ChatGPT、Claude 这类支持 MCP 的客户端就能直接去调用它。

落到产品形态上，这就成了典型的双入口设计：

- **人类入口**：继续保留传统的 UI 界面，方便人直接操作。
- **Agent 入口**：通过 MCP 工具接口对外开放，让 AI 客户端直接调用。

这和 [[dual-entry-human-agent-design|LibTV 的人类画布与 Agent Skills]] 思路一致，区别在于 Lovable 把能力封装在了 MCP 这一层。

## 三年里用户造了什么

这套转向背后，是平台过去几年的快速演进。Lovable 从 2023 年的 GPT Engineer 开源项目起步，在 2024 年底更名为 Lovable。Hedin 认为，变化之所以这么快，来自两股叠加的力量：

1. 应用层每隔几个月就会推出新能力。
2. 底层大语言模型（LLM）本身也在持续变强。

顺着这两股力量，用户在平台上的使用路径也一路往前推演：一开始只是用来搭原型，接着做成最小可行产品（MVP），再后来长成真正能收费的产品，如今已经延伸到企业内部运营软件。

最后这一类包括客户关系管理系统（CRM）、管理后台和客服台。也就是说，用户用它做的不只是面向外部客户的产品，还包括**公司运营背后那一层**。

从 2026-08 披露的数据看，这种增长规模已经非常显眼：平台年度经常性收入（ARR）run rate 超过 **5 亿美元**，累计项目数有 **6000 万+**，Fortune 500 企业里近三分之二的员工用过 Lovable。Menlo 也刚领投了 **4 亿美元**的 Series C 融资，公司估值达到 **133 亿**。

## 「公司大脑」：一个入口干所有事

当越来越多公司把内部工具搬上来之后，Lovable 顺势提出了一个更大的愿景，叫做 **Digital Brain for Your Team**——把团队日常要用的各种工具收拢到一个统一入口里。

要撑起这个「公司大脑」，需要两样核心东西：

1. **尽可能完整的上下文**，覆盖你个人、所在公司以及外部世界的信息。
2. **足够丰富的 Capabilities**，既包含通用任务，也包含组织自己的专属操作。

Hedin 在访谈里总结了一句话：**「你构建的一切，都能以 Agentic 方式复用。」**

按这个思路，平台要做的不是让你为每个任务单独造一个 Agent，而是**把所有 Capabilities 串进同一个 Agent 里调度**。

他们自己已经在内部用上了这套模式。比如支持团队用来给用户发放 credits、管理平台的后台功能，现在都可以直接通过 Lovable 内部 Agent 调用。而且这个 Agent 还能做异步自我调度：比如先安排自己过一会儿再回头检查部署状态，查完再回到同一个会话里汇报结果。

## 竞争：编排容易，连接才难

当然，盯着「公司大脑」这个方向的不止 Lovable 一家。Vercel 的 `@v`、v0，还有 Cloudflare 的 Agent 工作流，大家都在往这个方向走。

面对竞争，Hedin 认为 Lovable 的切入点在于：**成为最适合构建 Agent 所需 Capabilities 的地方。** 在他看来，编排本身相对简单，真正难的是把外部能力连对、建稳，并且做到长期可靠、可复用。

也正因为如此，他在访谈里刻意少用「Agent」这个词。听起来它像一个在干活的员工，但拆到底层，核心其实是如何把正确的上下文和对应的 Capabilities 准确连起来。

## 安全：Connectors 与权限图

一旦 Agent 可以直接调用各种业务能力，随之而来的最大风险就是**越权访问**。

举个实际场景：如果有员工用 Lovable 做了一个连接公司 Slack 的应用，系统就必须确保个人私信或机密频道里的信息不会漏进「公司大脑」。

为了解决权限隔离，Lovable 通过 **Connectors** 连接外部系统，其中最核心的机制叫做 **App User Connector**：

- 保留每个用户在源系统里的真实身份和原有权限，不做越权代持。
- 凭证统一在服务端加密存储，全部交由 Connector Gateway 管理。
- 生成出来的应用只能拿到短期、绑定具体用户的 key，完全碰不到原始 credentials。

> 「我们把连接外部系统和正在编写的应用代码分开——应用只跟 Lovable 平台交互，应用本身拿不到那些凭证。」

要让这套机制跑稳，平台底层还得维护一张权限图谱（permissioning graph），用来明确界定谁在什么上下文里可以调用哪项 Capability。

![企业软件与 Agent 连接器安全架构](../../assets/inline-lovable-future-saas-agent-capabilities-02.jpg)

## SaaS 会消失吗？

聊到入口收敛，一个绕不开的问题是：传统 SaaS 会不会因此消失？Hedin 的判断相当务实：

- 人类以后会越来越多地通过 AI 层来使用软件。
- 大家在浏览器里打开的标签页数量会明显收敛，但各个领域的垂直能力依然值钱。
- 有一部分传统 SaaS 会抗拒这个趋势，继续死守原来的界面形态。
- Lovable 自己则打算做一个开放平台，让任何人都能接入并使用。

他给 SaaS 公司的建议很直接：**「SaaS 公司要更专注为 AI 提供能用的铲子（shovel）。」**

换句话说，只做一个给人看的 Dashboard 已经不够了，接下来必须把**可被 Agent 可靠调用的 Capability** 当成一等公民来设计。

## 对做产品的人意味着什么

落回具体产品实践，Hedin 的这番分享有几点值得参考：

1. **从 Day 1 就设计 Agent 接口**：把 MCP 和工具调用纳入初始架构，别等到产品成熟了再回头补。
2. **把核心能力原子化**：像发放 credits、查询订单、修改配置这类操作，每个动作都应该封装成独立的 Capability。
3. **把凭证和生成代码隔离开**：生成出来的应用不应该直接持有长期有效的 API Key。
4. **把精力花在可靠能力上**：编排层很快会变卷，真正能沉淀下来的护城河是稳定可靠的 Capabilities。

SaaS 接下来的机会，也许不再是「再做一个更好看的网页标签」，而是**把自己的垂直能力做成别人「公司大脑」里随时能拼上去的一块乐高**。

---

*来源：[Lovable CTO: The Future of SaaS Is Apps That Agents Can Use](https://www.latent.space/p/lovable-future-of-saas) · Latent Space（2026-08-26）*

## 相关文章

- [[dual-entry-human-agent-design|产品的两个入口：为什么 AI 时代要同时为人类和 Agent 设计]]
- [[software-not-valuable-ai-era|AI 时代软件不值钱了？]]
- [[ai-native-saas-after-agent-hype|Agent 热潮退烧后：牌桌留给 AI-native]]
- [[cloudflare-x402-agent-spending|Agent 开始自己掏钱：Cloudflare x402]]
