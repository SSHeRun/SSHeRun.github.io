---
title: 'How I AI: OpenClaw for Executives—Automate Every 1% Annoyance'
description: 'Innovaccer CTO Ankit Maheshwari runs Jarvis on a home Mac Mini to automate approvals, lunch, calls, and home controls on a $500–600 monthly bill.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-lenny-openclaw-executives-1pct-en.jpg'
tags: ['Agent', '创业', '产品']
lang: en
translationKey: 'lenny-openclaw-executives-1pct'
---

Source: [OpenClaw for executives: Automate every 1% annoyance](https://www.lennysnewsletter.com/p/openclaw-for-executives-automate) (Lenny's Newsletter / How I AI · Claire Vo × Ankit Maheshwari) · [YouTube](https://www.youtube.com/watch?v=DuYVOYsoJcw)

In late 2026, How I AI brings OpenClaw back on screen—this time with Innovaccer's CTO Ankit Maheshwari, not a toy demo. He runs an assistant named Jarvis on a Mac Mini at home. What started as clearing his own approvals bottleneck grew into ordering lunch, calling coworkers who ignore Slack, negotiating restaurant tables, and controlling his AC and building elevator.

## Why he still runs OpenClaw

![Approvals and executive detail](../../assets/inline-lenny-openclaw-executives-1pct-01.jpg)

Ankit's reason is blunt: **control**. He wants a system that can hold passwords and private keys and actually click buttons to get work done, rather than a cloud tool that keeps saying it lacks permission. His main interface is WhatsApp, while the machine itself sits at his home in San Francisco.

It started because his team complained that resumes were piling up on his desk. Jarvis's first job was a four-hour cron job scanning pending approvals, compiling career paths and peer feedback, and answering follow-up questions about GitHub activity and past roles. Travel approvals came next: Navan rarely sends useful email reminders, so teammates kept pinging him on Slack until he handed travel approvals to the agent as well. Claire points out that agents like this let executives **weaponize micromanagement**—who gets hired, why, and where money goes should stay visible.

## Souls, subagents, and persona bleed

As workflows expanded, one persona stopped working. Beyond a master `soul.md` file, he splits out dedicated souls for each job: a health-coach persona for food, email triage (reply now, FYI, or remind later), and CTO digests.

Voice originally lived inside the main agent, but restaurant reservations, coworker reminders, and outbound calls collided and triggered heavy hallucinations. Splitting out a **dedicated voice subagent**—first built with ElevenLabs and Twilio, now mostly on Bland—cleared up most of the instability.

His architecture stays deliberately simple. He avoids using Codex to remotely steer OpenClaw, and he separates permissions across WhatsApp, cron jobs, and browser sessions, only handing over credentials once he is comfortable with the safeguards.

## Lunch, negotiation, and smart home

Once work approvals were humming, Jarvis took over daily friction too. The San Francisco office's DoorDash Meal Manager cuts off at 10:00. Jarvis knows Ankit's vegetarian preferences, pings him at 9:30 to confirm, and orders automatically if he doesn't reply. After one scolding for forgetting bread with Indian food, it learned to check whether a curry dish already comes with bread before ordering.

Browser sessions handle restaurant bookings, while the voice subagent studies negotiation clips so it can argue for a better table—using a tenth anniversary as leverage, for example. His smart home hooks rely on reverse-engineered protocols: combining WhatsApp and Android Auto, Jarvis estimates his arrival time (ETA) to pre-cool the apartment and can even pre-call the elevator. His rule of thumb is simple: **if something is even 1% annoying, automate it.**

## Guardrails tested mid-flight

![Smart home and 1% automation](../../assets/inline-lenny-openclaw-executives-1pct-02.jpg)

More access also means stricter fuses. While he was on a flight or asleep and unreachable, team travel requests were about to expire. Jarvis **auto-approved** them and reported back that it had checked his usual criteria, stayed within budget, and confirmed it was a critical client trip.

Timeout-based auto-execution works when travel requests risk expiring, but decisions like hiring need hard **never-do** rules. Without those fuses, handing over passwords and live browser sessions turns into a serious liability.

## Cost: frontier models versus local Flash

Running Jarvis is not free. The primary path runs on Anthropic at roughly **$500–600 per month**. A second Mac Mini runs local GLM 5.2 and 5.3 Flash (around 230k context), which handles digests, summaries, scheduled email scans, and kicking off Bland phone calls well enough. Where it breaks down is **complex browser loops** that require taking a screenshot and deciding the next click.

At work, he is also betting on open models for practical reasons: in healthcare, you cannot put every patient on a frontier model indefinitely. As for how he gives Jarvis feedback, he keeps it blunt, almost like coaching a new hire: "I've told you this five times."

## Steal this checklist

1. **Clear the bottleneck first, then expand.** Start with approvals, then move out to lunch, voice calls, and home automation.
2. **Split subagents by persona and tool.** Do not ask one brain to play every role.
3. **Pair confirmation with timeout execution.** Keep a human in the loop without letting tasks expire or missing lunch.
4. **Hard-code never-do rules.** Auto-approving travel does not mean auto-approving hires.
5. **Save frontier compute for hard paths.** Keep complex browser tasks on strong models and push summaries to local ones.
6. **Maintain a 1% annoyance backlog.** Small daily friction makes a practical automation roadmap.

This is not another hype piece about OpenClaw trending again. It is a concrete template for an **executive personal OS**, spelling out trust boundaries, cost tiers, and how real workflows stack up. If you run your own Jarvis, it is worth auditing both your fuses and your monthly bill.

## Related posts

- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
- [[ai-agents-in-daily-life-real-demand|Real Agent demand in daily life]]
- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[v2ex-ai-side-income|Side income with AI]]
