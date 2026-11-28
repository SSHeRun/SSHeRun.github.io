---
title: 'Put Drucker, Munger, and Jobs into an AI decision system'
description: 'Founder Jaden turned six thinkers like Drucker, Jobs, and Munger into a Claude Code multi-advisor system that vets calls by domain and cut three features.'
pubDate: '2026-03-19'
heroImage: '../../assets/cover-ai-multi-advisor-decision-system-en.jpg'
tags: ['Agent', 'Skills']
lang: en
translationKey: 'ai-multi-advisor-decision-system'
---

A founder named Jaden built something that sounds slightly unhinged at first, yet feels more sensible the longer you use it: he put six people he respects directly into his daily work system.

Each one holds a distinct role. Drucker oversees business growth, Munger reviews decisions, Jobs critiques product experience, Kenya Hara guards architecture, Buffett helps say no, and Musk pushes execution. Whenever a decision comes up in one of those areas, Jaden runs it past the corresponding advisor first.

This is not mysticism. It is a Claude Code multi-advisor system running in his real workflow.

![A six-seat advisor chamber](../../assets/inline-ai-multi-advisor-decision-system-01.jpg)

## Six advisors, six jobs

To keep the advisors from talking over one another, each one sits in a separate seat with a single focus.

### Peter Drucker — business growth

Drucker keeps returning to one core question: "Who is the customer? What value are you creating for them?"

Before shipping a new feature or drafting a new essay, Jaden asks the Drucker agent to run those two checks. Ninety percent of "good ideas" stop right there, and rightly so. In practice, this filter led him to cut three features that sounded appealing but had no real user demand.

### Steve Jobs — product design

Jobs works from one blunt standard: "Is this the best experience, or is it merely usable?"

Whenever Jaden refines student delivery flows or visual layouts, Jobs gets a pass. The feedback is direct: cut what is extra, and redo any spot where the experience breaks. After trimming half the content off one product page, conversion actually went up.

### Kenya Hara — system architecture

Kenya Hara's job is keeping the system clean, starting with one question: "Does this thing need to exist?"

Here, less is more is a working design philosophy rather than a slogan. When the workspace starts looking like a junkyard, Jaden runs Hara across it to ask whether each folder makes the system clearer or noisier. Removing 60% left the remaining 40% running much more smoothly.

### Charlie Munger — investment and decisions

Munger relies on a lattice of mental models, drawing on physics for time, psychology for human behavior, and economics for incentives.

For major calls such as hiring, entering a market, or signing a partnership, Jaden requires the Munger agent to break the choice down through at least three separate disciplines. That review caught two opportunities that felt promising on the surface but turned out to be traps.

### Warren Buffett — commercial advice

Buffett serves one purpose in the setup: helping you say no.

His anchor is the moat, meaning what you have that others cannot easily copy. Whenever Jaden feels pulled toward chasing a new trend, Buffett usually answers the same way: focus on the one thing you can do best, and ignore the rest.

### Elon Musk — execution speed

The first five advisors help you think clearly; Musk pushes you to move.

His prompt is unforgiving: "Why haven't you started? Perfect is the enemy of shipping. Put it out. Iteration beats planning." Whenever a blocker comes up as "we can't," he applies first-principles thinking to ask whether it is a real constraint or a self-imposed wall. After facing those questions, at least three projects moved from "we intend to" to "it's live."

## The architecture

When all six advisors sit inside a working workflow, they map onto a three-general structure with the CEO making the final call at the top:

```
CEO (final decision)
│
├── Musk agent → execution (direct report)
│
├── Growth general
│   ├── Jobs agent → product experience
│   └── Hara agent → systemic minimalism
│
├── Commercial general
│   ├── Drucker agent → value definition
│   ├── Munger agent → multi-frame decisions
│   └── Buffett agent → moat
│
└── Delivery general
    └── the team executing
```

Each advisor is built around three fixed elements:

- **A dedicated question frame** distilled from that thinker's signature way of reasoning.
- **A dedicated decision domain** with clear boundaries and no overlap.
- **A dedicated brake** designed to flag what should not be done.

In day-to-day use, the flow stays simple: first match the problem to its domain, then consult that advisor, and finally make the decision yourself.

![A decision-maker and thinking frames](../../assets/inline-ai-multi-advisor-decision-system-02.jpg)

## Why the idea is worth attention

One person's cognition only goes so far, while each of these six thinkers spent decades honing a world-class way of reasoning.

Rather than figuring every framework out from scratch, you can fold those perspectives directly into your workflow. That is less about imitating them and more about borrowing their vantage points when weighing a tough call.

Technically, the setup runs on Claude Code's agent-team feature paired with custom Skills. It is not a quick prompt you paste once and forget; getting it to work well takes sustained friction and iteration.

## A method you can use today

If you want to try the idea on a small scale, you can start with one advisor in four steps:

1. Pick one person you genuinely respect.
2. Spend 30 minutes writing down their three core principles.
3. Add those principles to your system prompt.
4. Before your next decision, ask that role to review your plan first.

Used consistently, decision quality tends to climb quietly by a notch.

## What I take from this

The real value of Jaden's setup is not the specific list of six names, but the decision architecture behind it: turning domain expertise into structured modes, wrapping them as agents, and building a reusable review system.

For indie developers and founders, that kind of cognitive outsourcing is especially practical. Most people cannot hire six world-class advisors, yet you can have AI take on those roles and test your thinking through their frameworks.

The make-or-break rule is simple: **every advisor needs clear boundaries and a distinct question frame**, or they quickly collapse into agreeable generalists.

## References

- [Original post](https://x.com/Jaden_riku/status/2034136005113221142)
- Author: Jaden思考日志 (@Jaden_riku)

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[top-skill-yc-ceo-review|What a top Skill looks like: YC CEO's 600-line review prompt]]
- [[first-principles-startup-review|First-principles review with AI: a startup plan dies in 48 hours]]
- [[hello-world|An agent-friendly blog]]
