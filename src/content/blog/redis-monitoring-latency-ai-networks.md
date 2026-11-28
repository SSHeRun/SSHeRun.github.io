---
title: '监控看起来正常，答案却在变差：AI 网络里的延迟是正确性问题'
description: '错误率不动，答案却变差。RAG 会换成更薄的上下文，Agent 会因超时少做纠错。TTFT、尾延迟和检索要分开盯。'
pubDate: '2026-08-26'
heroImage: '../../assets/cover-redis-monitoring-latency-ai-networks.jpg'
tags: ['工程', 'LLM', '工具']
---

你的监控一切正常，但用户觉得 AI 越来越「笨」。这在生产环境里太常见了。

[Redis 这篇博文](https://redis.io/blog/monitoring-latency-ai-networks/)的核心，不是「怎么把 P99 从 200ms 压到 150ms」，而是：**在 AI 网络里，延迟往往是答案质量变差的早期信号。** 检索和服务系统习惯在负载下悄悄降级：只搜缓存里的子集，换成更便宜的排序，或者跳过 rerank。请求仍然返回 200 OK，错误率不动，但模型拿到的上下文已经变薄。

## 延迟是一族指标，不是一个数

![监控正常但答案变差](../../assets/inline-redis-monitoring-latency-ai-networks-01.jpg)

单次 LLM 调用，至少要拆开看：

| 指标 | 盯什么 |
|------|--------|
| **TTFT**（首 token 时间） | 排队、prefill 和网络。长 prompt 会直接把它拉长 |
| **ITL**（token 之间的延迟） | 流式输出卡不卡。聊天最好接近阅读速度 |
| **端到端** | prefill、decode，再加上检索和工具的整条路径 |
| **P95 / P99** | 最慢的那些用户真实感受到的体验 |

Prefill 一次性读完整段 prompt。Decode 一个 token 一个 token 地写答案。负载上来之后，它们变慢的原因不一样，**不能用一个平均数糊弄过去**。

有研究指出：中位数看起来健康的时候，仍可能有约 1% 的请求要等近 2 秒才拿到首 token。常见的目标思路是：TTFT 压在半秒这一级，ITL 压在几十毫秒。**目标要按项来设，一项退步不能藏在另一项里面。**

## 为什么延迟是「正确性」，不只是速度

![RAG 检索优雅降级](../../assets/inline-redis-monitoring-latency-ai-networks-03.jpg)

过载的时候，AI 系统很少直接返回 500。它们会**悄悄变差**：

- 搜索改成只搜内存里的子集，不去碰全量索引。
- 换成更快、但更粗糙的排序。
- 重试把过载放大成级联故障。

**RAG** 是同一件事。ANN、缓存、更轻的 retriever，都能把延迟降下来。检索精度一旦掉了，模型就在更差的上下文里推理。整条链路全绿，答案仍然可能是错的。

**Agent** 更直观。某一种自纠错架构，在吞吐低于大约每天 2.5 万份文档时还能保持优势。超过之后，**超时会把纠错的迭代截断**，相对简单流水线的优势基本消失。系统没崩，只是变笨了。

所以要对齐 SRE 的做法：**错过延迟 SLO，就算一次失败的请求。** 慢答案和错答案进同一个桶。

## 延迟藏在哪三层

### 检索（常常被低估）

在一条流水线的拆解里，检索约占端到端延迟的 **41%**：

- Embedding：并发一上来，先排队。
- **Rerank**：最大的变量。cross-encoder 的成本随候选数量、批大小和硬件剧烈变化，必须单独做 profile。

### 推理与工具

在 Agent 写代码的场景里，工具执行可以占主导，因为生成和调用工具被迫串行。**单次 API 的延迟会骗人。** 要测的是一次 program 或一轮 turn 的端到端。

### 跨服务的扇出

单个服务里 1% 的请求 P99 是 1 秒。扇出到 100 个依赖时，整次请求变慢的概率大约是 **63%**（这就是大规模下的尾延迟）。Embedding 服务、向量索引、gateway、工具 API，每一层都加上一次 RPC 的开销。

## 监控清单

![延迟曲线与尾延迟](../../assets/inline-redis-monitoring-latency-ai-networks-02.jpg)

**OpenTelemetry 的 GenAI 规范还在实验阶段**，可以先接上：

- `gen_ai.client.operation.duration`：按模型看 LLM 的直方图
- `gen_ai.server.time_per_output_token`：decode 阶段

客户端的 TTFT 等指标仍然缺少标准，生产环境一般要自己建。

**黄金信号：** 流式场景里，记得看**失败的请求有多慢**。慢的失败比快的失败更伤体验。

**百分位比平均数重要。** 某个 Google 服务平均 50ms，但 5% 的请求慢了 20 倍，平均曲线纹丝不动。P50 看的是典型情况，P95 和 P99 看的是最差的情况。

**RAG 必须拆开：** embedding、search、rerank **按阶段打点**，别让某一环的退化藏在端到端里。

## 守住检索预算的两招

1. **语义缓存。** 相似的 query 命中了，就跳过 LLM。FAQ 这类命中率高，开放对话命中率低。先测命中率，再算 ROI。
2. **低延迟的向量检索。** Redis 公开的数据：十亿向量、50 并发、top-100，中位数大约 200ms（含往返时间）。在 LangCache 的场景里，命中可以快大约 15 倍，推理成本大约降 73%。

博文主推 **Redis Iris**，把它当作托管的 context engine，也就是语义缓存加上向量检索，叠在你已经有的 Redis 上，避免另起一套检索基建。这是产品向的说法。但「检索别吃掉整条延迟预算」这条工程判断是对的。

## 把它写成制度：SLO 和错误预算

- 分层的阈值：宽松的那一层覆盖大部分请求，严格的那一层盯住尾部。
- 错误预算烧尽之后，可以触发**功能冻结**，只发布可靠性修复。
- 告警跟的是**预算烧得有多快**，不是一个裸的阈值。

**GitHub Copilot** 把默认工具从 40 个砍到 13 个，A/B 测试里平均延迟降低了 **400ms**。砍掉能力来保住延迟，是产品决策，根子在可靠性。

## 小结

AI 网络里的延迟，是 TTFT、ITL、端到端和尾延迟加在一起，散落在检索、推理、工具和扇出里。任何一个环节往下滑，系统往往用「更差的答案」去换可用性。按阶段看、按尾部看、并且绑上 SLO，才能在用户抱怨之前抓住质量退步。

**原文：** [Why it's important to monitor latency in AI networks](https://redis.io/blog/monitoring-latency-ai-networks/)

## 相关文章

- [[stack-overflow-ai-context-architecture-build-buy|Stack Overflow 谈 AI 上下文架构]]
- [[kdc-knowledge-engineering-not-files|KDC：知识工程不是文件]]
- [[cli-ai-revival|CLI：AI 时代的命令行复兴]]
- [[software-engineering-splits-three|软件工程正在分裂为三层]]
