---
title: 'Wide + Deep: why a 4B model can punch up'
description: "DeepSeek taught models to think in depth. A Tsinghua team says depth is not enough. A 4B setup can stand next to 671B by dividing the work."
pubDate: '2026-03-27'
heroImage: '../../assets/cover-wideseek-ai-cp-en.jpg'
tags: ['LLM', 'Agent']
lang: en
translationKey: 'wideseek-ai-cp'
---

> **In one line:** DeepSeek-R1 used depth scaling to show that AI can think. Tsinghua's WideSeek-R1 shows it also has to cast a wide net. A 4B setup standing next to 671B is not brute force. It is teaching the system to divide the work.

![Deep dig vs wide spread](../../assets/inline-wideseek-ai-cp-01.jpg)

---

## The oldest pair in computer science is back

If you took a course in data structures, you remember this pair.

- **Depth-first search, DFS.** One path, all the way to the wall. No turning back.
- **Breadth-first search, BFS.** Lay out every possibility first.

They are the yin and yang of the field.

- DFS is good at **digging into detail.** Sudoku. Mazes.
- BFS is good at **scanning the whole graph.** Shortest paths. Social networks.

In 2026 that old pair was picked up again in AI, and it started a real argument.

---

## DeepSeek-R1: depth, taken to the end

In 2025, DeepSeek-R1 landed. It shocked the field with depth scaling.

- Make the model think slowly, the way a person does.
- Reason one step at a time, one layer at a time.
- Beat a lot of rivals on hard logical tasks.

That is classic **DFS thinking.**

> To solve this, dig the first branch all the way. If it fails, backtrack. Repeat until you have an answer.

What DeepSeek-R1 argues is this. Bigger is not always better. Deeper can be smarter.

---

## Is depth enough?

A team from Tsinghua and Infinigence asked the awkward question.

> If the job needs deep reasoning and also very wide gathering of information, is one giant model still the best answer?

Here is an example. The job is to build a timeline of global AI events in 2025.

**DeepSeek-R1 does it as DFS.**

- Dig January to the bottom, then February.
- The strength is that each month is complete.
- The cost is that it is slow, and easy to get stuck in a hole.

**The ideal is BFS.**

- Send twelve small helpers, one month each.
- Gather in parallel, and merge at the end.
- The strength is speed, and wide coverage.
- The cost is that you need a way to coordinate.

That is the advantage of BFS. Cast a wide net. Catch more fish.

---

## WideSeek-R1: teach the model to divide the work

Tsinghua's answer is a multi-agent system.

The idea has three parts.

1. Do not send one giant model in alone.
2. Stand up a small task force of AI.
3. Each agent owns a slice. Merge at the end.

It is like a product squad. The product person owns the need. Design owns the interface. Engineering owns the build. Testing owns quality.

**WideSeek-R1 is deep reasoning, plus wide collaboration.**

---

## The number that stings: how 4B stands next to 671B

**This is WideSeek-R1's scorecard.**

| Model | Parameters | Performance |
|-------|------------|-------------|
| DeepSeek-R1 | 671B | baseline |
| WideSeek-R1 | 4B × N agents | **close to it, and sometimes past it** |

**A 100× gap in parameters, and a tie?**

Three secrets.

1. **Parallelism.** Many small models at once. Total throughput can match a giant.
2. **Specialization.** Each agent only has to be good at one slice.
3. **Multi-agent reinforcement learning, MARL.** The agents learn to coordinate.

An analogy. One PhD, which is 671B, against a group of undergraduates, which is 4B times N. The PhD knows a lot, and works slowly. The undergraduates each own a specialty. Together they can be faster.

---

## How do you teach models to cooperate?

### 1. Split the task

Break a large job into small ones.

```
Job: write an AI survey
↓
Agent A: collect 2025 papers
Agent B: collect 2026 papers
Agent C: organize technical trends
Agent D: write the summary
```

### 2. Multi-agent reinforcement learning

Let the agents change while they collaborate.

- **The reward.** Finish fast, and the reward is higher.
- **The penalty.** Duplicate work, and facts that conflict.
- **The objective.** Maximize what the team gets back.

It is like a party in a game. At first everyone does their own thing, and they are bad at it. After enough runs they start to combo. Finally they have chemistry.

### 3. Share information, and coordinate

The agents need a channel.

- **A shared base of knowledge.** Do not collect the same thing twice.
- **A queue of tasks.** An idle agent picks up work.
- **A way to resolve conflict.** When facts collide, vote.

---

![A cluster of small agents collaborating](../../assets/inline-wideseek-ai-cp-02.jpg)

## Why this matters: three scenes

### Scene 1: questions over a company knowledge base

The classic way is one large model reading every document. It is slow, and it mixes things up.

The WideSeek way: agent A owns the technical documents, agent B owns the commercial contracts, agent C owns HR policy. When a user asks, the relevant agents answer together.

### Scene 2: writing in many languages

The classic way is one model brute-learning ten languages. It is fluent in none.

The WideSeek way is ten agents, one language each. They collaborate when you need a translation.

### Scene 3: analysis in real time

The classic way is one model walking every data source in series. It is slow enough to make you doubt the setup.

The WideSeek way: agent A watches markets, agent B watches news, agent C watches social media. They ingest in parallel, and merge live.

---

## Depth-first or breadth-first: it depends

Back to the opening. Which is stronger?

**It depends on the scene.**

| Scene | Best shape | Example |
|-------|------------|---------|
| **Hard logical reasoning** | Deep, which is DFS | DeepSeek-R1 |
| **Wide gathering of information** | Wide, which is BFS | WideSeek-R1 |
| **Mixed work** | Deep plus wide | The next step |

Sudoku uses DFS, one path to the end. A shortest path uses BFS, a scan of the graph. Go uses both. That is AlphaGo's Monte Carlo tree search.

**The future here is the fusion. It is not a choice of one.**

---

## Notes for people building on their own

Three lessons from WideSeek-R1.

### 1. Small and sharp, rather than large and general

Do not chase one model for every problem. Several small models, with the labor split, are often more efficient. This is microservices against a monolith, again.

### 2. Parallel, rather than serial

If it can run in parallel, do not line it up. Threads, processes, agents. Time is money.

### 3. A team, rather than one person carrying it

Teach the AI to work as a team. Design the communication, and the reward. 1 + 1 > 2.

---

## The pair never went out of date

From graph algorithms in the 1970s, to multi-agent AI in 2026.

**Depth-first and breadth-first have walked with computer science for fifty years.**

They are not opposites. They complete each other.

- Depth teaches AI to think a thing through.
- Width teaches AI to work with others.
- Together, that is closer to what this article calls intelligence.

**DeepSeek taught AI to think. WideSeek taught AI to cooperate.**

Next: who teaches it to create?

---

## References

- Paper: WideSeek-R1: Multi-Agent System with MARL
- Institutions: Tsinghua University, and Infinigence
- Comparison: a 4B setup, against 671B DeepSeek-R1
- Keywords: multi-agent systems, MARL, width scaling

---

**If this was useful, pass it on.**

**The future of AI here is not a bigger model. It is smarter collaboration.**

---

*Original by SSHeRun, first published on this blog*
*Written: 2026-03-27*

## Related posts

- [[deepseek-engram-conditional-memory|DeepSeek Engram: conditional memory as a new sparsity axis]]
- [[forceful-systems-fly-off-multi-agent-illusion|Why "virtual company" multi-agent setups usually fail]]
