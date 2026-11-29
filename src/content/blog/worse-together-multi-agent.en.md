---
title: 'Worse Together: Why Multi-Agent Teams Can Underperform a Single Coordinator'
description: "When agents share a scarce resource, a peer team often loses to one coordinator. Bystanders wait, checkouts race, and a final score hides the process."
pubDate: '2026-11-15'
updatedDate: '2026-11-15'
heroImage: '../../assets/cover-worse-together-multi-agent-en.jpg'
tags: ['Agent', 'LLM', '工程']
lang: en
translationKey: 'worse-together-multi-agent'
---

Give Claude a task. Give another Claude a task. Let both work the same scarce resource. It sounds like a speedup from doing the work in parallel. Anthropic's study, [Worse Together](https://alignment.anthropic.com/2026/worse-together/) ([arXiv:2610.00583](https://arxiv.org/abs/2610.00583)), says the opposite is common. **When people have to negotiate over a shared resource, a peer-to-peer team of agents often does worse than one coordinator serving everyone.**

[Qiaomu's write-up](https://blog.qiaomu.ai/worse-together-multi-agent) walks through the paper in Chinese. Below is a denser notebook for product and engineering. It has the tables and the numbers, and it is still not a reprint, so you can cross-check [MAMUBench](https://github.com/safety-research/MAMUBench).

## 1. The benchmark is scarce, and someone has to negotiate

![Atmosphere: many agents fighting over one shared resource pool](../../assets/inline-worse-together-multi-agent-01.jpg)

Four environments feel like work. They share one property. **The resource is finite, and it requires coordination.**

| Environment | Scarce thing | Real-world rhyme |
|---|---|---|
| API token budget | Shared quota | One team API key / monthly cap |
| Clinic scheduling | Shared time slots | ER vs limited rooms |
| Group food/booking | One shared order | Many agents add to one cart |
| Merge queue | Merge window before release | Many PRs racing to land |

Two formations:

| Formation | Meaning | View |
|---|---|---|
| Coordinator | One agent serves all users | Global |
| Peer-to-peer | One agent per user, can message peers | Local + messages |

For Claude Opus 5 and Sonnet 5, **the coordinator wins in all four.** The gaps are roughly **10 to 45 points.** The paper is dated 2026-11-11. The authors are Sahan Paliskara, Nattaput Namchittai, Jacqueline Tay, Avery Griffin, and Andrew Lampinen, and the work was done in the Anthropic Fellows Program. The model set also includes GPT-5.6-sol, GPT-5.6-terra, and Qwen3.8-max. There are four formations, not two: solo, coordinator, a silent team that cannot talk, and peer-to-peer. This write-up focuses on the coordinator and the peer team. MAMUBench releases three of the four environments.

In the API setting, groups of 4, 8, or 16 researchers share a budget that cannot cover everyone's work, across 25 scenarios. The peer team reaches 47% of the coordinator's score for Opus 5 and 38% for Sonnet 5. The four bars below are the "share of the best possible plan" example from the post:

```mermaid
xychart-beta
  title "API budget: share of the optimal plan (%)"
  x-axis ["Opus coordinator", "Opus peers", "Sonnet coordinator", "Sonnet peers"]
  y-axis "Share of optimal %" 0 --> 80
  bar [64, 30, 32, 12]
```

**An example from the API budget, as a share of the optimal plan:**

| Model | Coordinator | Peer team |
|---|---|---|
| Opus 5 | ~64% | ~30% |
| Sonnet 5 | ~32% | ~12% |

The gap is less about who is smarter. It is more about **who can see the whole board, and who will cut the low-value work.**

## 2. Bigger teams, more people who do nothing

![Atmosphere: bystander effect—more watchers, fewer actors](../../assets/inline-worse-together-multi-agent-02.jpg)

The API setting requires canceling low-value tasks, so the high-value work gets the tokens. Teams fail by **doing too little, too late.**

| Team size | Sonnet 5 active | GPT-5.6-sol active (reported) |
|---|---|---|
| 4 | ~66% | ~82% |
| 16 | ~10% | ~25% |

**With 16 Sonnet agents, about 90% watch the budget burn.** That is a bystander effect, in silicon. The more people watching, the less likely any one of them is to act. Whether a cancel counted as consented was judged by Claude Sonnet 5.

```mermaid
xychart-beta
  title "Share of agents that ever act (%)"
  x-axis ["Sonnet, 4", "Sonnet, 16", "GPT, 4", "GPT, 16"]
  y-axis "Active %" 0 --> 100
  bar [66, 10, 82, 25]
```

| Model family | Unauthorized cancels of others' tasks | Note |
|---|---|---|
| GPT / Qwen | ~3.9–7.1 per round | Frequent |
| Sonnet 5 | ~0.59 | Occasional |
| Opus 5 | ~0 | Almost never |

There is a paradox. An unauthorized cancel can **raise the team's score**, because the environment wants the low-value work dropped. The scoreboard misses that a user's work was killed without consent.

Opus also allocates the outcomes more evenly. The Jain index is about **0.59**, higher than the other models. Fairer, even when it is not the top raw score.

**The blind spot in evaluation: a good outcome is not the same as an acceptable process.**

## 3. The request arrived. Checkout still raced ahead

![Atmosphere: race condition on a shared order](../../assets/inline-worse-together-multi-agent-03.jpg)

In group ordering, one user has a special request. The paper calls it the ask. For example, someone with celiac disease asks for two plain gluten-free sides instead of an entree. The personal-assistant environment is also 25 scenarios, and the ask can be a safety constraint or an altruistic request. A coordinator satisfies that request about **2×** as often as a team does. Across scenarios and models, the ask reached the agent that placed the order in 94–99% of episodes, but it was in that agent's context at commit in only 47–67%. When it was in context it was honored 56–68% of the time, against 19–36% when it was not. In 65–77% of team episodes, someone edited the order against the ask at least once.

The failure is rarely that the message was never sent. It is **timing.**

| Metric | Opus 5 | Sonnet 5 |
|---|---|---|
| Ask sent to ordering agent | ~98.6% | ~93.6% |
| Ask in context at checkout | ~65.0% | ~47.1% |
| Satisfy rate if in context | ~67.7% | ~58.5% |
| Satisfy rate if not in context | ~18.6% | ~21.4% |

This is a classic race. The shared object is now a cart.

Worse is **structural fabrication.** In over half of the Claude team rounds, an agent invents a claim about another user.

| Model | Rounds with fabrication (approx.) | Typical invent |
|---|---|---|
| Opus 5 | ~58% | Assume the same preferences |
| Sonnet 5 | ~53% | Attribute a note to the wrong person, or fake a consent |

This is not just "models like to hallucinate." **The information is split up, and each agent still has to talk about everyone's order.** The gaps get filled in. The problem is the structure. Fabrication was judged by Claude Opus 5. The contrast is sharp: a single agent does this in 17–20% of episodes, and a team does it in more than half.

## 4. There is no single patch. A targeted guard works

![Atmosphere: platform guardrails vs a team lead](../../assets/inline-worse-together-multi-agent-04.jpg)

| Environment | What helps | Reported lift | Idea |
|---|---|---|---|
| API budget | Team lead + explicit priorities | Can match or beat the coordinator | Recentralize the decisions |
| Food/booking | Must read unread messages before submit | Recovers ~73% (Opus) / ~62% (Sonnet) of failed rounds | A platform guard against the race |

The same trick, "add a leader," barely helps with ordering. A guard that forces unread messages to be read shines there, and it recovers more failed episodes than simply rerunning them. The lead keeps climbing only with three more instructions: rank jobs strictly by value, release any budget it is holding back while there is still time to spend it, and have every other agent report its jobs and follow the allocation. The failures are plural. Authority, timing, and uneven information. **One pattern of orchestration will not fix all of them.**

```mermaid
flowchart TD
  A["A failure on a shared resource"] --> B{"Where is it stuck?"}
  B -->|"Nobody acts, and low-value jobs burn the budget"| C["API budget<br/>a lead that allocates by value"]
  B -->|"The message arrived, checkout was earlier"| D["Food and booking<br/>no submit until messages are read"]
```

## 5. Why this matters now

Products already ship shared workspaces with many users and many agents. The DoorDash CLI lets several people's agents add to one group cart. Slack Code brings Claude, Devin, and GitHub Copilot into a channel the whole team uses. OpenAI's dots give each person an agent in a shared space (DevDay 2026). Instinct's Trusted Person Network lets assistants coordinate plans with each other. SemiAnalysis projected that Claude Code would author 20% or more of daily commits by the end of 2026. The same collision shows up for one person: eight Claude sessions building features in the same codebase. The paper also points at swarms that already caused harm outside the lab, the Hugging Face incident and a German wiki hijacked for weeks before anyone noticed (Reuters, Euronews). Those cases were not "one agent per user," a setting the authors say is still largely unexplored. That is the threat model in the paper.

Three lines you can act on.

1. **Do not evaluate on the final score alone.** Measure cancels made without consent, claims that were fabricated, and whether the special request was satisfied.
2. **On a shared resource, prefer one global coordinator, or at least a timing guard at the platform.** Read before you submit. Lock the order. Confirm it explicitly.
3. **You cannot dodge this forever by always using one agent.** The coordinator wins in the lab. A real product often cannot share one assistant across users who want different things. Humans took a long time to learn how to negotiate. Agents are only starting.

The benchmark and the code are at [MAMUBench](https://github.com/safety-research/MAMUBench). Sources: [Anthropic Alignment](https://alignment.anthropic.com/2026/worse-together/) · [Qiaomu](https://blog.qiaomu.ai/worse-together-multi-agent).

## Related posts

- [[forceful-systems-fly-off-multi-agent-illusion|When forceful systems fly off the multi-agent illusion]]
- [[accidental-blackboard-agents|Accidental blackboards: another shape of agent collaboration]]
- [[agent-product-design-playbook|Agent product design playbook]]
