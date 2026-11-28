---
title: 'After the Agent Hype: Traditional SaaS Is Dead; AI-Native Keeps the Seat'
description: 'Atlassian’s quarter is not a seat-license comeback. Agent-as-employee met bills, evals, and the system of record. A chat box will not save legacy SaaS.'
pubDate: '2026-09-07'
heroImage: '../../assets/cover-ai-native-saas-after-agent-hype-en.jpg'
tags: ['创业', 'Agent']
lang: en
translationKey: 'ai-native-saas-after-agent-hype'
---

> Notes with references to [Atlassian’s FY26 Q4 shareholder letter](https://www.atlassian.com/blog/announcements/shareholder-letter-q4fy26), [Anthropic’s multi-agent engineering post](https://www.anthropic.com/engineering/multi-agent-research-system), [agent evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), and [METR time horizons](https://metr.org/time-horizons/).

## Core take

SaaS stocks that were soft for half a year are being talked about again. Atlassian’s FY26 Q4: total revenue up 28% year over year, cloud up 31%. That is not classic seat-based SaaS back on the throne.

The sharper reading is this. The early-year story of the **agent as employee** finally met real enterprise conditions. The bills arrived. The waiting arrived. The retries arrived. Industry data and evals still have to be built in-house. **The system of record does not go away.** So workflow, context, judgment, and domain benchmarks matter again.

The bottom line, up front: **I do not buy traditional SaaS run the old way. The future is AI-native SaaS.** Bolting a chat box onto a legacy product does not fix it.

![Enterprise context and agent workflow metaphor](../../assets/inline-ai-native-saas-after-agent-hype-01.jpg)

## Why the software story returned

Capital loves a narrative that everyone pushes together. First you had to prove you were AI-native. Then you burned tokens and people asked where the outcomes were. Things split, then they recombine.

What Atlassian actually leans on in the letter is not “we shipped a chat interface.” It is **Teamwork Graph / System of Work**. You can hire intelligence by the token. You cannot hire context. Grounding on the graph can make answers more accurate while using fewer tokens. Humans and agents share one system of work. That lines up with the market swinging back toward systems of record.

Early in the year, from OpenClaw to Claude Code, it was easy to extrapolate. Models finish every task, invent workflows, use tools, and generate interfaces, so why keep the software at all? Running it long enough shows the gap between “can run a task” and “can act like an employee.”

## Four judgments that still hold

I told the team this in April. I still hold it.

### 1. Token cost becomes a top concern

A cheap price per million tokens is not the same as a cheap total cost to get something right.

Anthropic’s engineering write-up used their own system data at the time. It is not a universal multiplier. Agents used about **4×** the tokens of a normal chat. Multi-agent systems used about **15×**.

Also budget the labor of supervision. Ten terminals open all day, watching jobs, is still a cost.

### 2. Evals are the bottleneck

Outside of coding, many companies still do not know how to evaluate their own business decisions. Industry benchmarks exist. A score on a leaderboard is not the same as “was this decision right for our company.”

Feedback in coding is clearer than in most domains. Even there, a green test is not the whole story.

### 3. An agent that can run a task is not an agent employee

The latter needs enterprise context. It needs judgment that is trustworthy and consistent. It needs a sense of what it may decide alone, and what it must escalate.

The hard question is this. Why did the company make past decisions? Which options were rejected? What constraints applied? And is any of that written down? If it is not, wiring up a CRM will not invent it.

Then there are long-horizon loops: how you recover from failure, how you save state, how you verify the result. “Just keep it running” is not a design. METR also warns that **a task time horizon is not the same as real competence on a job**.

### 4. Stronger observability

You need traces. Where did the tokens burn? Where did it fail? Where did it loop? Which proven paths can harden into workflows, skills, and playbooks, so the model does not re-explore the same process on your dime every time?

![Tokens, evals, and observability](../../assets/inline-ai-native-saas-after-agent-hype-02.jpg)

## What AI-native SaaS looks like

At a minimum:

1. **Business data is readable and operable by agents, within permissions, by default.**
2. **The human interface can be customized per user, with the agent, and changed at any time.**
3. **Decisions, the reasons for them, and the outcomes are first-class data.**
4. **Data, analysis, and action are one stack.** It is more vertical than classic SaaS, and deeper: the upstream and the downstream of one scenario.
5. **Eventually, industry models.** A model plus an app becomes table stakes. Fine-tuning and distillation are not the same as every company training a foundation model from scratch.

Deep vertical apps become the new neo labs. Real tasks, industry data, evals, and outcome feedback are in their hands, so they know how to change the model in a way that is useful.

That does not contradict the idea that software gets cheap. What becomes a commodity is the feature shell that anyone can vibe into existence. **What stays valuable moves to the system of record, to context, to judgment, to domain loops, and to vertical depth that can feed models.** The shape has to be one an agent can read and write, with a human interface that can still be reshaped. It is not seat licenses plus a dialog box.

## Why incumbents are at risk

Enterprises still need copilots, interfaces, and approvals. Those needs do not vanish overnight. But old companies also protect the products they already have, the seat revenue, and the way they deliver. I bet they cannot pivot as fast as AI-native companies. A chat widget on yesterday’s SaaS does not close the gap.

## Two reminders

1. **Ignore whatever capital is hyping. Solve a real customer problem, or you leave the table.**
2. **Staying at the table is what matters most.**

## Related posts

- [[software-not-valuable-ai-era|Software gets cheap in the AI era—below the kill line, and maybe customization too]]
- [[lovable-future-saas-agent-capabilities|Lovable: the future of SaaS is agent-callable capabilities]]
- [[muse-fast-code-slow-delivery|Coding got fast; delivery didn’t: Xiaohongshu Muse’s agentic architecture]]
