---
title: 'DeepSeek Engram: conditional memory as a new sparsity axis'
description: 'Engram adds an O(1) lookup for the conditional memory MoE never had. At the same parameter and compute budget, reasoning often rises more than rote facts.'
pubDate: '2026-08-26'
heroImage: '../../assets/cover-deepseek-engram-conditional-memory-en.jpg'
tags: ['LLM', '工程']
lang: en
translationKey: 'deepseek-engram-conditional-memory'
---

DeepSeek's [Engram](https://arxiv.org/abs/2601.07372) paper is unusually direct. MoE solved conditional compute, but a Transformer still lacks a native primitive for looking knowledge up. A lot of early layers spend FLOPs pretending to be a table. **Conditional memory** is the missing axis.

The code is open: [deepseek-ai/Engram](https://github.com/deepseek-ai/Engram).

## Language is two jobs

![MoE and conditional memory architecture](../../assets/inline-deepseek-engram-conditional-memory-01.jpg)

Language modeling does at least two different things:

1. **Compositional reasoning.** It needs deep, dynamic compute.
2. **Local, static patterns.** Entity names, stock phrases, and fixed collocations. This is more a dictionary than a differential equation.

Classic n-grams still work because the second class is a natural **O(1) lookup**. A standard Transformer has no lookup primitive, so it stacks attention and feed-forward layers to rebuild a static table at runtime. That is expensive, and it burns depth.

Engram's stance:

- **Conditional compute (MoE):** activate experts on demand.
- **Conditional memory (Engram):** look up static embeddings from the local context.

The two complement each other. One does not replace the other.

![Conditional memory retrieval paths](../../assets/inline-deepseek-engram-conditional-memory-03.jpg)

## How Engram works

The module is four steps:

1. **Tokenizer compression.** Normalize equivalent tokens, including case and NFKC, to raise semantic density. The paper says a 128k vocabulary effectively shrinks by about 23%.
2. **Multi-head hashing.** Multi-order n-grams plus several hash heads fetch embeddings, avoiding a combinatorial explosion of explicit parameters.
3. **Context gating.** The current hidden state is the query. Static memory is the key and the value. If the semantics do not line up, the gate closes, which suppresses collisions and noise from words with several meanings.
4. **A short causal convolution, plus a residual.** Fuse it back into the trunk. The module is inserted only at selected layers, layers 2 and 15 in the experiments, which also leaves a compute window for prefetching.

The design that matters: **the retrieval address is a deterministic function of token IDs.** Unlike MoE, it does not route on a hidden state computed at runtime. At inference you can park a huge table in host memory, prefetch it asynchronously, and overlap that with the first few layers. The paper claims tables of about 100B parameters can be offloaded with less than 3% overhead. That is a real cost story. Not every parameter has to live in HBM.

![Engineering trade-offs that matter](../../assets/inline-deepseek-engram-conditional-memory-04.jpg)

## How to split the sparsity budget: a U-shaped law

Hold total parameters and activated FLOPs fixed. How much of the idle sparse budget goes to MoE experts, and how much to Engram tables?

The result is a stable **U-shape**:

| Allocation | Behavior | Failure mode |
|---|---|---|
| All MoE (ρ=1) | Reasoning stays; static patterns are expensive | Compute pretends to be a lookup |
| All memory | Local patterns stick | Dynamic reasoning starves |
| **ρ ≈ 75%–80%** | Often best at same params / FLOPs | ~20%–25% of sparse budget to Engram |

If memory can grow without bound, a larger table gives a log-linear drop in validation loss. Memory is an axis you can scale on its own, and it barely adds FLOPs per token.

## Large-model results: reasoning rises more than you would expect

![N-gram lookup and sparse compute](../../assets/inline-deepseek-engram-conditional-memory-02.jpg)

A strict comparison at 262B tokens, with about 3.8B activated:

| Model | Total params | Engram | Notes |
|-------|--------------|--------|-------|
| MoE-27B | 26.7B | - | 72 routed experts |
| Engram-27B | 26.7B | 5.7B | experts 72→55, ρ≈74% |
| Engram-40B | 39.5B | 18.5B | same activation, bigger table |

**Engram-27B versus MoE-27B, same parameters and same FLOPs, selected gains:**

| Category | Metric | Relative gain |
|---|---|---|
| Knowledge | MMLU / CMMLU | +3.0 / +4.0 |
| Reasoning | BBH / ARC-Challenge / DROP | +5.0 / +3.7 / +3.3 |
| Code / math | HumanEval / MATH / GSM8K | +3.0 / +2.4 / +2.2 |

A memory module "should" help memorization. The larger lifts show up in reasoning and in code. The mechanistic story: early layers drop the job of rebuilding static patterns, which is equivalent to deepening the effective network for hard reasoning. Once a local dependence is a lookup, attention can watch the global picture.

At 32k of context the gap gets louder:

| Task | MoE-27B | Engram-27B |
|---|---|---|
| Multi-Query NIAH | 84.2 | **97.0** |
| Variable Tracking | 77.0 | **89.0** |

## What people building products should take

1. **The sparsity story gets an upgrade.** The next frontier sparse models are likely experts plus memory tables, not only a bigger MoE.
2. **A budget heuristic.** At the same scale, giving about 1/5 to 1/4 of the idle parameter budget to static memory often beats dumping all of it on experts.
3. **Lookup has to be gated.** Raw n-grams are not enough on average. Context gating is the quality lever.
4. **Long context is not only a longer window.** Putting local patterns outside the net is an architectural unload. It is more on target than only adding context length.
5. **The cost structure.** Deterministic addresses plus prefetch on the host let "lots of parameters, little compute" live in DRAM instead of GPU HBM.

A boundary: Engram is **static sparse parameters inside the model**, not a RAG corpus. The two can coexist. They solve different layers. Engram-40B does not always beat the 27B model at the same token budget. The authors blame under-training. The memory axis still needs enough data.

## Bottom line

Engram's contribution is not another embedding trick. It elevates **conditional memory** to a modeling primitive next to MoE, and the U-shaped allocation law gives a usable split of capacity. If you care about agents, long context, and inference cost, this paper is more worth reading than another leaderboard dump.

- Paper: https://arxiv.org/abs/2601.07372
- Code: https://github.com/deepseek-ai/Engram

## Related posts

- [[wideseek-ai-cp|Wide + Deep: why a 4B model can punch up]]
- [[software-engineering-splits-three|Software engineering is splitting into three layers]]
