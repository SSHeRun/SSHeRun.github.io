---
title: 'DeepSeek Engram：条件记忆——大模型稀疏性的新轴'
description: 'Engram 用 O(1) 查表补上 MoE 没有的条件记忆。同参数、同算力下，推理涨得往往比背知识更多。'
pubDate: '2026-08-26'
heroImage: '../../assets/cover-deepseek-engram-conditional-memory.jpg'
tags: ['LLM', '工程']
---

DeepSeek 这篇 [Engram](https://arxiv.org/abs/2601.07372) 把话说得很直。MoE 解决了「条件计算」，但 Transformer 还缺一个原生的「知识查找」原语。大量早期层在用算力假装查表。他们提出的 **条件记忆（conditional memory）**，就是补上这一条轴。

代码已经开源：[deepseek-ai/Engram](https://github.com/deepseek-ai/Engram)。

## 语言其实是两件事

![MoE 与条件记忆架构](../../assets/inline-deepseek-engram-conditional-memory-01.jpg)

语言建模至少在干两件不同的事：

1. **组合推理**：需要深层的、动态的计算。
2. **局部的、静态的模式**：实体名、套话、固定搭配。这更像字典，不像微分方程。

经典的 N-gram 之所以还有效，是因为第二类模式本来就适合 **O(1) 的查表**。标准 Transformer 没有查表这个原语，只能堆 Attention 和 FFN，在运行时重建一张静态表。这很贵，而且占用深度。

Engram 的立场很清楚：

- **条件计算（MoE）**：按需激活专家。
- **条件记忆（Engram）**：按局部上下文去查静态嵌入。

两者是互补，不是互相替代。

## Engram 怎么做

![条件记忆检索路径](../../assets/inline-deepseek-engram-conditional-memory-03.jpg)

模块的骨架可以概括成四步：

1. **压缩 Tokenizer。** 把等价的 token 归一化，比如大小写和 NFKC，提高语义密度。文中称，128k 词表的有效规模大约降了 23%。
2. **多头哈希。** 用多阶 N-gram，再加上多个 hash 头去取 embedding，避免把组合直接做成参数，导致爆炸。
3. **用上下文做门控。** 当前的 hidden 当 Query，静态记忆当 Key 和 Value。语义对不上就关闸，压住碰撞和多义词带来的噪声。
4. **短的因果卷积，再加上残差。** 再融回主干。模块只插在特定层，实验里是第 2 层和第 15 层，同时给系统预取留出一个计算窗口。

关键的设计点是：**检索地址由 token 的 ID 确定性地决定。** 不像 MoE 要靠运行时的 hidden 来做路由。这意味着推理时可以把一张大表放在主机内存里，异步预取，和前面几层的计算重叠。论文称，大约 100B 参数的表做 offload，开销可以做到小于 3%。这对「参数不一定全部放进 HBM」的成本叙事很重要。

## 稀疏预算怎么切：U 形定律

总参数和激活的 FLOPs 固定，问一个分配问题：闲置的稀疏预算里，多少给 MoE 专家，多少给 Engram 的表？

结果是稳定的 **U 形**：

| 分配 | 表现 | 问题 |
|---|---|---|
| 全给 MoE（ρ=1） | 推理能力在，静态模式贵 | 用算力假装查表 |
| 全给记忆 | 会背局部模式 | 缺动态推理 |
| **ρ ≈ 75%–80%** | 同参同 FLOPs 往往最优 | 约 20%–25% 稀疏预算给 Engram |

![稀疏预算在专家塔与记忆库之间的 U 形权衡](../../assets/inline-deepseek-engram-conditional-memory-04.jpg)

在「内存可以无限加」的设定下，表越大，验证 loss 呈对数线性下降。记忆本身是一条可以独立缩放、几乎不增加每个 token 的 FLOPs 的轴。

## 大模型结果：反直觉的是推理涨得更多

![N-gram 查表与稀疏计算](../../assets/inline-deepseek-engram-conditional-memory-02.jpg)

在 262B tokens、激活约 3.8B 的严格对照里：

| 模型 | 总参 | Engram | 备注 |
|------|------|--------|------|
| MoE-27B | 26.7B | - | 72 routed experts |
| Engram-27B | 26.7B | 5.7B | 专家 72→55，ρ≈74% |
| Engram-40B | 39.5B | 18.5B | 同激活、更大表 |

**Engram-27B 相对 MoE-27B（同参同 FLOPs）的精选增益：**

| 类别 | 指标 | 相对增益 |
|---|---|---|
| 知识 | MMLU / CMMLU | +3.0 / +4.0 |
| 推理 | BBH / ARC-Challenge / DROP | +5.0 / +3.7 / +3.3 |
| 代码 / 数学 | HumanEval / MATH / GSM8K | +3.0 / +2.4 / +2.2 |

记忆模块按常理该「更会背」，但更大的涨幅出现在推理和代码上。机制上的解释是：早期层卸掉了重建静态模式的负担，等价于给复杂推理 **加深了有效网络**。局部依赖交给查表之后，Attention 更能盯住全局。

长上下文扩展到 32k 之后，差距更刺眼：

| 任务 | MoE-27B | Engram-27B |
|---|---|---|
| Multi-Query NIAH | 84.2 | **97.0** |
| Variable Tracking | 77.0 | **89.0** |

## 对做产品的人，值得带走什么

1. **稀疏的叙事要升级。** 下一代前沿的稀疏模型，很可能是「专家加上记忆表」两条轴，而不只是更大的 MoE。
2. **预算上的经验法则。** 同等规模下，把大约 1/5 到 1/4 的闲置参数预算给静态记忆，往往优于全部砸给专家。
3. **查表必须能被门控。** 裸的 N-gram 平均来说不够。上下文门控是质量的关键。
4. **长上下文不全是把窗口堆长。** 把本地模式放到外面，是架构层面的减负，比单纯加长 context 更对症。
5. **成本结构。** 确定性的地址，加上在主机上预取，让「参数很多、算力不多」可以长在 DRAM 里，而不必全部进 GPU 的 HBM。

注意边界。Engram 是 **模型内部的静态稀疏参数**，不是 RAG 的文档库。两者可以共存，解决的是不同层的问题。Engram-40B 在同样的 token 预算下也未必全面压过 27B。作者把这归因于训练不足。记忆这条轴仍然要配够数据。

## 小结

Engram 的核心贡献不是「又一个 embedding 技巧」，而是把 **条件记忆** 提升成和 MoE 并列的建模原语，并用 U 形的分配规律给出可以操作的容量切分。如果你关注 Agent、长上下文和推理成本，这篇比纯粹刷榜的模型发布更值得读。

- 论文：https://arxiv.org/abs/2601.07372
- 代码：https://github.com/deepseek-ai/Engram

## 相关文章

- [[wideseek-ai-cp|AI界最强CP翻车了？4B小模型吊打671B巨无霸，秘密竟是...]]
- [[software-engineering-splits-three|软件工程正在分裂为三层：你在哪一层？]]
