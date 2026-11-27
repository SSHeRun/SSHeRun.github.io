---
title: '什么是 Agent Memory：大窗口不是记忆'
description: 'Redis 拆 session vs 长期记忆、owner/鉴权、溯源与「文件何时够用」。记忆是模型外可检索可改的事实层；召回只是上下文，不是权限。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-redis-what-is-agent-memory.jpg'
tags: ['Agent', '工程', 'LLM']
lang: zh
translationKey: 'redis-what-is-agent-memory'
---

来源：[What is agent memory?](https://redis.io/blog/what-is-agent-memory/)（Redis Blog · Bhavana Giri · 2026-11-25）

银行客户告诉账单 Agent：「以后退款走银行转账，不要 PayPal。」下周退款 Agent 若取不到这条偏好，客户又要解释一遍。Agent Memory 就是把这类事实放在**模型外**，跨会话、跨 Agent 仍可取用。

## 更大 context ≠ memory

![上下文窗口与外部记忆层](../../assets/inline-redis-what-is-agent-memory-01.jpg)

模型调用之间不保留状态；本轮需要的一切都得当上下文喂入。大窗口只是「能塞更多」，不决定**该塞什么**。把全部历史塞进 prompt：贵、重要事实被淹没，且单条难改——客户改回 PayPal 后，旧偏好仍躺在更早的对话里。

长期记忆层把耐用信息抽成独立可搜记录：按需召回，也可更新/删除单条。

## Session vs 长期记忆

| | Session | Long-term |
|---|---|---|
| 内容 | 有序对话事件 | 结束后仍有用的事实（如退款偏好） |
| 用途 | 解析「那个账户」等指代 | 语义检索 + 过滤，不必重读全文 |
| TTL | 可短 | 可长；与 session 独立 |

Redis Agent Memory：会话超阈值可自动摘要、近端保留全文；抽取按配置节奏在后台跑。

## Owner、鉴权、溯源

![多租户记忆隔离与鉴权](../../assets/inline-redis-what-is-agent-memory-02.jpg)

无主人 → 隐私事故。session / 长期记忆绑定 owner，可用个人/共享 namespace。**应用负责鉴权**：身份来自已认证用户，不是请求体里的不可信字段；每次检索都要验权。

记忆是**上下文不是权限**：召回「偏好转账」≠ 授权打款；核身、审批、交易策略仍由应用执行。

抽取会错，所以要 provenance：链回 session 事件或文档（MemoryETL / chunk / span）。证据说明「当时看到了什么」，不保证记忆句句正确——错了要能查、改、删。

## 文件何时够用

单人、事实少、少变 → Markdown 往往更好（如编码助手记项目约定，可检可改）。

多客户时不够：隔离、单一权威源、多 Agent 共享、每请求鉴权、按 owner 删除。这时才需要专用 memory 服务。

## Redis 怎么分工（Iris）

应用同步追加对话事件（首事件 `actorId` 定 owner），不等待摘要/抽取。后台摘要与抽长期记忆；可与已有记忆去重/更新；应用也可直接写入权威事实。稍后用认证客户的 owner ID 召回，塞进本轮 context。Session 与 LTM 独立 TTL——聊天可过期，偏好可留。

配套：**Lens** 追踪检索→prompt→模型→工具；**Playbooks** 让建议流程经评审发布后才能被 Agent 取用。

## 可拿走

1. 别用无限 context 冒充记忆；要可检索、可改、可删的事实层。  
2. 分清会话流水与长期事实，TTL 分开。  
3. Owner + 鉴权 +「记忆≠授权」三条硬规矩。  
4. 抽取必须可溯源。  
5. 个人工具用文件；多租户/合规上服务。

## 相关文章

- [[jcg-coding-agents-browser-verify|编程 Agent 浏览器验证]]
- [[hf-training-swarms-part1|训多 Agent 学会沟通]]
- [[latent-linear-issue-tracking-dead|Linear：Issue Tracking 已死]]
- [[worse-together-multi-agent|多 Agent 越帮越忙]]
