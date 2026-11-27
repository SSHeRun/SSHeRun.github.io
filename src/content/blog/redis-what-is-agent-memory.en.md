---
title: 'What Is Agent Memory: A Bigger Context Window Isn’t Memory'
description: 'Redis on session vs long-term memory, ownership/auth, provenance, and when a Markdown file is enough. Memory is an out-of-model fact layer—recall is context, not authority.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-redis-what-is-agent-memory-en.jpg'
tags: ['Agent', '工程', 'LLM']
lang: en
translationKey: 'redis-what-is-agent-memory'
---

Source: [What is agent memory?](https://redis.io/blog/what-is-agent-memory/) (Redis Blog · Bhavana Giri · 2026-11-25)

A banking customer tells the billing agent: “For future refunds, prefer bank transfer over PayPal.” Next week a different refunds agent that can’t retrieve that preference makes the customer repeat themselves. Agent memory keeps durable facts **outside the model** so they survive across sessions and agents.

## A bigger context window ≠ memory

![Context window vs external memory layer](../../assets/inline-redis-what-is-agent-memory-01.jpg)

Models don’t retain state between calls; everything for this turn must be supplied as context. A larger window only means you *can* stuff more in—it doesn’t decide **what belongs**. Dumping every past chat is expensive, buries important facts, and makes single-fact updates hard: after switching back to PayPal, the bank-transfer preference still lives in an earlier transcript.

A long-term memory layer extracts durable information into separate searchable records you can recall, update, or delete one at a time.

## Session vs long-term

| | Session | Long-term |
|---|---|---|
| Stores | Ordered conversation events | Facts that stay useful after the chat |
| Use | Resolve “that account” etc. | Semantic search + filters without rereading |
| TTL | Can be short | Can be long; independent of session |

In Redis Agent Memory, older events can auto-summarize past a threshold while recent events stay full; extraction runs on a configured background cadence.

## Ownership, auth, provenance

![Multi-tenant memory isolation and auth](../../assets/inline-redis-what-is-agent-memory-02.jpg)

No owner → privacy risk. Sessions and long-term memories bind to an **owner**, with personal/shared namespaces. The **application owns authorization**: identity from the authenticated user—not untrusted request body fields—and every retrieval must be permitted.

Memory is **context, not authority**: recalling a transfer preference does not authorize a payout; KYC, approvals, and transaction policy still apply.

Extraction uses a model and can be wrong, so provenance matters: link back to session events or documents (MemoryETL / chunks / spans). Evidence shows what inputs extraction saw—not that every statement is a quote or objectively true. Wrong memories must be inspectable, correctable, deletable.

## When a file is enough

One user, few facts, rare changes → a Markdown file can be better (e.g. coding assistant project conventions you can inspect and edit).

Many customers break the file model: isolation, one source of truth, multi-agent access, per-request auth, owner-scoped deletion. That’s when you need a dedicated memory service.

## How Redis divides the work (Iris)

The app synchronously appends conversation events (first event’s `actorId` sets the owner) without waiting for summarization/extraction. Background jobs summarize and extract; dedupe/update against existing memories; the app can also write authoritative facts directly. Later, search long-term memory by authenticated owner ID and inject into context. Independent TTLs: the chat can expire while the preference remains.

Around it: **Lens** traces retrieval → prompt → model → tools; **Playbooks** require human review before suggested procedures become retrievable by agents.

## Takeaways

1. Don’t fake memory with infinite context—use a searchable, editable, deletable fact layer.  
2. Split session transcript vs durable facts; separate TTLs.  
3. Owner + auth + “memory ≠ authority” are non-negotiable.  
4. Extraction needs provenance.  
5. Files for personal tools; a service for multi-tenant / compliance.

## Related

- [[jcg-coding-agents-browser-verify|Coding agents verify in a browser]]
- [[hf-training-swarms-part1|Training swarms]]
- [[latent-linear-issue-tracking-dead|Linear: issue tracking is dead]]
- [[worse-together-multi-agent|Worse together: multi-agent]]
