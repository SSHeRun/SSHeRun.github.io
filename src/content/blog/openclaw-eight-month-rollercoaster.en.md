---
title: "OpenClaw's Eight Months: From Viral to Nobody Cares"
description: "Peter Steinberger recaps eight months: a name cannot be forked, a dependency's business model is yours, and fun keeps it alive."
pubDate: '2026-09-05'
heroImage: '../../assets/cover-openclaw-eight-month-rollercoaster-en.jpg'
tags: ['Agent', '开源', '创业']
lang: en
translationKey: 'openclaw-eight-month-rollercoaster'
---

> Source: [InfoQ (ZH)](https://www.infoq.cn/article/4KQHJC49t8J8FPqaEVLv)
> Talk: Peter Steinberger · Startup School 2026 · [video](https://www.youtube.com/watch?v=whcfSGN6CAU)

## The takeaway

OpenClaw is not just another origin story about an agent framework. It is an **eight-month product cycle, compressed**. A WhatsApp relay in a kitchen became global attention, then got crushed by security narratives and an explosion of configuration, then climbed back toward fun.

Three lines are worth keeping.

1. **Anything you build can be forked. Your name cannot.** Build a personal brand before you need it.
2. **Your dependency's business model is your business model.** When a lab cuts subscriptions, your roadmap breaks with it.
3. **Do not stop having fun.** Fun is speed. Weeks without joy tend to ship configuration options.

![Lobster and rollercoaster metaphor](../../assets/inline-openclaw-eight-month-rollercoaster-01.jpg)

## Contrast: Meituan's "raise shrimp" versus Peter's intuition

InfoQ opens with the enterprise lens. In Feb–Mar 2026, Meituan rolled OpenClaw out across the company. Enthusiasm was high. So was the cost: AI bills reportedly burning millions of RMB per day, and errors starting to interfere with real operations. Wang Puzhong framed it as phase one of an AI transformation. AI was stuffed into daily work without touching the core business. Process, organization, and systems did not move together. Only by July did horse-racing experiments surface paths that were actually usable.

The enterprise takeaway is **system engineering, and do not rush.** Peter's takeaway is **trust your intuition, and fix what annoys you.** They do not conflict. One is about landing at scale. The other is about the fuel that starts a product. Dropping a personal open-source toy into a public company's operations needs boundaries and governance, not just an install guide.

## Origin: built from being annoyed

Inspiration usually starts as irritation. On a rainy day he wanted to watch the agents on his own machine from his phone. There was no clean path. About an hour later, a WhatsApp relay existed. The magic was not "chat in a terminal." It was the **feel**: short replies, check-ins that came to you, a tone like a friend. The complexity of models, context, and switching sessions melted away.

Twitter could not sell it. He pulled friends into group chats. Friends who were not technical wanted it, and got angry that it "was not for them yet." That is a strong signal of product-market fit. A pull request on Discord turned a single-channel relay into a bot on many platforms. The names molted from ClaudeAss toward OpenClaw. On New Year's Eve he built in public. A launch daemon came back after Ctrl+C. He woke up to ~800 messages. He was almost owned, and the project truly went viral.

In eight months: tens of thousands of people filed issues or pull requests, and thousands of people committed. Mac Minis sold out. He nearly deleted the whole project. The lesson: **be careful what you wish for.**

![From personal relay to build-in-public](../../assets/inline-openclaw-eight-month-rollercoaster-02.jpg)

## Hermes, security, and ~9,500 config options

Competitors won at the painful spot. Security reports flooded in, and the media claimed that ~20% of Skills were malicious. Their own scan of ~67k Skills put the real ratio nearer 0.3%. A correction never outruns a panic.

He hardened the stack, layer by layer: sandboxes, allowlists, permissions, safety around symlinks, and atomic writes of the config. Users love the abstract word "secure." They hate slower updates, broken workflows, and upgrades that get harder. Features are the fun part. They are one prompt away. The cost arrives later. Every feature drags configuration options with it, peaking near **9,500**. Software that has users is infinitely harder to evolve.

The sharper cut was dependency risk. The harness was overly optimized for Opus. Anthropic gave ~24 hours of notice before disabling subscriptions. That was not enough time to turn. Write this down:

**Your dependency's business model is your business model.**

Downloads behave like weather. About 835k a week at the May trough. After the June obituaries, a spike to about 4.7M a week. You do not control the storm. You only choose what you repair inside it.

## When fun dies, the product dies

Around February it stopped being fun. He stopped using his own product and became the person who fixes bugs, security, infrastructure, the media, and the lawyers. "For everyone" killed "for me." NVIDIA asked early what he needed, and staffed much of the security load. Around his birthday in May, the fun returned. Irritation at software he could not prompt an agent to change became fuel for building again.

Headlines about an "OpenClaw killer" miss the point. The point is **open source.** It is hard to beat someone who is simply having fun.

## What is next, and a checklist

The pitch stays clear. Labs sell you an agent. OpenClaw is the alternative: open source, it runs anywhere, and it works with any model. With local weights, the data need never leave the device. The team is pushing visibility into each other's sessions, and orchestration you can take over. The product is moving toward voice and toward multimodal, FaceTime hacks included.

Useful checks if you build agent tools:

- **Are you user #1?** Users #2–20 are friends. If you are not excited, do not expect the market to be.
- **Do you have a vision.md?** Will you reject the N+1 pull request that is cool and off course?
- **Are the security boundaries explicit?** What you guarantee, versus what was never a promise of the product. Do not let an unverified report own the roadmap.
- **Is the harness married to one subscription?** Multiple models and open weights are survival, not polish.
- **Is the config exploding?** A switch added for compatibility is a tax on fun and on maintainability.

Live in the future. Build what is missing. When they write your obituary, keep shipping. Confuse them.

## Related posts

- [[accidental-blackboard-agents|An Accidental Blackboard: How Agents Coordinated via the Repo]]
- [[warp-self-improving-agents|What "self-improving agents" actually improve]]
- [[coding-agents-reshape-epd|How coding agents reshape engineering, product, and design]]
