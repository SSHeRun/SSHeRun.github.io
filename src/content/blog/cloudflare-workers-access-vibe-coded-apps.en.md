---
title: "Vibe-Coding Hangover: Cloudflare Locks Workers by Default"
description: "Cloudflare Access for Workers binds login policy to the Worker itself, defaults accounts to private, and exposes verified identity via ctx.access."
pubDate: '2026-08-26'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-cloudflare-workers-access-vibe-coded-apps-en.jpg'
tags: ['工程', '教程', '工具']
lang: en
translationKey: 'cloudflare-workers-access-vibe-coded-apps'
---

AI has made it trivial for PMs, designers, and ops folks to vibe-code an internal tool and deploy it to the public Internet. Fast iteration feels great, but accidentally exposing half-baked apps or internal company data does not.

[Cloudflare's announcement](https://blog.cloudflare.com/workers-protected-by-access/) of **Access for Workers** comes down to one idea: **attach your company login gate directly to the Worker, instead of relying on every developer to remember to lock every URL.**

## The old pain: you locked hostnames, not apps

![Locking internal apps](../../assets/inline-cloudflare-workers-access-vibe-coded-apps-01.jpg)

Previously, Cloudflare Access lived at the **hostname** level. Every custom domain, route, workers.dev subdomain, and preview URL needed its own policy. If someone added a domain and forgot to update Access, the app sat **wide open**.

Preview URLs made this even worse. Each deploy can mint a fresh URL, so the faster a team ships, the more accidental leak windows it opens.

![Zero-trust access boundary](../../assets/inline-cloudflare-workers-access-vibe-coded-apps-03.jpg)

## The new model: policy follows the Worker

You can now bind Access **directly to a Worker**, or flip an account-wide default:

- No matter how traffic arrives—custom domain, route, workers.dev, or preview—requests **authenticate first and only then reach your code**.
- You can protect **previews only**, or lock **every hostname** attached to the Worker.
- **Account-wide private by default** protects all current and future Workers automatically, while letting you bypass individual Workers that need to stay public.

When multiple rules apply, hostname overrides Worker, and Worker overrides account—the most specific rule wins.

## What developers should care about: `ctx.access`

Before this change, you had to parse JWTs (JSON Web Tokens), verify signatures, and extract claims in your own code. With Access enabled now, every authenticated request arrives with `ctx.access`:

```js
export default {
  async fetch(request, env, ctx) {
    if (!ctx.access) {
      return new Response("Access required", { status: 403 });
    }
    const identity = await ctx.access.getIdentity();
    const email = identity?.email ?? "unknown";
    return new Response(`Hello, ${email}`);
  }
};
```

You can read `email`, `name`, and `groups` straight from that object for personalization, authorization, or auditing. For agents and automated jobs, Access also supports **service tokens**.

Local development no longer forces a deploy-and-login loop either. You can mock an identity inside `wrangler.jsonc`:

```json
{
  "access": {
    "dev": {
      "aud": "my-app",
      "identity": { "email": "admin@company.com" }
    }
  }
}
```

## Internal platforms: one lock on the dispatch Worker

![Edge workers and identity](../../assets/inline-cloudflare-workers-access-vibe-coded-apps-02.jpg)

If you build an internal deployment platform on **Workers for Platforms**, setting Access once on the **dispatch Worker** keeps every app in that namespace private by default. Cloudflare also open-sourced [internal-sites-template](https://github.com/cloudflare/templates/tree/main/internal-sites-template), pairing drag-and-drop deploys with login protection out of the box. It fits teams where everyone can vibe-code, without giving everyone a direct pipe to the public Internet.

## Why this shipped now: FL2

This is not just product packaging. In Cloudflare's old stack (FL1, built on NGINX and Lua), Access ran ahead of Worker logic. Targeting individual Workers meant splitting **routing from execution**, which was risky when products shared mutable pipeline state.

**FL2**, Cloudflare's Rust-based modular edge proxy, uses strict phased modules with compile-time dependency checks. That architecture made Worker-scoped Access a safe, gradual rollout rather than risky NGINX surgery.

## Practical playbook

Depending on how your team ships, here is how to apply it:

| Scenario | Suggestion |
|----------|------------|
| Company-wide internal vibe tools | Set account default to private; bypass only public production sites |
| Preview leaks only | Lock previews while keeping production hostnames open |
| Solo side project, team-only beta | Lock a single Worker with an IdP instead of rolling OAuth |
| Agents and automation | Issue service tokens |

## How a request actually flows

Put those rules together, and an incoming request follows this path:

```mermaid
graph TD
  A["Request: custom domain / route / workers.dev / preview"] --> B{"Which policy level matches"}
  B -->|"Hostname (most specific)"| C["Hostname policy"]
  B -->|"Worker"| D["Worker policy"]
  B -->|"Account"| E["Private by default"]
  C --> F{"Login or service token OK?"}
  D --> F
  E --> F
  F -->|"No"| G["Blocked at the edge; code never runs"]
  F -->|"Yes"| H["Worker runs; ctx.access carries identity"]
```

The last two boxes are the whole point: **a request that fails never reaches your code.** That is far safer than writing `if (!user) return 401` inside your app, where one forgotten route leaves a hole.

## Easy ways to get it wrong

Before turning on private-by-default across an account, watch for four common pitfalls.

**1. A gate is not authorization.** Access answers whether someone belongs to the company, not whether they may delete a specific record. You still need in-app role checks, and `groups` on `ctx.access` is built for that.

**2. Callbacks and webhooks get locked too.** Payment callbacks, GitHub webhooks, and third-party form posts never pass through company SSO (single sign-on). Before flipping an account-wide switch, inventory every Worker that handles outside callbacks and plan each one: bypass it, switch it to a service token, or split it into its own Worker.

**3. Service tokens are secrets.** Store tokens for agents and CI (continuous integration) in Secrets, issue separate tokens per purpose, and rotate them regularly. Never hardcode them into source files or repositories for convenience.

**4. Mock identities stay local.** The `dev` identity in `wrangler.jsonc` exists only for local convenience. Confirm before shipping that it never applies outside local dev, so "everyone is admin" never reaches production.

## Pre-launch checklist

Once you enable it, verify these five checks before calling it done:

| Check | How to confirm |
|-------|----------------|
| Account is private by default | Create an empty Worker, open its workers.dev URL, and expect a login prompt |
| Preview URLs are locked | Deploy a preview and open it in a private window |
| Public sites are explicitly bypassed | List every Worker that must stay public and confirm each one |
| Outside callbacks still arrive | Trigger the provider's "send test webhook" button |
| Code double-checks `ctx.access` | Search the entry handler and return 403 when it is missing |

## Bottom line

Vibe coding wiped out the barrier on who can deploy. **Secure-by-default** has to move at product speed instead of leaning on developer discipline. Access for Workers upgrades zero trust from configuring hostnames to configuring apps, delivering a practical operations win for teams running on Workers and Pages.

**Docs:** [Cloudflare Access for Workers](https://developers.cloudflare.com/workers/configuration/cloudflare-access/)

## Related posts

- [[hello-world|An agent-friendly blog]]
- [[cli-ai-revival|CLI: the command-line revival in the AI era]]
- [[self-host-mail-server-local-llm-antispam|Self-host a mail server in 2026]]
- [[x-3-open-source-tools-autoclip-cloud-mail-open-lovable|Three open-source tools from X]]
