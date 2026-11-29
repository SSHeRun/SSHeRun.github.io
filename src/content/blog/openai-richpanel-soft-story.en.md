---
title: 'Add-on: Richpanel × OpenAI—How Soft Marketing Sells “50% in 30 Days”'
description: 'Teardown of OpenAI’s Richpanel story: how a 30-day, 50% automation guarantee, Boss AI framing, and model tiering turn an agent pitch into a B2B buy.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-openai-richpanel-soft-story-en.jpg'
tags: ['Agent', '创业', '产品']
lang: en
translationKey: 'openai-richpanel-soft-story'
---

Source: [Richpanel helps companies automate 50% of support in 30 days](https://openai.com/business/customer-stories/richpanel-ai-customer-support/)

This is a companion to the Intentful × dots teardown: another OpenAI for Business customer story, only sharper-edged—built on **a numeric pledge, a money-back guarantee, and a multi-agent stack**. It sits in the same soft-marketing genre, yet runs on a completely different spine.

## What it sells

![Three layers in a support automation story](../../assets/inline-openai-richpanel-soft-story-01.jpg)

On the surface, the piece explains how Richpanel ships AI customer support for brands. Underneath, it sells three distinct layers:

1. **OpenAI’s model ladder:** the story names GPT-6 Astra and GPT-6.1 Sol for setup accuracy alongside GPT-6 Luna and peers for high-volume chat, pairing capability with cost.

The source is more checkable than the summary. Richpanel is a tech startup in Asia Pacific and Oceania, selling through the API. The CEO is Amit RG. The story was published on 2026-11-23, and the numbers come from an interview with him in October 2026. The frontline agent handles hundreds of thousands of conversations, so cost per interaction drives model choice; the assist and QA agents follow the same logic. Amit's point is that customers may already be paying for cheap outsourced support, so automation has to cost less than that. He also credits the models with handling long context and longer-running tasks while staying cost-effective.

```mermaid
flowchart TD
  A["A human agent uses 20–30 tools per customer<br/>and the process may never have been written down"] --> B["Boss AI = an AI forward-deployed engineer<br/>GPT-6 Astra and GPT-6.1 Sol<br/>accuracy first: write the process, decide which agent calls which tools"]
  B --> C["Frontline support agent"]
  B --> D["Assist agent"]
  B --> E["QA agent"]
  C --> F["GPT-6 Luna and others<br/>hundreds of thousands of chats, chosen by cost per turn"]
  D --> F
  E --> F
  F --> G["Promise: 50% automation in 30 days, or a refund"]
```
2. **“Intelligence is no longer the bottleneck”:** a reframing that shifts buyer anxiety away from model IQ and toward tools and workflows.
3. **Contract-shaped proof:** a promise of 50% automation in 30 days or your money back, paired with CSAT (customer satisfaction) scores beating human agents.

Intentful sells back a founder’s strategic hours, while Richpanel sells a contact center’s automation rate and unit economics—the same template aimed at a very different buyer close.

## Story beats vs Intentful

Putting both pieces side by side highlights how the same editorial cadence shifts for a harder commercial pitch:

![Quote, architecture myth, numeric guarantee](../../assets/inline-openai-richpanel-soft-story-02.jpg)

| Beat | Richpanel | Intentful |
|------|-----------|-----------|
| Pain | Humans juggle 20–30 tools; procedures never written | Research / files / formatting eat strategy time |
| Quote | “Intelligence isn’t the bottleneck—everything around it is.” | “A new superpower” |
| Named system | **Boss AI** = AI forward-deployed engineer | Named dot “Aria” |
| Number anchor | **~300 deploys / 6 months**; **30-day 50% or refund**; CSAT > humans | 300 sitemaps; days → hours |
| Tech credibility | Accurate models for build; cheaper models for runtime | Plugins into HubSpot / Gmail / Docs |
| Safety valve | Commercial guarantee (refund) more than human email review | Access choice + review before send |
| CTA | OpenAI Business updates | Same |

**Why this version also lands:** it pairs one reframing quote with one memorable Boss AI character and **numbers you can paste straight into a slide for your boss**. Enterprise readers can tell in seconds that this is a story built to survive an internal review.

## What to steal and what to watch

![Numeric guarantees cut both ways](../../assets/inline-openai-richpanel-soft-story-03.jpg)

If you write customer stories yourself, four moves are worth borrowing:

1. Redefine the problem first—shift the conversation from “the model isn’t smart enough” to “the surrounding workflow isn’t wired up.”
2. Use a single concrete persona (Boss AI) to explain a complex stack covering setup, frontline handling, agent copilot, and QA.
3. Turn model selection into a clear story: heavier reasoning models during preparation, economical models for high-volume runtime.
4. Anchor everything around a **retellable SLA (service-level agreement) myth**—50% automated in 30 days, or a refund.

At the same time, read the claims with three caveats in mind:

- Lines like “every deploy hit the pledge” and “CSAT always beat humans” are **edited highlight reels** that leave out failure distributions, vertical differences, and human escalation rates.
- Specific model SKUs will date quickly; borrow the **model-tiering narrative**, not the list of model names.
- A money-back guarantee is both a conversion hammer and an audit magnet—never copy the promise unless your operations can genuinely back it up.

## Read with the Intentful piece

![Two customer-story dialects](../../assets/inline-openai-richpanel-soft-story-04.jpg)

Reading both stories together shows two parallel commercial tracks inside the same OpenAI section:

- Intentful centers on personal productivity, sales proposals, and human-in-the-loop review, selling dots and everyday workspace plugins.
- Richpanel centers on operations automation, multi-agent coordination, and beating outsourcing costs, selling the model matrix and production deployment.

It is one website section speaking two closing languages: **one moves a founder’s calendar, while the other moves a support VP’s budget.**

## One line

**This soft piece wins without leaning on adjectives—it welds the Agent story straight to procurement with “30 days, 50%, refund.”**

## Related

- [[openai-intentful-dots-soft-story|Intentful × dots soft-story teardown]]
- [[v2ex-ai-side-income|Did anyone make extra money with AI?]]
- [[ai-agents-in-daily-life-real-demand|Real Agent demand in daily life]]
