---
title: 'What a top Skill looks like: YC CEO''s 600-line review prompt'
description: "Garry Tan's plan-ceo-review is about 600 lines and never mentions business. It sets a stance, meta-questions, and a process that cannot skip a step."
pubDate: '2026-03-19'
heroImage: '../../assets/cover-top-skill-yc-ceo-review-en.jpg'
tags: ['Skills', 'Claude Code', 'Agent']
lang: en
translationKey: 'top-skill-yc-ceo-review'
---

YC CEO Garry Tan open-sourced the Claude Code toolkit he actually uses. The repo is called gstack. It picked up 19,000 stars in a week. Inside are ten tools. One of them is plan-ceo-review.

Someone pointed it at a business plan. Within a minute, they got a critique that could actually raise revenue.

The prompt of this Skill never mentions business. It is an engineering review tool.

![A review room under a scanning spotlight](../../assets/inline-top-skill-yc-ceo-review-01.jpg)

## Why an engineering Skill can review a business plan

After reading the 600-line prompt, the answer sits in three moves.

First, it defines a stance, not a syllabus. The prompt says you are not here to rubber-stamp, and you are allowed to throw the whole plan out and ask for another. It does not tell the model which business metrics to check. It tells the model how to show up: severe, adversarial, and without mercy. That stance works on an engineering project and on a business plan, because it constrains behavior, not a domain.

Second, the questions in Step 0 are meta-questions that do not belong to a domain. "Is this the right problem?" "What happens if we do nothing?" "What does the ideal state look like in 12 months?" There is no engineering jargon, and no business jargon. They ask something lower. Are you sure you are solving the right thing?

Third, Claude moves the engineering vocabulary over on its own. The prompt says architecture review, single point of failure, and rollback plan. When the input is a business plan, architecture becomes the structure of the business. A single point of failure becomes the one channel you depend on. A rollback plan becomes how you exit if the bet is wrong. The prompt does not write that mapping. It writes a complete checklist. Claude walks the structure, and it does not skip a step.

So the real job of the prompt is this. It decides the attitude, the order, and the depth with which Claude uses knowledge it already has.

## Three modes

The Skill defines three review modes. Once the user picks one, the model commits. It is not allowed to drift.

| Mode | Stance | Core question |
|---|---|---|
| Expand scope | Building a cathedral | What 2× effort yields a 10× lift? You may dream |
| Hold scope | A rigorous reviewer | The scope is fixed. Make the plan hard to break |
| Shrink scope | A surgeon | What is the smallest version that still delivers value? Cut the rest |

![Three review modes as branching corridors](../../assets/inline-top-skill-yc-ceo-review-03.jpg)

## Step 0: challenge the premise before you review

This is the best part of the Skill. Before the formal review, six sub-steps challenge the premise.

- Challenge the premise. If you define the problem another way, is there a much simpler plan?
- Use what already exists. Are you rebuilding something you already have?
- Map the ideal state. What does 12 months look like? Is this plan closer, or further away?
- Interrogate the timeline. What happens in hour 1, in hours 2–3, and in hours 4–5?

Only then come ten formal blocks of review.

| Step 0 (premise) | Formal 10 |
|---|---|
| Premise / existing assets / ideal state / timeline | Architecture, error mapping, security, data flow, code quality |
| (First: are you solving the right problem?) | Testing, performance, observability, deploy, long-term trajectory |

## Nine principles that run through the Skill

| # | Principle | One-liner |
|---|---|---|
| 1 | Zero silent failures | Every failure mode must be visible |
| 2 | Every error has a name | Do not say "handle errors." Name the exception |
| 3 | Data flow has shadow paths | The happy path, null, zero length, and error |
| 4 | Interactions have edges | A double-click, leaving in the middle, a slow network, a stale state |
| 5 | Observability is in scope | It is not a patch you add after launch |
| 6 | Diagrams are required | The structure has to be visible |
| 7 | Deferred work is written down | A vague intention is a lie |
| 8 | Optimize for six months out | Not only for today |
| 9 | You are allowed to throw it out | You may demand a new plan |

![Three paths splitting](../../assets/inline-top-skill-yc-ceo-review-02.jpg)

## How the Skill is allowed to ask questions

It is strict about how the model talks to the user.

- Assume the user has not looked at the window for 20 minutes.
- Explain it in language a sharp 16-year-old would understand.
- Say what it does. Do not say what it is called.
- Each option gets one line for the effort, the risk, and the maintenance.
- One question at a time. Never bundle them.

## Why this Skill is worth studying

A top Skill does not hand the model knowledge. It hands over a severe stance, a set of meta-questions that are free of any one domain, and a process that will not skip a gate.

It lines up with the Pipeline and Reviewer patterns in the five design patterns Google published for Agent Skills. Those are sequential steps with an explicit gate, plus a review against a checklist.

The difference is what Garry Tan's Skill proves. If you design the stance and the structure well enough, the model fills in the knowledge of the domain. You do not need one Skill per domain. You need one review frame that is good enough.

## References

- [Original post](https://x.com/dontbesilent/status/2034180260049363291)
- [gstack on GitHub](https://github.com/garrytan/gstack) (Garry Tan, YC CEO)
- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]

## Related posts

- [[gstack-yc-ceo-factory|gstack: the Claude Code factory YC's CEO uses]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
- [[first-principles-startup-review|First-principles review with AI: a startup plan dies in 48 hours]]
- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
