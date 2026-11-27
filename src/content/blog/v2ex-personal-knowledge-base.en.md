---
title: 'How to Build a Personal Knowledge Base: What 127 V2EX Replies Actually Agree On'
description: 'A V2EX thread on PKM tools: Obsidian vs MD+Git vs Notion vs “just use AI.” The real consensus is backup first, store your context not the public web, and let AI organize—not replace—your notes.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-v2ex-personal-knowledge-base-en.jpg'
tags: ['工具', '效率', '思考']
lang: en
translationKey: 'v2ex-personal-knowledge-base'
---

Source: [How should I run a personal knowledge base?](https://www.v2ex.com/t/1259889) (programmer node, 127 replies)

The OP’s pain is concrete: years of Word notes vanished after reinstalls and machine swaps. Two questions—**which tools**, and **are your notes from years ago still there?**

## Split the battlefield

![Tools vs content in personal knowledge bases](../../assets/inline-v2ex-personal-knowledge-base-01.jpg)

| Camp | Claim |
|------|--------|
| Skip PKM / AI-only | Just ask AI; keep chat history; stop over-tooling |
| PKM = *my* context | AI ≈ search; store what *you* learned, lived, and broke |
| Obsidian | Local markdown + tags; AI/Skills; sync disk or Git |
| MD + Git minimal | Plaintext private repo; sync when you remember |
| Cloud notes | Notion / OneNote / Apple Notes / Yuque / Tencent ima |
| Heavy DIY | SiYuan, Emacs+org-roam, sqlite, MCP notes, llm wiki |

Rough mention density (overlapping): **MD+Git ~26, Obsidian ~25, sync/NAS ~17, Notion ~10**.

## The sentence the OP needed first

![Lost notes: single-disk problem, not Word](../../assets/inline-v2ex-personal-knowledge-base-02.jpg)

> The lost files aren’t mainly because Word is bad—they lived on one machine’s local disk.

Before worshipping Obsidian, put the folder on **Nutstore / OneDrive / NAS / Git**. “Findable and not lost” is P0. Whether notes from years ago still exist depends on a second copy, not how fancy the editor was.

## AI camp vs pushback

![Where AI ends and your vault begins](../../assets/inline-v2ex-personal-knowledge-base-03.jpg)

“Why keep a vault when AI exists?” is loud. Pushback is sharp too:

- Public web knowledge was never a good personal vault  
- AI can walk you into a pit; after that, generate a runbook and **paste it into your vault**  
- Preferences, decision context, relationship notes, counterintuitive workflows rarely live only in a model  

Boundary: **AI diverges and retrieves; the vault stores what is true for you.** Chat logs without write-back leave the vault empty.

## Pick by constraints

| Constraint | Sensible start |
|------------|----------------|
| Fear of loss / need portability | Local md or Obsidian + sync disk / private Git |
| Unstable GitHub access | Sync disk or a domestic Git host—don’t self-host Git just for backup |
| Often search on the go | Notion-like online + periodic md export |
| Mostly for agents | Plain directory + MCP / scheduled cleanup |
| Low writing volume | Flat md + tags + grep; skip heavy systems |

## A minimum recipe

![A minimum viable personal knowledge setup](../../assets/inline-v2ex-personal-knowledge-base-04.jpg)

1. One folder, markdown by default  
2. One sync path—disk or Git  
3. Only three content types: runbooks, personal prefs/decisions, sourced excerpts  
4. AI does three jobs: tidy, index, write conclusions back  
5. Revisit Zettelkasten / fancy graphs after three months of real output  

Content beats form. The cleanest line in the thread:

> Shouldn’t a knowledge base put content over tooling? Use the simplest way you can maintain.

## Related posts

- [[v2ex-invest-inverse-law|V2EX investing inverse law]]
- [[ai-economy-jobs-demand|Will AI shrink total jobs?]]
- [[judge-dev-ability-in-ai-era|Judging developer ability in the AI era]]
