---
title: "Green Dashboards, Worse Answers: Latency Is Correctness"
description: 'Error rates can stay flat while answers get worse. RAG thins context, and timeouts cut corrections. Watch TTFT, the tail, and each retrieval stage.'
pubDate: '2026-08-26'
heroImage: '../../assets/cover-redis-monitoring-latency-ai-networks-en.jpg'
tags: ['工程', 'LLM', '工具']
lang: en
translationKey: 'redis-monitoring-latency-ai-networks'
---

Your dashboards look healthy, but users say the AI is getting dumber. That pairing is common in production.

[Redis's post](https://redis.io/blog/monitoring-latency-ai-networks/) is not really about shaving P99 from 200ms to 150ms. The point is this: **in AI networks, latency is often the early signal that answer quality is getting worse.** Under load, retrieval and serving systems degrade quietly. They search a cached subset, fall back to a cheaper ranker, or skip reranking. Requests still return 200. Error rates stay flat. The model gets thinner context.

## Latency is a family of metrics, not one number

![Monitoring looks fine but answers degrade](../../assets/inline-redis-monitoring-latency-ai-networks-01.jpg)

At minimum, split a single LLM call into these:

| Metric | What it captures |
|--------|------------------|
| **TTFT** | Queue, prefill, and network. Long prompts hurt here |
| **ITL** | The gap between streamed tokens. Chat should feel close to reading speed |
| **End-to-end** | The full path: prefill, decode, retrieval, and tools |
| **P95 / P99** | What your slowest users actually feel |

Prefill reads the whole prompt once. Decode writes one token at a time. Under load they slow down for different reasons. **One average hides a regression.**

Research shows a healthy median can still leave about 1% of requests waiting nearly two seconds for the first token. A typical way to set targets: TTFT under about 500ms, and ITL in the tens of milliseconds. **Set a target per metric, so one cannot hide inside another.**

![Tail latency and correctness](../../assets/inline-redis-monitoring-latency-ai-networks-03.jpg)

## Why latency is correctness, not only speed

An overloaded AI system rarely fails outright. It quietly gets worse:

- It searches a subset in memory instead of the full index.
- It switches to a ranker that is faster and less accurate.
- Retries amplify the overload into a cascade.

**RAG** makes the same trade. An ANN index, a cache, or a lighter retriever cuts latency and gives up some accuracy. Slightly worse retrieval means worse context, which means wrong answers even when the pipeline looks green.

**Agents** make it obvious. One self-correcting architecture kept its edge below roughly 25k documents a day. Past that, **a timeout truncated the correction loop**, and most of the advantage over a simpler pipeline vanished. There was no crash. It just got dumber.

Teams that follow SRE practice treat a missed latency SLO as a **failed request**. A slow answer and a wrong answer land in the same bucket.

![What monitoring should change](../../assets/inline-redis-monitoring-latency-ai-networks-04.jpg)

## Where the latency hides

### Retrieval, which is often underestimated

In one characterization of a RAG pipeline, retrieval was **41%** of end-to-end latency:

- Embeddings queue once concurrency rises.
- **Reranking** is the biggest variable. A cross-encoder's cost swings with the candidate count, the batch size, and the hardware. Profile it on its own.

### Inference and tools

In agentic coding, tool execution can dominate, because generation and tools have to run one after the other. **Latency per API call lies.** Measure the end of a program, or the end of a turn.

### Fan-out across services

If each dependency has a 1% chance of a P99 of 1 second, fanning out to 100 services pushes the chance of a slow overall request to about **63%**. That is tail latency at scale. Embeddings, the vector index, the gateway, and tool APIs each add an RPC: serialization, transport, and a queue.

## What to instrument

![Latency curves and tail latency](../../assets/inline-redis-monitoring-latency-ai-networks-02.jpg)

**OpenTelemetry GenAI** is still experimental, and it is a reasonable start:

- `gen_ai.client.operation.duration` is the LLM histogram, split by model.
- `gen_ai.server.time_per_output_token` is latency in the decode phase.

Client-side TTFT is not fully standardized yet. Most teams track it themselves.

**Golden signals:** for a streaming app, measure **how slow a failure is**. A slow failure hurts more than a fast one.

**Percentiles over averages:** one Google service averaged about 50ms, while 5% of requests were 20 times slower, and the average looked fine. P50 is the typical case. P95 and P99 are the worst case.

**For RAG,** instrument embedding, search, and reranking **separately**, so one slow stage does not hide inside the end-to-end number.

## Two ways to protect the retrieval budget

1. **Semantic caching.** A similar query skips the LLM when it hits. That works well for FAQ-style traffic and poorly for an open conversation. Measure the hit rate before you budget the ROI.
2. **Low-latency vector search.** Redis cites a median of about 200ms on a billion-vector workload, at 50 concurrent top-100 queries, including round-trip time. In LangCache scenarios, a hit can be up to about 15 times faster, and inference cost can fall by about 73%.

The post pitches **Redis Iris** as a managed context engine, meaning a semantic cache plus vector search, on Redis you may already run. It is product-forward. The engineering takeaway still holds: **do not let retrieval eat the whole latency budget.**

## Make it a rule: SLOs and error budgets

- Use layered thresholds. A loose one covers most requests. A strict one watches the tail.
- An exhausted error budget can trigger a **feature freeze**, so you ship only reliability fixes.
- Alert on **how fast the budget burns**, not on a raw threshold alone.

GitHub cut Copilot's default toolset from 40 tools to 13 and saw about **400ms lower average latency** in an A/B test. Cutting capability to protect latency is a product decision, and the root of it is reliability.

## Bottom line

Latency in an AI network spans TTFT, ITL, the end-to-end time, and the tail, across retrieval, inference, tools, and fan-out. When any stage slips, the system often trades answer quality for staying up. Monitor each stage, at the tail, with an SLO attached, before users notice the regression.

**Source:** [Why it's important to monitor latency in AI networks](https://redis.io/blog/monitoring-latency-ai-networks/)

## Related posts

- [[stack-overflow-ai-context-architecture-build-buy|Stack Overflow on AI context architecture]]
- [[kdc-knowledge-engineering-not-files|KDC: knowledge engineering is not files]]
- [[cli-ai-revival|CLI: the command-line revival in the AI era]]
- [[software-engineering-splits-three|Software engineering is splitting into three layers]]
