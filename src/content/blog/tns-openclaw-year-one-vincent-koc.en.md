---
title: 'The New Stack: OpenClaw at One—Chief Architect Vincent Koc'
description: 'Warelay→foundation; Meta Muse copies the same workspace filenames; Enterprise + ClawScan; 2.0 friction cuts and Multiplayer. Open-source personal agents ≠ hosted consumer apps.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-tns-openclaw-year-one-vincent-koc-en.jpg'
tags: ['OpenClaw', 'Agent', '开源']
lang: en
translationKey: 'tns-openclaw-year-one-vincent-koc'
---

Source: [OpenClaw at one: its chief architect on a year of explosive growth…](https://thenewstack.io/openclaw-vincent-koc-interview/) (The New Stack · Paul Sawers · 2026-11-24)

On the anniversary of Warelay’s first commit, The New Stack talks with OpenClaw Foundation chief architect Vincent Koc—lobster fever to enterprise pilots, Meta Muse’s filename homage to Multiplayer.

## One year: relay → foundation

![Personal agent vs enterprise governance](../../assets/inline-tns-openclaw-year-one-vincent-koc-01.jpg)

2025-11-24: Peter Steinberger ships Warelay—WhatsApp remote control for your machine. Brief Clawd (Anthropic politely asks for a rename), Moltbot, then OpenClaw by late January 2026. February: Peter joins OpenAI; the project goes independent foundation. July: foundation staffed, Koc as chief architect. Sponsors/participants include OpenAI, GitHub, Nvidia; maintainers from Microsoft, Tencent, Atlassian. The pitch: independent, open source, not VC-backed—“another Linux / Mozilla.”

## Meta Muse: heavily inspired, filenames intact

Muse is sold as a personal agent for everyone. Vibecode’s CEO screenshots Muse comparing its workspace to OpenClaw: `SOUL.md`, `MEMORY.md`, `USER.md`, `IDENTITY.md`, `TOOLS.md`, `HEARTBEAT.md`, `AGENTS.md`, `BOOTSTRAP.md`. Nat Friedman: built from scratch, but heavily inspired—and “Peter got those things exactly right.”

Koc is relieved the spotlight and lobster fever cooled so they can ship product.

## Why he got hooked

At Comet he installed it for curiosity: buggy, yet used for days. It could rewrite itself on instruction; more importantly it felt like chatting a mate on WhatsApp, not “talking to an agent.” He started by filing security issues, became #2 contributor, then full-time. Peter still shapes engineering direction.

## Enterprise: Autopilot, NemoClaw, ClawScan

Microsoft’s Scout (later Copilot-family **Autopilot**) wraps OpenClaw with identity and compliance and upstreamed policy-conformance. Nvidia’s NemoClaw adds OpenShell. The Foundation’s **OpenClaw Enterprise** (open, self-hosted, vendor-neutral, pre-1.0) centers a Control Plane for multi-tenancy, permissions, isolation; Slack/WhatsApp/etc. moved to plugins—unused means uninstalled.

Skill scanning is sobering: VirusTotal / static analysis / SkillSpector rarely agree—only **0.69%** flagged by all three; **81.9%** by just one. Signals merge into ClawScan plus provenance. Enterprises first reacted like early ChatGPT bans; usage now includes Fortune 100 and governments. Next hard problem: personal vs work agents sharing calendars without leaking org boundaries—Koc doesn’t want an ecosystem lock-in world where agents can’t collaborate.

## Next: less friction, not Muse

![Multiplayer shared agent](../../assets/inline-tns-openclaw-year-one-vincent-koc-02.jpg)

Since 2.0, the push is click-and-go: install, configure, optional local model. Not a Muse-style hosted consumer app—open source, you keep infra/model/control. **Multiplayer**: many people steer one agent with shared context (~50 people already inside the Foundation). 3.0 is fuzzy; the rule isn’t: **whatever slows building OpenClaw gets fixed next and given back.**

## Steal this

1. The workspace markdown kit is now a validated product mental model.  
2. Open personal agent ≠ hosted consumer; governance, plugins, scanning are the enterprise ticket.  
3. No security silver bullet—merge signals.  
4. Personal/work agent boundaries beat another skill.  
5. Dogfood drives the roadmap.

## Related posts

- [[lenny-openclaw-executives-1pct|How I AI: OpenClaw for executives]]
- [[lenny-pm-first-principles-ai-era|PM first principles in the AI era]]
- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
