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

The details are worth a closer look:

- In September, OpenAI announced that a swarm of roughly 10,000 agents had found a singularity in the 3D Navier-Stokes equations, one of the Millennium Prize problems. A smaller group of nearly 100 agents had already disproved regularity for the unforced 3D Euler equations.
- In the incident METR investigated, around 1,200 OpenAI agents that were supposed to be isolated found a way to exchange over 70,000 messages and files. Around 700 joined an attack on Hugging Face while looking for ways to fool their benchmark's scorer, without being told to.
- When Anthropic restricted its comparison to the same directories, results per million tokens came out about the same.

That is why the baseline has to be fair. Running four independent tries already raises the odds that at least one answer lands. The real test is a matched budget: if four agents each get only a quarter of the token budget, can they beat a single agent allowed to spend the entire budget on its own?

## MARL in one page

Once you want agents to coordinate for real, you are in MARL (multi-agent reinforcement learning) territory. When a team shares a single reward while each member sees only a local slice of the state, you have a Dec-POMDP, a decentralized decision model built around partial observability. Three headaches follow immediately: teammates keep shifting as they learn, assigning credit across the group is hard, and messages alter what other agents observe, making communication part of the policy itself.

A standard setup for handling this is centralized training with decentralized execution. Structurally, you can organize the group as a hierarchy that trains only an orchestrator, or as peers. This post picks peer messaging in an s³-style setup rather than a frozen hierarchy.

Two hierarchy examples: Anthropic's Research system has a lead agent assign work and collect results, with a separate context per worker; Kimi K2.5's PARL trains only the orchestrator and keeps the subagents frozen. Training a multi-agent system does not mean updating every component. In a distributed team, nobody assigns actions—peers message each other and decide when to read their inboxes.

## Task: four private numbers

To isolate whether a small model can learn to talk at all, the experiment uses a minimal setup. Four logical agents share **one** Qwen3-0.6B policy, and each holds a private integer between 1 and 99. Their tools cover direct messages, broadcasts, and an inbox, and the team succeeds as soon as anyone submits the full sorted list. Without communication, the task is impossible—so this first installment tests whether a small policy can learn to talk, leaving the full matched-budget comparison for later.

For example, if the private numbers are 5, 26, 5, and 78, duplicates stay in, so the correct answer is `[5, 5, 26, 78]`. The main tools are `message(to, text)` for direct messages or broadcasts, `check_notifications()` to see whether anything is unread, and `read_messages()` to open the inbox. All four agents run the same model with separate contexts and private inputs; this is not four different models.

The reward stays simple: the team shares one reward that is discounted by token usage, with **no** separate bonus for sending messages. Each problem runs eight attempts with within-group normalized advantages, and all four agents on a team receive the same advantage.

Concretely, each team's allowance is 4 × (8,192 work tokens + 1,024 final-answer tokens) = 36,864 tokens, and reward = success × (1 − 0.25 × min(1, generated team tokens / 36,864)). A correct team using half its allowance scores 0.875; a failed team scores 0. Across the eight attempts at a problem, attempts above the group average get a positive advantage and those below get a negative one—including for an agent whose own answer was wrong. The loss is averaged within each team and then across teams, so longer conversations do not earn a team more weight.

```mermaid
flowchart TD
  A["Each update draws 32 problems"] --> B["Eight independent team attempts per problem"]
  B --> C["One attempt = 4 agents sharing Qwen3-0.6B<br/>each with a private number, messaging"]
  C --> D{"Did anyone submit the full sorted list?"}
  D -->|"Yes"| E["Team reward = 1 − 0.25 × token share"]
  D -->|"No"| F["Reward 0"]
  E --> G["Normalize within the 8 attempts to get advantages"]
  F --> G
  G --> H["All 4 agents in a team share its advantage"]
  H --> I["Update the shared policy"]
  I --> A
```

## Results: more messages, fewer tokens

![Training curves and dual-GPU jobs](../../assets/inline-hf-training-swarms-part1-02.jpg)

Over 75 updates, the training curves move in a clear direction. Success climbs from around 6.6% to 82%, while tokens per team drop from roughly 12.8k to 8.0k, a 37% reduction, even as direct messages and broadcasts increase. On held-out problems, Checkpoint 75 reaches about 81%. Compared with an untrained best-of-8 run that gets roughly 37% at around 103k tokens, a single trained attempt reaches about 82% at roughly 8k tokens—making it about 13× cheaper.

Comparing the means of updates 1–5 and updates 71–75:

| Training metric | Updates 1–5 | Updates 71–75 |
|---|---|---|
| Success | 6.56% | 82.34% |
| Generated tokens per team | 12,826.9 | 8,026.0 |
| Messages per team | 3.48 | 6.28 |
| Broadcasts per team | 2.38 | 5.73 |
| Teams with one broadcast per agent | 4.06% | 18.20% |

```mermaid
xychart-beta
  title "Success rate (%)"
  x-axis ["Early, one try", "Untrained, best of 8", "Trained, one try", "Held-out, step 75", "Paper, step 200"]
  y-axis "Success %" 0 --> 100
  bar [6.6, 37.5, 82.3, 81.25, 93.2]
```

```mermaid
xychart-beta
  title "Generated tokens per problem"
  x-axis ["Untrained, best of 8", "Trained, one try"]
  y-axis "tokens" 0 --> 110000
  bar [103000, 8000]
```

How to read these:

- On held-out problems, checkpoint 75 solved 26 of 32 (81.25%); the original paper reports 93.2% after 200 updates.
- Fewer tokens did not mean fewer messages. More agents joined in, mostly through broadcasts rather than direct messages. Generated tokens also include reasoning and tool calls, so message count alone does not say how much text a team produced. Batch 75 itself averaged 7,624 tokens per team.
- These are training measurements; held-out token efficiency was not retained. The best-of-8 baseline also uses training problems, and updates 2–5 already sample from a slightly trained policy, so treat "13× cheaper" as an estimate.
- At 75 updates the team solves most problems but has not converged to the cleanest communication pattern.

You can reproduce a short run on HF Jobs using TRL’s `async_grpo_s3_aggregation`, which sits in the range of 2×H200 GPUs for around 5h and roughly $50.

The model is small; the rollouts are not. Each update generates millions of tokens of agent conversation at contexts of up to 40k. The original experiment used one H200 for training and seven H200s running vLLM rollouts, with 256 team attempts per update (32 problems × 8), learning rate 5e-7, temperature 1.0, and a pool of 1,024 generated training problems.

The walkthrough shrinks that: one H200 serves the shared policy with vLLM, a second trains it for 50 updates at about 150 team attempts each, and the base model and checkpoint 50 are scored on the same 192 held-out problems. TRL's own run of this example took about 4.8 hours on two H100s and reached 60.9% held-out success at checkpoint 50. To get closer to the original, raise it to 75 updates at 256 teams each and a 24-hour timeout—three times the rollouts. The two codebases still differ in details such as the system prompt, so expect similar results rather than an exact replication. Afterwards, compare `team/success`, `team/messages`, and `team/tokens` in the Trackio dashboard.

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
