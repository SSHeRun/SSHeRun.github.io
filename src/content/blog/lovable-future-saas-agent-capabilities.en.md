---
title: "Lovable CTO: SaaS's Future Is Capabilities Agents Can Call"
description: "Past $500M ARR, Lovable is exposing app functions as MCP capabilities for agents. CTO Fabian Hedin covers dual interfaces, connectors, and SaaS."
pubDate: '2026-08-27'
heroImage: '../../assets/cover-lovable-future-saas-agent-capabilities-en.jpg'
tags: ['Agent', '产品', '创业']
lang: en
translationKey: 'lovable-future-saas-agent-capabilities'
---

Lovable first became known for turning natural language prompts into working web apps.

In a recent Latent Space interview, however, CTO Fabian Hedin laid out a counterintuitive direction: **Lovable is preparing for a world where fewer people open conventional apps at all.** Software itself is not disappearing; the entry point is shifting.

![Abstract network of AI and SaaS capabilities](../../assets/inline-lovable-future-saas-agent-capabilities-01.jpg)

## One app, two interfaces

To match that shift, Lovable now exposes selected functions from published apps as callable tools through a **hosted MCP server** (Model Context Protocol).

The team calls each of these units a **capability**: a discrete part of an application that delivers direct value to an agent. Instead of a human opening a web screen, MCP clients such as ChatGPT or Claude can call the function directly.

That turns each product into a dual-entry system:

- **Human entry**: the traditional user interface remains available for people working directly in the browser.
- **Agent entry**: MCP tools expose the same actions for AI clients to call directly.

This follows the same pattern as [[dual-entry-human-agent-design|LibTV's human canvas and Agent Skills]], except Lovable packages those functions at the MCP layer.

## What users built in three years

This pivot builds on rapid product evolution. Lovable began as the open-source GPT Engineer project in 2023 and rebranded in late 2024. Hedin attributes the pace to two compounding forces:

1. New capabilities shipped at the application layer every few months.
2. Steady gains in the underlying large language models (LLMs).

As both layers improved, user projects moved along a clear arc. People started with quick prototypes, progressed to minimum viable products (MVPs), built paying customer-facing products, and now create internal operations software.

That internal layer covers CRMs (customer relationship management systems), admin panels, and support consoles. Users are no longer only shipping outward-facing products; they are building **the operational layer behind the company**.

By Aug 2026, the scale stood out: **$500M+** in annual recurring revenue (ARR) run rate, **60M+** projects, and adoption by nearly two-thirds of Fortune 500 employees. Menlo also just led a **$400M** Series C round at a **$13.3B** valuation.

## The company brain: one entry point for all work

With so many teams running internal tools on the platform, Lovable is aiming at a broader vision it calls a **digital brain for your team**: one unified entry point for everyday tools and workflows.

Making that work requires two core ingredients:

1. **Broad context** covering the individual user, the company, and the outside world.
2. **Capabilities** spanning both general tasks and organization-specific actions.

As Hedin put it: **"Everything you're building can be reused in an agentic way."**

Under this model, the platform does not ask teams to build a separate agent for every workflow. Instead, it connects all available capabilities through a single agent.

Lovable already runs this way internally. Tools that the support team uses to grant user credits and manage the platform are now callable through Lovable's internal agent. The agent can also schedule follow-ups asynchronously, such as checking a deployment status later and posting the result back in the same conversation.

## Competition: orchestration is easy, connection is hard

Lovable is hardly alone in chasing the company-brain concept. Vercel's `@v` and v0, along with Cloudflare's agent workflows, are targeting the same territory.

Hedin believes Lovable's wedge is **being the best place to build the capabilities agents need**. In his view, orchestration is the straightforward part. Connecting systems properly, building reliably, and keeping capabilities reusable is where the real difficulty lies.

That is also why he uses the word "agent" sparingly. On the surface, it sounds like a digital employee completing tasks; underneath, the actual work comes down to connecting the right context with the right capabilities.

## Security: connectors and the permissioning graph

Once agents can invoke operational functions directly, **over-permissioning** becomes the biggest security risk.

Consider an employee who builds a Lovable app connected to company Slack. Personal direct messages and confidential channels must stay isolated and never leak into the shared company brain.

Lovable addresses external integrations through **connectors**, centered on the **app user connector** pattern:

- Each user's identity and source-system permissions stay intact rather than getting pooled together.
- Credentials are encrypted server-side and managed exclusively by Lovable's connector gateway.
- Generated apps receive only short-lived, user-bound keys and never touch raw credentials.

> "We separate the connection to external systems from the application code being written. The app interfaces with the Lovable platform, but the app itself never gets access to those credentials."

Enforcing those boundaries requires a **permissioning graph** that tracks who is allowed to invoke which capability in which context.

![Enterprise software and agent connector security architecture](../../assets/inline-lovable-future-saas-agent-capabilities-02.jpg)

## Will SaaS disappear?

If software entry points consolidate, where does that leave traditional SaaS? Hedin takes a pragmatic view:

- People will increasingly interact with software through an AI layer.
- Browser tabs will shrink in number, yet vertical capabilities will remain valuable.
- Some legacy SaaS vendors will resist the shift and cling to traditional interfaces.
- Lovable aims to stay an open platform that anyone can connect to and use.

His advice to SaaS teams boils down to one sentence:

**"SaaS businesses are going to have to focus more on providing the shovel for AI to use their capabilities."**

Shipping a dashboard built only for human eyes is no longer enough. **Reliable, agent-callable capabilities** need to be treated as first-class product features.

## What this means for builders

For product teams, Hedin's interview points to four practical takeaways:

1. **Design agent interfaces from day one**: plan for MCP and tool endpoints early instead of bolting them on after launch.
2. **Atomize core actions**: granting credits, looking up orders, and updating configuration should each exist as a standalone capability.
3. **Keep credentials out of generated code**: apps should never store or handle long-lived API keys.
4. **Invest in reliable capabilities**: orchestration layers will commoditize quickly, while dependable capabilities form the lasting moat.

The future of SaaS may not be building another prettier browser tab. It may mean **turning your vertical capability into a Lego block inside someone else's company brain**.

---

*Source: [Lovable CTO: The Future of SaaS Is Apps That Agents Can Use](https://www.latent.space/p/lovable-future-of-saas) · Latent Space (Aug 26, 2026)*

## Related posts

- [[dual-entry-human-agent-design|Two product entrances: design for humans and agents]]
- [[software-not-valuable-ai-era|Is Software Worthless Now?]]
- [[ai-native-saas-after-agent-hype|After the Agent Hype: AI-Native Keeps the Seat]]
- [[cloudflare-x402-agent-spending|Agents are starting to pay their own way: Cloudflare x402]]
