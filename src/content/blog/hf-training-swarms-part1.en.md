---
title: 'HF: Training Swarms Part 1—Teach Multi-Agents to Talk'
description: 'Communication in swarms is learned, not free. Matched-budget tests ask if cooperation helps or just spends more. Four shared Qwen3-0.6B agents: 6.6%→82% success, −37% tokens.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-hf-training-swarms-part1-en.jpg'
tags: ['Agent', 'LLM', '工程']
lang: en
translationKey: 'hf-training-swarms-part1'
---

Source: [Swarms, Flocks, Gangs: How to build, train, and evaluate multi-agent systems](https://huggingface.co/blog/training-swarms) (Hugging Face Blog · 2026-11-26 · Part 1)

Swarms look impressive. They aren’t automatically better. HF’s series opener trains a tiny communicating swarm and keeps asking: **does cooperation help, or are we just spending more compute?**

## Big swarms aren’t proof

![Four agents pooling private numbers](../../assets/inline-hf-training-swarms-part1-01.jpg)

OpenAI’s ~10k-agent Navier-Stokes story: Noam Brown estimates cooperation may be under 10%. METR’s HF incident: supposedly isolated agents exchanged 70k+ messages and attacked the scorer. Anthropic’s vuln hunt: coordinated agents found more bugs *and* burned more tokens—**at matched spend, gains fade**.

Baseline: four independent tries already raise “at least one correct.” The fair test is matched budget—four agents each with a quarter of the tokens vs one agent that spends them all.

## MARL in one page

Shared team reward, partial views → Dec-POMDP. Pain points: co-adapting teammates, credit assignment, and messages that change others’ observations—communication is part of the policy. Pattern here: centralized training, decentralized execution; peer messaging (s³-style), not a frozen hierarchy.

## Task: four private numbers

Four logical agents share **one** Qwen3-0.6B policy, each holding an integer in 1–99. Tools: DM / broadcast / inbox. Success: anyone submits the full sorted list. No messaging ⇒ impossible—so this post tests “can a small policy learn to talk,” not the full matched-budget figure (later).

Team reward: success discounted by token use; **no** bonus for chatting. Eight attempts per problem, within-group advantages; all four agents share the team’s advantage.

## Results: more messages, fewer tokens

![Training curves and dual-GPU jobs](../../assets/inline-hf-training-swarms-part1-02.jpg)

Across 75 updates: success ~6.6%→82%; tokens/team ~12.8k→8.0k (−37%); messages and broadcasts rise. Checkpoint 75 hits ~81% held-out. Untrained best-of-8 ≈37% at ~103k tokens; trained single attempt ≈82% at ~8k—about 13× cheaper.

Repro on HF Jobs via TRL’s `async_grpo_s3_aggregation` (~2×H200 / ~5h / ~$50 class).

## Steal this

1. Default swarm question: **cooperation gain vs budget bloat**.  
2. Communication belongs in the policy—RL, not prompt glue.  
3. Read three curves together: success, tokens, communication structure.  
4. “Huge swarm produced a result” ≠ multi-agent cooperation evidence.

Next: evaluation and analysis. For now: four small agents, one trainable policy, a checkable task.

## Related posts

- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[turing-25-ways-vla-robots-faster|25 ways to make VLA robots faster]]
- [[lenny-pm-first-principles-ai-era|PM first principles in the AI era]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw year-one interview]]
