---
title: "Code Is Fast, Delivery Isn't: Muse and One Context"
description: "Time saved on coding gets eaten by specs, missing context, and handoffs. Muse puts requirements, design, and engineering on one shared context."
pubDate: '2026-09-05'
heroImage: '../../assets/cover-muse-fast-code-slow-delivery-en.jpg'
tags: ['Agent', '工程', '效率']
lang: en
translationKey: 'muse-fast-code-slow-delivery'
---

> Source: [Why fast AI coding doesn't speed up delivery — Xiaohongshu Muse](https://www.infoq.cn/article/l88X1azz8wfwphDyECoP)
> Speaker: Zheng Xinqi, architect of AI coding at Xiaohongshu. Notes from InfoQ and AICon.

## Core takeaway

AI can write code fast. Delivery from end to end often does not get faster. Time saved in coding is spent again on design norms, engineering norms, the assets of the company, context that crosses repositories, security checks, and coordination across roles.

Muse, at Xiaohongshu, is not another code agent. It tries to put the co-creation of requirements, the design, and the engineering on **one spine of context**. An agent team orchestrates. An agent operating system is the runtime. A harness supplies the controls. Collaboration between people and AI has to ship, recover, and leave an audit trail. A good demo is not enough.

My own bet about the end state:

> **The future should collapse the cost of communication among product, engineering, and testing, by putting them in one shared context. From the view of information flow, that beats handoffs between role silos.**

![Shared-context workspace metaphor](../../assets/inline-muse-fast-code-slow-delivery-01.jpg)

## Why fast code is not a fast ship

Enterprise coding with AI fails in three ways that keep recurring.

1. **The enterprise assets are missing.** The output misses the norms of design and of engineering.
2. **The context is fragmented.** Memory, knowledge of the domain, and the state of the task live on different platforms.
3. **The chain of capabilities is broken.** There are many skills and tools. They conflict, instead of composing.

Agents built as assistants also raise expectations. People want a few messages, not an elaborate prompt. The local tools get faster. The path from an idea to production still dies in review, in testing, in fixes, and in aligning again.

## Muse: above the engineering line, and below it

The old path is a text requirements document, then meetings, then a design bake-off, then the repository. What the AI era needs is several prototypes you can run, high-fidelity work that matches the company's style, and a **downstream that can continue without a new briefing**.

Muse splits the work in two.

| Stage | Job |
| --- | --- |
| **Above engineering** | Before the real repository: data and analysis, comparing options, demos, and requirements documents |
| **Below engineering** | The real repository: development agents, code that follows the norms, a preview, and delivery |

The ideal loop is this. Drop an idea into chat. A co-creation panel emits a prototype that follows the norms. Another agent **continues the same context** into engineering. Chat, the artifacts, and the editor share one context. They are not three features in separate silos.

The slogan is hard. **One context. One workspace.** Services can stay split into small pieces. The context that belongs to the task still has to land in one place.

![One spine from idea to repo](../../assets/inline-muse-fast-code-slow-delivery-02.jpg)

## From a workflow, to a pipeline, to an agent team

The control surface has three modes, and they can exist together.

- **A workflow.** Deterministic nodes, for paths where hallucination is high and recovery is mandatory.
- **A pipeline.** Route by the input. Context works like a room. Enter theme A, and only the related skills, tools, and prompts are loaded.
- **An agent team.** Planning at the level of a story, and scheduling that nests. It generalizes more. It also risks duplicated work, and conclusions that conflict and then get merged by force.

Measure more than the success rate. Measure **how often work is duplicated, how often it conflicts, and how often the merge fails.** Multiple agents pay off only when the subtasks are independent, can run in parallel, and can keep their context separate. When they fight to write the same thing that keeps changing, a clear pipeline is usually more stable.

The industry argument is more intelligence, or more steering. Muse's rule is blunt. **The agent operating system comes first. Context engineering and the harness are incremental patches.** The model sets the ceiling. The control plane decides whether you can enter production.

## The harness: verify. Do not pray

Putting rules into the system prompt rarely beats the user's latest instruction. You need guardrails in the program.

- Hooks on the lifecycle. Prepare the room. Decide whether a human stays in the loop. Verify each turn, at the level of the framework and at the level of the business.
- Put the checks in different places. Block before the model. Validate before anything leaves the system. Check tool inputs and outputs locally. Pause before a side effect.
- Writes need an idempotency key, and a log of side effects. Who approved it. The parameters. The version of the resource. The outcome. Whether it can be rolled back.
- **Do not treat the chat transcript as the runtime state.** Persist the goals, the constraints, the versions of the plan, the steps, the evidence, the approvals, and the budget.

Knowledge moves past "upload the documents and retrieve them." It moves toward a model of the business, research in the style of an expert, evidence with a source, a time, and a permission, and **tests that remove a piece of context** to see which context actually helps. One line is worth keeping.

> Can you give the right knowledge to the right agent at the right time?

## People: judgment, oversight, and taste

In this way of working, designers judge which option is right, instead of grinding out ten versions. Domain experts may get pulled into a review in chat, to inject taste. Infrastructure builds documents for agents, a place for humans in the loop, and reusable data about the company's taste. It does not build an infinite pile of plugins.

That lines up with the shift in which implementation is cheap, and **alignment plus judgment** become the scarce bandwidth. See [[coding-agents-reshape-epd|How coding agents reshape engineering, product, and design]].

## My take: information flow, over columns of roles

People argue about hiring more testing, or about whether product managers must code. The cleaner cut is the flow of information.

1. **Slow delivery is often a tax on translation.** The same intent is rewritten, and degraded, across the requirements, the design, the tickets, and the test cases.
2. **One context is not a ban on specialization.** It kills the habit of giving each silo its own lossy summary. Product, engineering, and testing can stay different people, or different agents, on one state of the task.
3. **Testing should not be a broken stream of tickets.** Validators, logs of side effects, and resuming after an approval belong in the same runtime.
4. **For a small team.** Fewer assistant plugins. More shared state of the task, a flywheel of knowledge, and a harness that can recover. The same direction as [[accidental-blackboard-agents|an accidental blackboard]].

From the lens of information flow, bandwidth dies at the surface where work is handed off. It does not die at typing speed. Collapsing product, engineering, and testing into one context turns the tax on translation into a state machine you can observe.

## A checklist for the decision

1. Where does the time saved on coding go? Into checks against the norms, or into alignment across roles? Fix that first.
2. Do chat, the artifacts, and the editors already share one context? Connect that before you add agents.
3. Are the subtasks of multiple agents truly separable? If they are not, prefer a pipeline.
4. Do you evaluate the result, the trajectory, and the components? Or only the success rate?
5. Do you cost a task by the **full cost of a successful run**? Retries, a more expensive model, and human rework.

Faster coding is the ticket in. **Context that does not break, state that can be recovered, and almost no translation across roles** are what make delivery faster.

## Related posts

- [[forceful-systems-fly-off-multi-agent-illusion|Why "virtual company" multi-agent setups usually fail]]
- [[worse-together-multi-agent|Worse Together: multi-agent teams vs a single coordinator]]
- [[ai-organization-redesign|AI made people faster. Why didn't the company get stronger?]]
- [[ai-code-review-ratio|How much AI-written code should you review?]]
