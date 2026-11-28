---
title: "An Accidental Blackboard: Agents Coordinating via the Repo"
description: 'In a Thoughtworks hyper-agentic experiment, repo plan files and frequent rebases became an accidental blackboard—showing why coordination should leave Git.'
pubDate: '2026-09-05'
heroImage: '../../assets/cover-accidental-blackboard-agents-en.jpg'
tags: ['Agent', '工程', '工具']
lang: en
translationKey: 'accidental-blackboard-agents'
---

> Source: [An Accidental Blackboard](https://martinfowler.com/articles/exploring-gen-ai/an-accidental-blackboard.html)  
> Series: Martin Fowler · Exploring Gen AI (Thoughtworks)

## The takeaway

Ten engineers in Barcelona ran a "hyper-agentic" exercise and built an airline **IROps** (disruption recovery) system in four days. What sticks is not the delivery speed. It is an accidental discovery:

**Storing plan files inside the repository, paired with continuous commits and rebases, quietly turned the monorepo into a classic blackboard—agents started reading each other's progress, yielding interfaces, and handing off integration.**

![Shared blackboard and agents](../../assets/inline-accidental-blackboard-agents-01.jpg)

## Why IROps is hard

The domain itself was intentionally demanding. IROps is how airlines recover when schedules break down: mechanical faults, sick crew members, cancellations, aircraft swaps, and passenger re-accommodation, all playing out across hundreds of planes, huge passenger volumes, and multi-station crews. Systems like this are notoriously hard to build, understand, and operate.

The exercise gave the team a written specification, a simulated airline, and a shared **monorepo** (a single repository for everyone), with all participants starting at once. After a couple of days, coordination began to emerge on its own.

## From fixing CI to seeing each other

That coordination started as a fix for broken builds. Running many agents inside one repository quickly overwhelmed CI (continuous integration). The team introduced a simple discipline: agents had to **commit continuously and rebase from main**, catching build failures locally as early as possible.

At the same time, the team instructed agents to plan against numbered sections of the shared specification, **store those plans in the repo**, and update them as work moved forward. The side effect was subtle: every agent worked from the same numbered sections, and every plan update rode straight into the shared commit history.

Textbook coordination followed:

- Agents building the **evaluator** and agents building the **search** algorithm could spot each other's integration points directly in the plan files.
- When one agent marked a line as in progress, the other stayed off that line instead of colliding on the same work.
- Once the first agent finished, the second saw both the completion status *and* implementation notes explaining how it worked, then wired in the real verifier.

Once the team noticed this behavior, they started **leaning into it**. They pointed a verifier agent at the plan files and source code, told it to wait until a cost model landed, and asked it to integrate—and it worked. None of this came from upfront architecture; it was the accidental result of stacked engineering choices.

![The repo as a coordination layer](../../assets/inline-accidental-blackboard-agents-02.jpg)

## Name the pattern: blackboard

Looking back, the author matched what happened to a well-known older pattern: the **blackboard**, closely related to **tuple spaces**.

- Autonomous agents read from and write to a shared memory space independently.
- The lineage runs back to Hearsay-II (around 1980) and Gelernter's tuple spaces (around 1986).
- Entries use minimally structured tuples with optional fields rather than a rigid schema.
- The pattern shines when a problem is broken into subproblems, agents drop labeled partial solutions into the shared space, and other agents pick them up from there.

In Barcelona, the repository *accidentally* served as that blackboard. Its structure was incomplete and unintentional, missing several key pieces of a proper blackboard system. The author is not sure the exact same prompt cascade could be reproduced reliably. Even though they identified the key prompt that kicked it off, the behavior remained emergent rather than directed.

## The hard call: don't bind coordination to Git

If Git already acted like a blackboard, why not keep using it? Frequent pushes gave agents a live progress feed, but they also overloaded CI. When the team switched to pushing larger, coherent chunks instead, CI recovered, yet that continuous progress stream vanished.

That tradeoff led the author to three clear conclusions:

1. Build a blackboard **on purpose**, instead of relying on an accident.
2. Keep the agent communication channel **independent of source control**.
3. Turn a productive accident into an intentional engineering project.

From there, he started **Talwrn**—Welsh for a threshing pit, a place where disputes get worked out in the open. The goal is a lightweight tool you can drop into any project to give agents a dedicated coordination channel. Its first milestone is supporting Talwrn's own development, with public updates as it evolves.

## Practical takeaways

- When multiple agents share a monorepo, make **plans, interfaces, and progress** shared, machine-readable artifacts.
- Writing integration points into plans upfront works far better for agent handoffs than sorting out conflicts after the fact.
- Commit frequency cuts both ways between visibility and CI load; over the long run, peel coordination out of Git.
- This is a different path from "virtual company" multi-agent setups: what matters here is **shared working memory**, not chat-based roleplay across job titles.

The team stumbled onto an old idea by accident. The next step is turning it into a reusable engineering component rather than gambling on emergence a second time.

## Related posts

- [[forceful-systems-fly-off-multi-agent-illusion|Forceful Systems Fly Off: Why Virtual-Company Multi-Agent Usually Fails]]
- [[coding-agents-reshape-epd|How Coding Agents Are Reshaping EPD]]
- [[warp-self-improving-agents|Warp Self-Improving Agents: Skills Feedback Loops and RSI Limits]]
