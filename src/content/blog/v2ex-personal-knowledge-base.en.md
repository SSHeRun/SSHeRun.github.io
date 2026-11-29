---
title: 'How to Build a Personal Knowledge Base: What 127 V2EX Replies Actually Agree On'
description: '127 V2EX replies list many tools and agree on little: keep a second copy first. Store what is true for you, and let AI retrieve and tidy, not replace the notes.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-v2ex-personal-knowledge-base-en.jpg'
tags: ['工具', '效率', '思考']
lang: en
translationKey: 'v2ex-personal-knowledge-base'
---

Source: [How should I run a personal knowledge base?](https://www.v2ex.com/t/1259889) (programmer node, 127 replies)

The original poster's pain is concrete. Years of Word notes vanished after reinstalls and machine swaps. Two questions follow. Which tools should they use, and are notes from years ago still there?

The replies split quickly. The tool list is long. The consensus you can actually take away is short.

## Split the battlefield

![Tools vs content in personal knowledge bases](../../assets/inline-v2ex-personal-knowledge-base-01.jpg)

| Camp | What it claims |
|------|--------|
| Skip the vault, or use only AI | Just ask AI and keep the chat history. A personal knowledge base is outdated. Stop looking for nails because you own a hammer |
| The vault is my context | AI is like a search engine. The vault should hold what you learned, what you lived through, and the pits you fell into |
| Obsidian | Local Markdown plus tags, then AI, Skills, and a scheduled tidy. Sync with a disk or with Git |
| Markdown plus Git, kept minimal | Plain text in a private repo. Do not chase real-time sync |
| Cloud notes | Notion, OneNote, Apple Notes, Yuque, Tencent ima. Convenient on every device. Watch lock-in, and whether you can export |
| Heavy do-it-yourself | SiYuan, Emacs with org-roam, sqlite, notes over MCP, an llm wiki, a static site |

A rough count of mentions, and one person can mention several: **Markdown plus Git about 26, Obsidian about 25, sync disk or NAS about 17, Notion about 10**. These are not votes. They only show how dense the discussion was.

```mermaid
xychart-beta
  title "Mentions (one person can name several; not a vote)"
  x-axis ["Markdown plus Git", "Obsidian", "Sync disk or NAS", "Notion"]
  y-axis "Mentions" 0 --> 30
  bar [26, 25, 17, 10]
```

## The sentence the original poster needed first

![Lost notes: single-disk problem, not Word](../../assets/inline-v2ex-personal-knowledge-base-02.jpg)

Someone named the cause:

> The lost files are not mainly because Word is bad. They lived on one machine's local disk.

Before treating Obsidian as the answer, put the folder on **Nutstore, OneDrive, a NAS, or Git**. You can change tools later. **Findable, and not lost**, is P0.

That also answers the second question in the title. Whether notes from years ago still exist depends on whether you kept a second copy, not on how fashionable the editor was.

## The AI camp and the pushback are not arguing about whether notes should exist

![Where AI ends and your vault begins](../../assets/inline-v2ex-personal-knowledge-base-03.jpg)

"Why keep a vault when AI exists?" is loud in the thread. The pushback is just as sharp:

- Knowledge that is all over the public web was never a good personal vault.
- AI can walk you into a pit. After that, have it write a runbook and **paste the runbook into your vault**. That is where the compounding starts.
- Another kind of note almost has to live with you: preferences, the context of a decision, notes about relationships, and workflows that run against intuition.

The boundary fits in one line:

**AI diverges and retrieves. The vault stores the context that is true for you.** Chat logs with nothing written back leave the vault empty.

One reply split that boundary into two stores. The personal vault holds only what you wrote or excerpted yourself. Next to it sits an "AI wiki," an index the model builds over that vault, filling gaps from its own knowledge or the web. Search looks at your vault first, and only then lets the model answer from its own knowledge.

Someone else made the tidy a Friday ritual: a Codex cron, before leaving work, folds the week into Obsidian. Tags sit at the top of each Markdown file.

The pushback gets sharper in two other lines. One person said that after AI, the amount worth writing down dropped by more than 90%, and the rest fits in Markdown inside Git. Another went further: if you cannot remember it, it is not yours, and senior people do not live by daily notes. Concrete steps are information. Knowledge is the system in your head that becomes default behavior. Someone else cleaned their vault after finding that their own notes made the model misjudge, and now lets the model diverge first, then adjusts.

Lock-in showed up in concrete form too. Years of Youdao notes export only to PDF, which you cannot edit again. ima was called easy to get into and hard to get out of. In the same stretch, someone said Tencent's products are easy to board and hard to leave, though an agent can still sync a copy out.

## Pick by constraint, not by faith

| Your constraint | A sensible start |
|------------|----------------|
| You fear loss, and you need to move the files | A local Markdown folder, or Obsidian, plus a sync disk or a private Git repo |
| GitHub is unstable where you are | A sync disk, or Alibaba Codeup. Do not self-host Git only to keep a backup |
| You often look things up away from your desk | Something online like Notion, plus a periodic Markdown export |
| The notes are mostly for an agent | A plain directory, plus MCP or a scheduled cleanup. Spend less time making the graph pretty |
| You do not actually write much | Flat Markdown, tags, and search. Start writing. Skip the heavy system |

Obsidian shows up often not because it is sacred, but because it sits close to three things at once: plain text, AI, and sync. Notion wins on the front door and on having every device. It loses on the network, and on the anxiety of being locked in. Apple Notes wins when you want to jot something down. It loses when you are tied to one ecosystem.

## A minimum recipe you can actually run

![A minimum viable personal knowledge setup](../../assets/inline-v2ex-personal-knowledge-base-04.jpg)

1. **One folder**, Markdown by default. Screenshots are fine if they are backed up with the files.
2. **One way to sync.** A sync disk or Git. Get one of them working first.
3. **Only three kinds of content.** Runbooks from pits you fell into, personal preferences and decisions, and excerpts you have not digested yet, with the source attached.
4. **AI does only three jobs.** Tidy, index, and write the conclusion back after a conversation.
5. **Wait three months** before Zettelkasten, bidirectional links, or a wiki you build yourself. If you are not producing notes, those are a hammer looking for nails.

Content beats form. The cleanest line in the thread:

> Shouldn't a knowledge base put content over form? Maintain it in the simplest way you can keep up.

## Related posts

- [[v2ex-invest-inverse-law|V2EX investing inverse law]]
- [[ai-economy-jobs-demand|Will AI shrink total jobs?]]
- [[judge-dev-ability-in-ai-era|Judging developer ability in the AI era]]
