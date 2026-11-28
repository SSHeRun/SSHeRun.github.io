---
title: 'An agent-friendly blog'
description: "People read the HTML. Agents read Markdown. How this site generates llms.txt, a full-text file, a .md URL, and JSON-LD for every post."
pubDate: '2026-03-18'
heroImage: '../../assets/cover-hello-world-en.jpg'
tags: ['Agent', '工程']
lang: en
translationKey: 'hello-world'
---

## Why be agent-friendly?

The old logic of a personal site is simple. A person arrives, sees a polished page, reads, and leaves.

In 2026, humans are no longer the only visitors. More and more AI agents browse, collect, and summarize on someone's behalf. When an agent opens a typical blog, it gets a pile of HTML, CSS, and JavaScript. Most of that is noise.

**Agent-friendly** means the same content also exists in a form a machine can consume. The site has a face for people, and a set of structured-data and plain-text interfaces for agents.

![Human blog and machine-readable dual interface](../../assets/inline-hello-world-01.jpg)

## What this site does

### 1. llms.txt — a map for LLMs

[llms.txt](https://llmstxt.org/) is an emerging convention. It is a cousin of `robots.txt`, with the opposite job. It does not say "stay out." It says "if you came, start here."

This site's `/llms.txt` is generated at build time. It includes:

- a short introduction to the site and the author
- the title, link, and summary of every post
- a sketch of how the site is organized
- pointers to the full content

An agent can read one file and understand the site.

### 2. llms-full.txt — the full context

When an agent needs the depth, `/llms-full.txt` puts every post's Markdown into a single document. One request returns the whole set of posts. There is no page-by-page crawl.

### 3. Raw Markdown endpoints

Every article has a matching `.md` URL. This English post is at `/en/blog/hello-world.md`. The Chinese original is at `/blog/hello-world.md`.

That follows the llms.txt recommendation. Each page has a plain Markdown twin, so a machine can skip the HTML and take the text.

### 4. JSON-LD

Each HTML page embeds Schema.org `BlogPosting` JSON-LD: title, description, publish time, author, language, and keywords. Search engines and AI crawlers can read the metadata without guessing.

### 5. Open discovery

- `/robots.txt` — crawlers are welcome
- `/rss.xml` — RSS
- `/sitemap-index.xml` — the sitemap
- `<link rel="help" href="/llms.txt">` — a discovery hint in the HTML head

## These endpoints are generated

None of the agent-facing files are copies maintained by hand. Astro builds them from the content collection. Write a new post, and `llms.txt`, `llms-full.txt`, and the `.md` endpoints update together.

The version that lasts is the one with no upkeep.

![A knowledge base as connected structured nodes](../../assets/inline-hello-world-02.jpg)

### 6. Obsidian-style wikilinks

The Markdown pipeline understands Obsidian wikilinks, so a note can ship from a vault without the links being rewritten.

Supported forms:

- `[[post-slug]]` — a link to a post
- `[[post-slug|display text]]` — a custom label
- `[[post-slug#heading]]` — a jump to a section
- `![[image.png]]` — an embedded image

For more notes on systems and Windows, see [[winpe-pecmd-commands|PECMD commands in WinPE]] and [[vs-atl-exe-cannot-generate-dll|VS ATL exe template cannot generate a DLL]].

## What next

This is a starting point. Following the idea in [what a personal site becomes in the agent era](https://x.com/i/status/2033784623864680927), later experiments could include:

- **A knowledge persona you can talk to.** An agent that actually knows everything you have written.
- **Capability, not only essays.** Interactive playgrounds alongside the posts.
- **An interface that notices why someone came.** Different visitors, different responses.

Don't just display yourself. Deploy yourself.

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[agent-skills-hub|Agent Skills Hub: finding and managing good Skills]]
- [[dual-entry-human-agent-design|Two product entrances: design for humans and agents]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
