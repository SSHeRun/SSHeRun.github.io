---
title: 'Software engineering is splitting into three layers'
description: "When building software gets cheap, the bottleneck moves from coding to judgment. The market splits into three layers of work, not only of pay."
pubDate: '2026-03-20'
heroImage: '../../assets/cover-software-engineering-splits-three-en.jpg'
tags: ['工程', '职业']
lang: en
translationKey: 'software-engineering-splits-three'
---

A large regional bank spent months deciding whether to build or buy a system that reconciles payments. The stakeholders hesitated. Meanwhile, an error that nobody handled delayed thousands of commercial transactions, triggered a $2 million regulatory fine, and weeks of bad press.

The story is simple. In software, a wrong decision does not only cost money. It costs risk, reputation, and real operational pain.

AI is changing the whole frame of that decision.

## The old model is collapsing

![Stalled light in a reconciliation hall](../../assets/inline-software-engineering-splits-three-01.jpg)

Enterprises used to have two options. Build it: expensive, slow, and risky, reserved for core systems. Outsource it or buy it: SaaS for generic needs, consultancies for custom work, senior rates paid for junior developers, and the knowledge walking out when the contract ends.

Neither option was good.

AI is not mainly changing whether someone can write code. The CTO of Vercel put it plainly: the cost of producing software is heading toward zero. Work that took a team weeks can now take hours.

What did not change is this. Someone still has to judge whether the implementation is right, understand the business problem, and keep the system as the business evolves. The bottleneck moved from coding to judgment.

## Three layers, diverging work

The old three tiers of software engineering were mostly about pay. The work was similar. Write code, review pull requests, debug production. You could jump from a regional bank to a tech giant. The skills transferred.

AI breaks that. When implementation is cheap and judgment is the bottleneck, the three layers start to do different jobs.

### Tier 1: tech companies

Software is the product. There is platform engineering, there is site reliability, and there is deep expertise inside the company. AI is a multiplier. The same team ships more, but the team is still human, still senior, and still accountable.

What you need are senior engineers who can review code that AI generated, and catch subtle bugs when the system is at scale. People who understand distributed systems, latency budgets, and failure modes. AI writes the code. A person decides whether it is the right code.

### Tier 2: large enterprises

Banks, insurance, retail, telecom. Software is critical, but it is not the core product. They have engineering teams, and they still lose the auction for talent to Tier 1.

This is the layer that changes the most. These organizations will lean on platforms that have sane defaults and built-in guardrails. When they need it, they bring in a senior person by the day. Not a team bought for months, but an architect brought in for a few days to review a plan and point at the traps.

The purchase shifts from heads who implement, to judgment that reviews.

### Tier 3: small and mid-size businesses

Custom software used to belong to large companies. A small business used an off-the-shelf product, lived with the limits, or used nothing.

AI changes that. One developer, with AI assisting, can now build custom software for a small business at a sane price. Think of all the old custom work in WordPress and Joomla, expanded into real custom applications. These are problems too small for a SaaS category.

That creates a new role: the software plumber. A local developer serving local businesses, understanding the scene, translating the requirements, and showing up when it breaks. The skill is not distributed systems and scale. It is understanding the business, and delivering quickly.

## Career mobility is falling

![Three different desks at night](../../assets/inline-software-engineering-splits-three-02.jpg)

This is the change to watch. You used to start in Tier 3, jump to Tier 1, then move to Tier 2 for a calmer life. The skills were general. The ladder could be climbed.

The skills the three layers need are becoming genuinely different. Tier 1 wants deep expertise in systems. Tier 2 wants the ability to use a platform, plus judgment. Tier 3 wants an understanding of the business, plus speed. Crossing from one layer to another will get harder.

## Five questions for an enterprise engineering lead

If you lead engineering inside an enterprise, these are the questions to ask now.

1. Are we still buying SaaS for things we could now build?
2. Do we have a platform and guardrails, so we can ship AI-assisted code safely?
3. When we buy expertise from outside, are we paying for implementation or for judgment?
4. Do we have senior people who can review what the AI produced?
5. Where do the next senior engineers come from?

The last question is the hardest. If junior engineers no longer accumulate experience by writing a lot of code, what is the path that produces the next generation of seniors?

Humans in the loop are not going away. Stronger tools make the human more important. Which humans, doing what work, with what support: that is what is changing.

## References

- [Original](https://adventures.nodeland.dev/archive/software-engineering-splits-in-three/) (Adventures in Nodeland)
- [Gergely Orosz — When AI Writes Almost All Code](https://newsletter.pragmaticengineer.com/p/when-ai-writes-almost-all-code-what)

## Related posts

- [[coding-agents-reshape-epd|How coding agents reshape engineering, product, and design]]
- [[ai-era-programmer-survival-guide|A programmer's survival guide in the AI era]]
- [[gstack-yc-ceo-factory|gstack: the Claude Code factory YC's CEO uses]]
- [[taste-at-speed-pm-skill|Taste at Speed: when building is cheap, PM skill changes]]
