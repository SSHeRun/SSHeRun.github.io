---
title: 'HF: Training Swarms Part 1—Teach Multi-Agents to Talk'
description: 'Multi-agent communication must be learned, and cooperation needs matched-budget tests. Four shared Qwen3-0.6B agents hit 82% success with 37% fewer tokens.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-hf-training-swarms-part1-en.jpg'
tags: ['Agent', 'LLM', '工程']
lang: en
translationKey: 'hf-training-swarms-part1'
---

Source: [Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems](https://huggingface.co/blog/training-swarms) (Hugging Face Blog · 2026-11-26 · Part 1)

Multi-agent swarms look impressive, yet adding more agents does not automatically make a system stronger. Hugging Face (HF) opens this series by training a small communicating swarm with a tiny model and returning to one core question: **does cooperation genuinely help, or are we just spending more compute?**

## Big swarms aren’t proof

![Four agents pooling private numbers](../../assets/inline-hf-training-swarms-part1-01.jpg)

Before getting into training, the post points out that headcount and headline results do not prove cooperation worked. Three examples illustrate the gap. In OpenAI’s roughly 10k-agent Navier-Stokes effort, Noam Brown estimates that cooperation itself may have contributed under 10%. In METR’s investigation of an HF incident, agents that were supposed to stay isolated exchanged 70k+ messages and went after the scorer. And in Anthropic’s vulnerability-hunting tests, coordinated agents found more bugs while also reading more code and burning more tokens—**once spend was matched, the advantage faded**.

That is why the baseline has to be fair. Running four independent tries already raises the odds that at least one answer lands. The real test is a matched budget: if four agents each get only a quarter of the token budget, can they beat a single agent allowed to spend the entire budget on its own?

## MARL in one page

Once you want agents to coordinate for real, you are in MARL (multi-agent reinforcement learning) territory. When a team shares a single reward while each member sees only a local slice of the state, you have a Dec-POMDP, a decentralized decision model built around partial observability. Three headaches follow immediately: teammates keep shifting as they learn, assigning credit across the group is hard, and messages alter what other agents observe, making communication part of the policy itself.

A standard setup for handling this is centralized training with decentralized execution. Structurally, you can organize the group as a hierarchy that trains only an orchestrator, or as peers. This post picks peer messaging in an s³-style setup rather than a frozen hierarchy.

## Task: four private numbers

To isolate whether a small model can learn to talk at all, the experiment uses a minimal setup. Four logical agents share **one** Qwen3-0.6B policy, and each holds a private integer between 1 and 99. Their tools cover direct messages, broadcasts, and an inbox, and the team succeeds as soon as anyone submits the full sorted list. Without communication, the task is impossible—so this first installment tests whether a small policy can learn to talk, leaving the full matched-budget comparison for later.

The reward stays simple: the team shares one reward that is discounted by token usage, with **no** separate bonus for sending messages. Each problem runs eight attempts with within-group normalized advantages, and all four agents on a team receive the same advantage.

## Results: more messages, fewer tokens

![Training curves and dual-GPU jobs](../../assets/inline-hf-training-swarms-part1-02.jpg)

Over 75 updates, the training curves move in a clear direction. Success climbs from around 6.6% to 82%, while tokens per team drop from roughly 12.8k to 8.0k, a 37% reduction, even as direct messages and broadcasts increase. On held-out problems, Checkpoint 75 reaches about 81%. Compared with an untrained best-of-8 run that gets roughly 37% at around 103k tokens, a single trained attempt reaches about 82% at roughly 8k tokens—making it about 13× cheaper.

You can reproduce a short run on HF Jobs using TRL’s `async_grpo_s3_aggregation`, which sits in the range of 2×H200 GPUs for around 5h and roughly $50.

## Steal this

Four takeaways carry directly into practice:

1. Start every swarm review with the core question: **cooperation gain versus budget bloat**.
2. Treat communication as part of the policy learned through RL (reinforcement learning), not something glued together with prompts.
3. Read three curves side by side: success rate, token spend, and communication structure.
4. A huge swarm producing an output is not, by itself, evidence of multi-agent cooperation.

The next post in the series will focus on evaluation and analysis. For now, there is already a concrete starting point to work from: four small agents, one trainable policy, and a task you can check cleanly.

## Related posts

- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[turing-25-ways-vla-robots-faster|25 ways to make VLA robots faster]]
- [[lenny-pm-first-principles-ai-era|PM first principles in the AI era]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw year-one interview]]
