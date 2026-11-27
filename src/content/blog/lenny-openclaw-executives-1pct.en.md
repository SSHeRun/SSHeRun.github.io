---
title: 'How I AI: OpenClaw for Executives—Automate Every 1% Annoyance'
description: 'Innovaccer CTO Ankit runs Jarvis on a home Mac Mini: approvals → lunch → voice chase-downs → smart home; soul subagents and mid-flight guardrails; Anthropic spend vs local GLM.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-lenny-openclaw-executives-1pct-en.jpg'
tags: ['Agent', '创业', '产品']
lang: en
translationKey: 'lenny-openclaw-executives-1pct'
---

Source: [OpenClaw for executives: Automate every 1% annoyance](https://www.lennysnewsletter.com/p/openclaw-for-executives-automate) (Lenny's Newsletter / How I AI · Claire Vo × Ankit Maheshwari) · [YouTube](https://www.youtube.com/watch?v=DuYVOYsoJcw)

Late 2026, How I AI puts OpenClaw back on screen—with an Innovaccer CTO, not a toy demo. Jarvis runs on a Mac Mini at home: kill the approvals bottleneck first, then lunch ordering, calling Slack non-responders, restaurant negotiation, AC and elevators.

## Why OpenClaw still

![Approvals and executive detail](../../assets/inline-lenny-openclaw-executives-1pct-01.jpg)

Ankit’s reason is blunt: **control**. He wants a system that can take passwords and private keys and *act*, not one that endlessly says “I’m not allowed.” Primary UI is WhatsApp; the box sits in his San Francisco home.

It started with resumes stuck on him. First job for Jarvis: a four-hour cron over pending approvals, full packet plus follow-ups on GitHub and experience. Then travel: Navan doesn’t email well, so Slack nags piled up—travel approvals went to the agent too. Claire’s read: agents let execs **weaponize micromanagement**—who you hire, why, and where money goes should be visible.

## Souls, subagents, persona bleed

Beyond a master soul.md he keeps specialized souls: a health-coach vibe for food, email triage (reply now / FYI / remind later), CTO digests. Voice lived in the lead agent at first; restaurant vs coworker vs chase-down personas collided and hallucinated. Splitting a **voice subagent** (ElevenLabs/Twilio → Bland) fixed most of it.

Build philosophy stays simple: don’t drive OpenClaw through Codex chaos; separate WhatsApp, cron, and browser privileges—only share credentials when safeguards exist.

## Lunch, negotiation, home

Office DoorDash Meal Manager cuts off at 10:00. Jarvis knows vegetarian prefs, pings at 9:30, auto-orders if no reply, and learned “curry needs bread—unless the dish already includes it” after one scolding.

Browser handles reservations; voice can study negotiation clips and argue for a table (tenth anniversary, etc.). Smart home came from reverse-engineering protocols: WhatsApp + Android Auto estimate ETA to pre-cool; elevators get pre-called. Rule of thumb: **if it’s 1% annoying, automate it.**

## Guardrails mid-flight

![Smart home and 1% automation](../../assets/inline-lenny-openclaw-executives-1pct-02.jpg)

On a flight (or asleep), travel requests were about to expire—Jarvis **auto-approved**, then reported it had checked against his usual criteria, stayed in budget, and mattered for a client trip. That’s fine for travel expiry risk; hiring and similar actions need explicit **never-do** fuses. Without them, passwords and browser sessions are liability.

## Cost: frontier vs local Flash

Main Jarvis burns Anthropic at roughly **$500–600/month**. Another Mini runs GLM 5.2/5.3 Flash (~230k context): digests, summaries, scheduled email, kicking Bland calls—fine. **Complex browser loops** (screenshot → decide next click) fall apart. He also bets open models at work: you can’t put every healthcare patient on a frontier model forever.

Feedback style? Rude, like a new hire—“I’ve told you this five times.”

## Steal this checklist

1. **Bottleneck first, then expand**—approvals → lunch → voice → home.  
2. **Split by persona/tool**—one brain shouldn’t play every role.  
3. **Confirm + timeout execute**—human-in-the-loop without going hungry.  
4. **Write never-dos**—auto-travel ≠ auto-hire.  
5. **Spend frontier compute on hard paths**—browsers stay expensive; summaries go local.  
6. **Keep a 1% annoyance backlog**—micro-friction is the product roadmap.

This isn’t “OpenClaw is hot again.” It’s a clear template for an **executive personal OS**: trust boundaries, cost tiers, and a domino of real workflows. If you run your own Jarvis, audit the fuses and the bill.

## Related posts

- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
- [[ai-agents-in-daily-life-real-demand|Real Agent demand in daily life]]
- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[v2ex-ai-side-income|Side income with AI]]
