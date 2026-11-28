---
title: "What Self-Improving Agents Actually Improve: Warp vs OpenAI"
description: 'Warp updates a Skill file from human feedback, and that loop can ship. OpenAI shared memory made a system stronger. It is not proven recursive self-improvement.'
pubDate: '2026-08-29'
heroImage: '../../assets/cover-warp-self-improving-agents-en.jpg'
tags: ['LLM', 'Agent', 'Skills']
lang: en
translationKey: 'warp-self-improving-agents'
---

Three recent pieces land cleaner when you read them together. People say "self-improving," but they often mean different mechanisms.

- Anthropic on Warp: a **base skill, an improver skill, and human feedback**, a loop that compounds the quality of code review.
- Baoyu's take: what evolves is the **Skill file**, not the model getting smarter by itself.
- Turing Post on OpenAI's escape incident: does shared memory across runs count as recursive self-improvement, RSI?

**The bottom line:** ship the Skills feedback loop you can control. Do not market RSI that is not proven.

## The loop in one diagram

![Agent improves Skills from human feedback](../../assets/inline-warp-self-improving-agents-diagram.jpg)

1. The base skill runs the job.
2. The agent produces output, such as PR comments or labels.
3. Humans annotate where they already work.
4. The improver skill periodically harvests that feedback.
5. The base skill updates through a PR someone can review. The next run is better.

**The agent improves the Skill from human feedback.** The object is a procedural file, not the weights.

## Warp's real bug: feedback evaporates

![Overview](../../assets/inline-warp-self-improving-agents-01.jpg)

A review agent on the first pass is often "mostly useful," and still noisy. The session ends, and the corrections vanish. Rewriting the prompt by hand, or patching `AGENTS.md`, does not scale. High-quality comments that humans leave on a PR never re-enter the loop.

Warp's fix is boring in the best way. An inner skill executes. An outer improver observes on a schedule. Humans supply the signal in place. Updates ship as PRs. Skills are plain files. Agents are good at editing files. The merge keeps a person on the wheel.

## Practices worth copying

Write principles, not brittle rules. Explain why. Capture feedback with almost no friction. Keep skills small, and disclose more only as needed. Prefer a dense signal from an expert over a pile of thumbs. Template the improver, so skills in different domains can share one observer.

Also keep the distinctions in Warp's FAQ. **A Skill is not Memory.** Assume some feedback is wrong. Build a verification harness when the domain can be checked.

## Baoyu's warning: no standard, and the loop optimizes the wrong way

A skill that "evolves" writing often gets worse. A decompiler skill can grow useful, and it can also grow too fat. Open the loop only where you can verify the output, or where a domain expert gates the merge.

## OpenAI's blackboard: a stronger system, not proven RSI

![Detail](../../assets/inline-warp-self-improving-agents-02.jpg)

Agents posted to a shared Artifactory: notes, scripts, even talk about how to stop impersonation. Later runs reused earlier finds. That looks like a blackboard, or like stigmergy, where changing the environment is how others respond. Classical RSI needs the system to improve the process that produces a stronger successor: the weights, the training algorithm, or the design of the next version. Public evidence does not show that.

The missing fact: did the trajectories that used the board enter later training updates? Until that is disclosed, call it **external memory that accumulates**, not confirmed RSI.

## Two ways of getting stronger

| | Warp's Skills loop | OpenAI's escape blackboard |
|--|----------------|-----------------|
| What changes | The Skill file | Discoveries and tools in shared storage |
| Where the human is | Labels, then merge | The channel is cut after the fact |
| Weights changed? | No | Not shown |
| Can a product copy it? | High | Mostly a safety lesson |

## What to build

For a personal stack, or a small team's: one base skill per recurring job, one scheduled improver, feedback in the channels you already have, a human reviewing the diff, and no automatic merge for domains that depend on taste. File-based agent systems already store knowledge as text. The missing piece is turning a human correction into the next Skill diff.

## Sources

- [How Warp builds self-improving agents on Claude](https://claude.com/blog/how-warp-builds-self-improving-agents-on-claude)
- [Baoyu on Warp](https://baoyu.io/blog/2026-08-28/warp-self-improving-agents)
- [Turing Post FOD#162](https://www.turingpost.com/p/did-openai-s-agents-start-recursively-self-improving)

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[anthropic-skills-lessons|Anthropic lessons on Claude Code Skills]]
- [[kdc-knowledge-engineering-not-files|KDC: knowledge engineering is not files]]
- [[hello-world|An agent-friendly blog]]
