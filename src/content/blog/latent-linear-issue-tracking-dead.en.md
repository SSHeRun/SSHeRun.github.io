---
title: 'Linear Says Issue Tracking Is Dead: COO Cristina on Agent Dev Systems'
description: 'Linear COO Cristina Cordova on moving from issue tracking to an agent-orchestrated dev system, with over half of issues now agent-created and 177% NRR.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-latent-linear-issue-tracking-dead-en.jpg'
tags: ['创业', 'Agent', '产品']
lang: en
translationKey: 'latent-linear-issue-tracking-dead'
---

Source: [Why Linear says Issue Tracking is Dead — Cristina Cordova, COO](https://latent.space/p/why_linear_says_issue_tracking_is_dead_cristina_cordova_coo/) (Latent Space · 2026-11-19 · ~84 min) · [YouTube](https://www.youtube.com/watch?v=x0VSm6IjcDQ)

Linear started out to build a better issue tracker. Roughly seven years and around $134M in funding later, CEO Karri published “Issue tracking is dead.” COO Cristina Cordova—who worked at Stripe, Notion, and First Round before joining Linear in 2023—explains what customers are actually buying instead: a **product development system** where humans coordinate and agents execute.

She spent seven and a half years at Stripe, led platform and partnerships at Notion, and was a partner at First Round. Linear's founders built it after living with legacy issue trackers at Coinbase, Airbnb, and Uber, and it spread self-serve through startups like Vercel and Ramp.

```mermaid
flowchart TD
  A["2023 · Cristina joins: ~40 people, 1 salesperson"] --> B["Week three · enterprise push crossed off"]
  B --> C["2025-05 · MCP server ships"]
  C --> D["2025 · Enterprise roadmap gives way to agents platform and integrations"]
  D --> E["2026-03 · Karri posts Issue tracking is dead"]
  E --> F["2026-06 · Coding sessions launch, ending all-seat pricing"]
  F --> G["2026-11 · Over half of work agent-created, ~170 people"]
```

## Numbers and the pivot

![Product development system and agent orchestration](../../assets/inline-latent-linear-issue-tracking-dead-01.jpg)

A few headline figures set the backdrop. Linear’s reported numbers put ARR (annual recurring revenue) past $100M across more than 40k paying customers, with 177% NRR (net revenue retention) and an Aug 2025 tender valuation of $2.5B. The sharper inflection arrived after launching MCP (Model Context Protocol) in May 2025: agent-created issues climbed from roughly 3% to **more than half**. Adding AI credits for coding sessions and Loops also brought the era of near-pure seat pricing to a close.

```mermaid
xychart-beta
  title "Share of Linear work created by agents (%)"
  x-axis ["A year ago", "Now"]
  y-axis "Share %" 0 --> 100
  bar [3, 50]
```

The source says "more than half" for now, so the chart draws the 50% floor. In the August tender, employees sold $99M in stock at the $2.5B valuation.

## Dialogue beats: GTM and self-cannibalization

When Linear brought Cristina in as COO at roughly 40 people, the company had just one salesperson. Her work trial was to write the next 6 to 12 months of GTM (go-to-market) plans, and once hired, executing that plan became her job. Three weeks in, she crossed “move upmarket to enterprise” off the company goals, choosing instead to win growth-stage teams willing to rip and replace their old tools first. It was the Stripe playbook: Stripe won new businesses long before it won switchers.

Declaring “issue tracking is dead” immediately raised a sales question: customers agreed, then asked what they were paying for instead. The answer is orchestration—taking manual filing, labeling, assigning, and closing off people’s plates. Frontier labs pushed Linear to move faster, while builders like Ramp and Coinbase asked for APIs to plug in their own internal agents. Small companies can afford to cannibalize themselves; Big Tech faces a much harder bind when AI answers collide with ad revenue. Her example is Google: put an AI answer above every search result, and fewer people look at the ads.

## Being an MCP database is a dead end

![Agent usage and app usage both up](../../assets/inline-latent-linear-issue-tracking-dead-02.jpg)

With agents in the loop, Cristina tracks two curves closely: agent usage and app usage. If agent traffic climbs while app usage stays flat, the product gets commoditized into a bare MCP database. In-product agent workflows have to beat plugging an external agent into an API, so people still come back to the app to **see and coordinate** the work. At Linear, both lines are currently up and to the right.

She thinks SaaS companies settling for "database behind an MCP server" are making a big mistake: if the agent workflows inside your product aren't better than the ones outside it, nobody has a reason to open your app.

```mermaid
flowchart LR
  A["Agent usage ↑"] --> B{"And app usage?"}
  B -->|"Also up"| C["People return to see and coordinate<br/>the product stays the hub"]
  B -->|"Flat"| D["Just a database behind MCP<br/>commoditized"]
```

Not every AI feature has to be an agent, either. Linear's Triage Intelligence, which suggests labels and catches duplicates in incoming issues, is her example.

## Sales, support, and engineering boundaries

Linear keeps strict guardrails around how it sells and supports the product. It has never hired an SDR (sales development representative), because qualification calls waste buyer time; AEs (account executives) handle personalized outbound themselves. There is no forward-deployed engineering either—adoption should happen without engineers living inside customer systems. SEs (solutions engineers) may build an overnight ServiceNow demo to prove an integration works, rather than staffing client code. In support, the line is just as clear: **AI drafts, humans send**, with no solo LLM ticket replies.

The product’s opinionated design pays off for agents too. When everyone means the same thing by a “bug,” agents get much cleaner data to work with.

## AI budgets, overnight $100M, and pricing

When AI deals close faster, it is often because buyers are pulling from a **new AI budget** rather than fighting legacy IT spend. Some “$100M in months” headlines come from a handful of $30–40M contracts, which is a very different business from Linear’s 40k seat base. Many buyers also sign one-year agreements or paid pilots instead of three-year locks, meaning renewals are what reveal real ARR. Those giant contracts tend to come from defense companies or big law firms, while Linear was entirely seat-priced until June. Buyers avoid three-year terms because nobody knows what they will want in two years.

On pricing, Cristina would love Intercom Fin-style outcome pricing, but features like auto-triage do not carry a uniform dollar value across customers. For now, Linear charges for what incurs real cost and keeps the rest free. Agent chat stays free, while coding sessions pass through published model API prices plus a small markup. New AI capabilities launch as free betas with clear notice of upcoming pricing—they **start high and come down**, and Linear avoids retroactively charging for features that used to be free.

Intercom Fin charges $0.99 per resolved conversation. But what is auto-triaging a bug to the right team worth when one company thinks that is the PM's job and another doesn't? Until someone cracks that, Linear's pricing looks like this:

| Item | How it is charged |
|---|---|
| Seats | Still charged |
| Linear Agent chat | Free, even though it runs on frontier models |
| Coding sessions | Users pick OpenAI or Anthropic models and harnesses; published API price passed through plus a small markup |
| Loops (recurring agent jobs) | AI credits |
| New AI features | Free beta with pricing notice; prices start high and come down |

## Org: scrap the enterprise roadmap, 40% rule

Much of Linear’s 2025 enterprise roadmap never shipped. Instead, the team prioritized MCP, an agents platform, and integrations with Cursor, Codex, and Copilot—and enterprise buyers put Linear on their shortlists while competitors waited. At around 170 people, the C-suite consists solely of the founders and Cristina, roughly half the headcount of peer companies. She also brought a habit from Stripe: **at least 40% of the company** stays in engineering, product, design, and data. If sales wants more headcount, they help hire engineers first.

Linear has no hard rule, but one of the first things she built was a headcount spreadsheet by function, and she still watches the ratio. A sales team bigger than the rest of the company, she argues, would have cost the trust engineering now has in sales. As for 2025: the company declared an enterprise push with a roadmap full of large-org features, and then agents happened. The MCP server, an agents platform with a whole new set of APIs, and the coding-tool integrations—none of it was planned.

## Takeaways

1. MCP is table stakes rather than a moat—track both agent usage and app usage together.
2. Position the product as a development and orchestration system instead of selling “better Jira.”
3. Opinionated UX improves both data quality for agents and overall adoption.
4. Price AI with cost pass-through and announced betas; when outcome pricing does not fit cleanly, honest cost-based pricing works better.
5. Cap the sales share of headcount and hire slowly with real work trials so sales never outruns delivery.

## Related

- [[lenny-pm-first-principles-ai-era|First principles for PMs in the AI era]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw at one]]
- [[hf-training-swarms-part1|Training swarms]]
- [[jcg-coding-agents-browser-verify|Coding agents verify in a browser]]
