---
title: 'What Is Agent Memory: A Bigger Context Window Isn’t Memory'
description: 'Redis breaks down agent memory: sessions versus long-term facts, ownership, auth, provenance, and why recall is context, not authority.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-redis-what-is-agent-memory-en.jpg'
tags: ['Agent', '工程', 'LLM']
lang: en
translationKey: 'redis-what-is-agent-memory'
---

Source: [What is agent memory?](https://redis.io/blog/what-is-agent-memory/) (Redis Blog · Bhavana Giri · 2026-11-25)

Picture a simple banking scenario: a customer tells the billing agent, “For future refunds, prefer bank transfer over PayPal.” A week later, if a separate refunds agent cannot pull up that preference, the customer has to explain everything all over again. Agent memory solves this by storing durable facts **outside the model**, making them available across both sessions and agents.

## A bigger context window is not memory

![Context window vs external memory layer](../../assets/inline-redis-what-is-agent-memory-01.jpg)

Models hold no state between calls; anything needed for the current turn has to be passed in as context. A larger window only means you *can* pack more text in—it still does not decide **what belongs there**. Dumping full conversation histories into every prompt raises costs, buries key facts under noise, and makes single-fact updates hard. Even after a customer switches back to PayPal, the old bank-transfer preference still sits in an earlier transcript.

A long-term memory layer extracts durable facts into separate, searchable records that you can recall on demand, update, or delete one at a time.

## Session logs versus long-term memory

Once memory lives outside the model, the next step is separating short-lived session logs from durable facts:

| | Session | Long-term |
|---|---|---|
| Stores | Ordered conversation events | Facts that stay useful after the chat, such as refund preferences |
| Use | Resolve in-chat references like “that account” | Semantic search and filtering without rereading full transcripts |
| TTL (expiration) | Can be short | Can be long, independent of the session |

In Redis Agent Memory, older session events can be summarized automatically past a threshold while recent turns stay intact in full. Long-term memory extraction runs on a configured cadence in the background.

Extraction reads the session's accumulated events, not just the latest message. That is how it can resolve a request like "switch it to bank transfer" against what came earlier. Candidate memories are then compared with existing ones to decide whether the information is a duplicate or genuinely new.

The two tiers also keep data for different lengths of time. A transcript might be useful for a day; a customer preference may need to last much longer. Separate TTLs let old sessions expire without taking the durable facts extracted from them along.

## Ownership, authorization, and provenance

![Multi-tenant memory isolation and auth](../../assets/inline-redis-what-is-agent-memory-02.jpg)

Memory without an owner is a privacy incident waiting to happen. Both sessions and long-term memories must bind to an owner inside personal or shared namespaces (scoped partitions for user or team data). **The application owns authorization**: user identity must come from the authenticated session rather than untrusted request body fields, and every retrieval check has to be permitted.

Just as critical, **memory is context, not authority.** Recalling a transfer preference does not authorize sending money. KYC (identity verification), approvals, and transaction policies are still enforced by the application itself.

Because extraction relies on a model, it can get things wrong. Provenance—linking each memory back to its original session events or source documents, such as chunks and spans tracked through MemoryETL—keeps mistakes traceable. Evidence shows what inputs extraction saw at the time, not that every statement is a verbatim quote or objectively true; wrong memories must be inspectable, correctable, and deletable.

## When a plain file is enough

Seeing those boundaries also clarifies when a simpler setup works better. For a single user with a small set of rarely changing facts, a Markdown file is often ideal—such as a coding assistant keeping project conventions that you can inspect and edit directly.

The file model breaks down once you serve multiple customers. Tenant isolation, a single source of truth, multi-agent access, per-request authorization, and owner-scoped deletion are where a dedicated memory service becomes necessary.

```mermaid
graph TD
  A["This agent needs to remember things"] --> B{"Serves one person?"}
  B -->|"Yes"| C{"Few facts, rarely changing?"}
  C -->|"Yes"| D["Markdown file: inspect and edit it directly"]
  C -->|"No"| E["Dedicated memory service"]
  B -->|"No, many customers"| F["All of these at once:<br/>isolated memories per customer<br/>one authoritative place for facts<br/>several agents share customer context<br/>every request authorized<br/>owner-scoped deletion"]
  F --> E
```

## How Redis divides the work in Iris

Redis illustrates this split through Iris. The application synchronously appends conversation events—the first event’s `actorId` establishes the owner—without blocking on summarization or extraction. Background workers handle summarization, long-term memory extraction, and deduplication or updates against existing records, while the application can also write authoritative facts directly. On later turns, the app queries long-term memory using the authenticated owner ID and injects the results into context. Because sessions and LTM (long-term memory) carry independent TTLs (time-to-live settings), old chat logs can expire while customer preferences remain.

Once the preference is recalled, the refunds agent can acknowledge it and follow the bank's approved verification and payout workflow. It should not execute the transfer just because the preference showed up in memory.

Here is one refund preference traced from capture to expiration:

```mermaid
sequenceDiagram
  participant C as Customer
  participant B as Billing agent
  participant App as Application
  participant M as Agent Memory
  participant R as Refunds agent
  C->>B: Prefer bank transfer for future refunds
  B->>App: Conversation event
  App->>M: Append session event synchronously (first actorId sets owner)
  Note over M: Background: summarize old events past threshold<br/>extract long-term memories on cadence, dedupe
  C->>R: Next week: where is my money?
  R->>App: New session
  App->>M: Search long-term memory by authenticated owner ID
  M-->>App: Preference: bank transfer (with provenance)
  App->>R: Preference added to context
  R->>C: Acknowledge, then run verification and payout approval
  Note over M: Session TTL expires, old chat is removed<br/>preference stays as long as the business needs
```

Two companion components sit around that memory layer. With Lens configured, teams can trace an agent turn from retrieval through prompt construction, model calls, and tool calls. Agent Memory calls show up in that trace, so you can check whether the right memory was recalled and whether it actually reached the model. Agent Playbooks is a governed path for turning suggested answers and procedures into reusable content: applications and agents submit proposals, and supported deployments can extract FAQ proposals from Agent Memory sessions. A reviewer must accept the proposal and publish the entry before agents using that playbook can retrieve it.

## Takeaways

1. Stop treating a massive context window as memory; build a searchable, editable, deletable fact layer instead.
2. Keep session transcripts separate from durable facts, each with its own TTL.
3. Enforce three non-negotiables: clear ownership, application-side authorization, and the rule that memory never equals authority.
4. Keep provenance on every extracted memory so mistakes can be traced and fixed.
5. Stick with plain files for personal tools, and reach for a dedicated memory service when multi-tenancy or compliance enters the picture.

## Related

- [[jcg-coding-agents-browser-verify|Coding agents verify in a browser]]
- [[hf-training-swarms-part1|Training swarms]]
- [[latent-linear-issue-tracking-dead|Linear: issue tracking is dead]]
- [[worse-together-multi-agent|Worse together: multi-agent]]
