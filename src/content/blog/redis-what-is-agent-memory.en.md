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

## Ownership, authorization, and provenance

![Multi-tenant memory isolation and auth](../../assets/inline-redis-what-is-agent-memory-02.jpg)

Memory without an owner is a privacy incident waiting to happen. Both sessions and long-term memories must bind to an owner inside personal or shared namespaces (scoped partitions for user or team data). **The application owns authorization**: user identity must come from the authenticated session rather than untrusted request body fields, and every retrieval check has to be permitted.

Just as critical, **memory is context, not authority.** Recalling a transfer preference does not authorize sending money. KYC (identity verification), approvals, and transaction policies are still enforced by the application itself.

Because extraction relies on a model, it can get things wrong. Provenance—linking each memory back to its original session events or source documents, such as chunks and spans tracked through MemoryETL—keeps mistakes traceable. Evidence shows what inputs extraction saw at the time, not that every statement is a verbatim quote or objectively true; wrong memories must be inspectable, correctable, and deletable.

## When a plain file is enough

Seeing those boundaries also clarifies when a simpler setup works better. For a single user with a small set of rarely changing facts, a Markdown file is often ideal—such as a coding assistant keeping project conventions that you can inspect and edit directly.

The file model breaks down once you serve multiple customers. Tenant isolation, a single source of truth, multi-agent access, per-request authorization, and owner-scoped deletion are where a dedicated memory service becomes necessary.

## How Redis divides the work in Iris

Redis illustrates this split through Iris. The application synchronously appends conversation events—the first event’s `actorId` establishes the owner—without blocking on summarization or extraction. Background workers handle summarization, long-term memory extraction, and deduplication or updates against existing records, while the application can also write authoritative facts directly. On later turns, the app queries long-term memory using the authenticated owner ID and injects the results into context. Because sessions and LTM (long-term memory) carry independent TTLs (time-to-live settings), old chat logs can expire while customer preferences remain.

Two companion components sit around that memory layer. Lens traces the full path from retrieval to prompt assembly, model call, and tool execution, while Playbooks require human review before suggested procedures become retrievable by agents.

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
