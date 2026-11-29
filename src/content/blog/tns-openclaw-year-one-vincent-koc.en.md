---
title: 'The New Stack: OpenClaw at One—Chief Architect Vincent Koc'
description: 'OpenClaw chief architect Vincent Koc reflects on year one: moving to a foundation, Meta Muse adopting its workspace filenames, ClawScan, and Multiplayer.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-tns-openclaw-year-one-vincent-koc-en.jpg'
tags: ['OpenClaw', 'Agent', '开源']
lang: en
translationKey: 'tns-openclaw-year-one-vincent-koc'
---

Source: [OpenClaw at one: its chief architect on a year of explosive growth…](https://thenewstack.io/openclaw-vincent-koc-interview/) (The New Stack · Paul Sawers · 2026-11-24)

On the first anniversary of Warelay’s initial commit, The New Stack spoke with OpenClaw Foundation chief architect Vincent Koc. The conversation traces a wild year—from early “lobster fever” to enterprise pilots, Meta Muse mirroring OpenClaw’s workspace filenames, and the push toward Multiplayer collaboration.

## One year: from relay to foundation

![Personal agent vs enterprise governance](../../assets/inline-tns-openclaw-year-one-vincent-koc-01.jpg)

The timeline starts on 2025-11-24, when Peter Steinberger shipped Warelay to remote-control his local machine over WhatsApp. The project briefly ran as Clawd until Anthropic politely asked for a rename, moved to Moltbot, and finally settled on OpenClaw in late January 2026. In February, Peter joined OpenAI and the project transitioned toward an independent foundation; by July, the foundation was staffed with Koc as chief architect. Sponsors and participants include OpenAI, GitHub, and Nvidia, alongside maintainers from Microsoft, Tencent, and Atlassian. Its appeal is often summed up in three traits—independent, open source, and not VC-backed (venture-capital backed)—making it feel like “another Linux or Mozilla.”

A few details: Clawd was a play on Claude and its lobster mascot, which is why Anthropic's legal team "politely" asked for a rename. When Peter joined OpenAI, he wrote that he could totally see OpenClaw becoming a huge company—"And no, it's not really exciting for me. I'm a builder at heart." Beyond the companies above, the Foundation also works with labs and technology companies across Asia and Europe.

```mermaid
flowchart TD
  A["2025-11-24 · Peter commits Warelay: control your machine over WhatsApp"] --> B["Clawd → asked to rename → Moltbot"]
  B --> C["Late 2026-01 · Settles on OpenClaw"]
  C --> D["2026-02 · Peter joins OpenAI; project heads to a foundation"]
  D --> E["2026-06 · Microsoft unveils Scout; skill-security study published"]
  E --> F["2026-07 · Foundation formally established, Koc as chief architect"]
  F --> G["Late 2026-08 · OpenClaw 2.0 ships"]
  G --> H["2026-09 · Meta Muse launches; OpenClaw Enterprise launches; Scout renamed Autopilot"]
  H --> I["2026-11-24 · Year one"]
```

## Meta Muse: heavily inspired, filenames intact

Big tech quickly noticed the pattern too. Meta’s Muse is pitched as a personal AI agent for everyone, and a screenshot shared by Vibecode’s CEO showed Muse comparing its own workspace structure directly to OpenClaw’s filenames: `SOUL.md`, `MEMORY.md`, `USER.md`, `IDENTITY.md`, `TOOLS.md`, `HEARTBEAT.md`, `AGENTS.md`, and `BOOTSTRAP.md`. Nat Friedman noted that Muse was built from scratch while acknowledging it was heavily inspired by OpenClaw, adding that “Peter got those things exactly right.”

OpenClaw is MIT-licensed, so anyone can do more or less as they please with it, including building products around it. Muse launched in September and, like OpenClaw, acts on a user's behalf across apps, retains personal context, and carries out tasks through a browser. Vibecode co-founder and CEO Ansh Nanda called it "LITERALLY Openclaw for normies," and in his screenshot Muse also said parts of its `SOUL.md` closely matched OpenClaw's. Friedman—the ex-GitHub CEO now heading Meta's AI products and applied research—said that after using OpenClaw in January he bought hundreds of Mac minis for the MSL team, and that Meta's goal was to make an OpenClaw-like experience secure and easy enough for a much broader audience.

Koc actually feels relieved. Once the hype and lobster fever cool down, the team can focus on shipping product.

## Why he got hooked

Koc first installed the project out of curiosity while working at Comet. Early builds were buggy, yet he kept using it for days straight. It could rewrite its own code on command, and just as importantly, it felt right—more like messaging a friend on WhatsApp than “talking to an agent” inside ChatGPT or Claude. He first caught the team’s attention by reporting security bugs, rose to become the #2 code contributor, and eventually joined the foundation full-time. Along the way he became a security maintainer first, and his remit then grew into the project's wider architecture. Peter remains deeply involved in shaping engineering direction.

## Enterprise: Autopilot, NemoClaw, and ClawScan

As personal agents enter workplaces, governance and security become non-negotiable. Microsoft’s Scout (later folded into the Copilot-family **Autopilot**) layered identity and compliance onto OpenClaw and upstreamed policy-conformance work. Nvidia’s NemoClaw paired it with OpenShell. The Foundation also introduced **OpenClaw Enterprise**—an open, self-hosted, vendor-neutral pre-1.0 release built around a Control Plane for multi-tenancy, permissions, and isolation. Channels like Slack and WhatsApp were split into plugins so teams never have to install integrations they do not use.

| Product | Who | What it adds on top of OpenClaw |
|---|---|---|
| Scout → Autopilot | Microsoft | Unveiled in June as an always-on personal agent for Microsoft 365; adds identity, credential, access, and security controls; upstreamed policy-conformance checks that produce an audit-ready result; renamed Autopilot in September with the revamped Copilot lineup |
| NemoClaw | Nvidia | Security, privacy, and policy controls through the OpenShell runtime |
| OpenClaw Enterprise | The Foundation | Launched in September, pre-1.0, meant for internal pilots; lets IT control who deploys agents, what they can access, and how activity is audited; companies pick their own models, harnesses, and infrastructure |

Slack and WhatsApp were not the only integrations carved out—Matrix and Amazon Bedrock also left the core dependency path, so their dependencies arrive only when those capabilities are installed.

Research into skill security delivered a sobering finding. Across public skills, VirusTotal, static analysis, and SkillSpector rarely agreed: only **0.69%** of flagged skills were caught by all three, while **81.9%** were flagged by just one. The team merged those signals into ClawScan and published both the dataset and provenance data.

Koc and researchers from OpenClaw and Nvidia published that study in June, covering tens of thousands of public skill versions; the three approaches were VirusTotal, OpenClaw's own static analysis, and Nvidia's SkillSpector. As Koc put it: "There's not one way to make everything absolutely safe and secure. Security is going to be this evolving thing—there's no one-size-fits-all."

```mermaid
flowchart LR
  A["VirusTotal"] --> S["ClawScan"]
  B["OpenClaw static analysis"] --> S
  C["Nvidia SkillSpector"] --> S
  D["Provenance"] --> S
  E["Metadata"] --> S
  F["Moderation history"] --> S
  S --> G["Combined verdict"]
  S --> H["Dataset released to outside researchers"]
```

Usage inside companies varies too: some deploy across teams and projects, while in other cases individual employees run their own instances. Enterprise attitudes shifted alongside it—moving from early ChatGPT-style “shut it down, it’s dangerous” bans to active use inside Fortune 100 firms and governments. The next tough challenge is letting personal and work agents coordinate something like a calendar without leaking across organizational lines. Koc wants no part of an ecosystem lock-in world where agents cannot collaborate across vendors.

## Next: less friction, not Muse

![Multiplayer shared agent](../../assets/inline-tns-openclaw-year-one-vincent-koc-02.jpg)

Since 2.0, the priority has been click-and-go onboarding—smoothing installation, setup, and optional local models. What OpenClaw will not become is a hosted consumer app like Muse: it stays open source, avoids running users’ infrastructure, and leaves where it runs and which model it uses in your hands.

2.0 shipped at the end of August. It began as an effort to simplify installation and rebuild the browser experience, then grew into a broad overhaul of memory, skills, native apps, plugins, and security. Simpler native installers and onboarding followed. The goal: install, configure, add a local model where it makes sense, and start using it without spending time on servers or dependencies.

Koc pushes it further in his own life than most users would, sometimes giving it access to his email, phone, computer, and other personal data. He acknowledges the risk, but argues that someone building on the edge has to embrace the unknown a bit more and dogfood it to understand how it works. Meta can manage infrastructure and hide the complexity; OpenClaw wants to get simpler while preserving the user's choice of where it runs, which models it uses, and how much control they keep.

Another focus is **Multiplayer**, where multiple people steer one agent with shared context—already used daily by around 50 people inside the Foundation. The feature itself grew out of the Foundation's own experiments with shared agent sessions. While 3.0 remains open-ended, the rule guiding it is clear: **whatever slows down building OpenClaw gets fixed next and given back to the community.**

## Steal this

1. The workspace markdown kit has been validated by big-tech adoption as a workable product mental model.
2. Open-source personal agents and hosted consumer apps are different paths; governance, plugins, and scanning are the price of entry for enterprises.
3. There is no security silver bullet—combining multiple scanning signals beats trusting any single scanner.
4. Defining clean boundaries between personal and work agents is a harder problem than adding yet another skill.
5. Let dogfooding (using the product internally first) drive the roadmap.

## Related posts

- [[lenny-openclaw-executives-1pct|How I AI: OpenClaw for executives]]
- [[lenny-pm-first-principles-ai-era|PM first principles in the AI era]]
- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
