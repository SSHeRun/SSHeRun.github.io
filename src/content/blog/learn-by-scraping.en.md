---
title: 'When I learn a new field, I scrape it first'
description: "When I learn a field, I scrape the best sources first. 233 of Simon's posts, then 80 WebAssembly documents, in under two hours."
pubDate: '2026-03-21'
heroImage: '../../assets/cover-learn-by-scraping-en.jpg'
tags: ['工具', '效率', 'Agent']
lang: en
translationKey: 'learn-by-scraping'
---

I have been reading Simon Willison.

He is a co-founder of Django, and one of the most active independent developers in AI tooling. His blog, simonwillison.net, has more than ten years of writing. Python, SQLite, applications of language models, data engineering. The density is very high.

At some point I thought: can I scrape the whole blog into a private knowledge base? Then, when I want his take on a technology, I ask an AI, instead of flipping through posts one by one.

The same move works in any field. Find the best sources in a direction, scrape them in a batch, and make them your own library for that domain.

![Pulling good sources into a private knowledge base](../../assets/inline-learn-by-scraping-01.jpg)

## The problem I hit

My first instinct was to tell OpenClaw what I wanted, and let it handle it.

In practice, a single article was fine. A batch was not. It installed some open-source tools, and came back with a lot of irrelevant links. It could not do "give me every post on this site."

What I needed was this.

1. A full list of the addresses of Simon's posts.
2. Each post scraped into clean Markdown.
3. Ideally, all of it inside a conversation with an AI, with no code of my own.

Then I found **XCrawl**. It does all three.

## What XCrawl is

XCrawl is a web-scraping API. It has four core verbs.

1. **Search.** Query a search engine, and get structured results: title, address, snippet, and rank.
2. **Map.** Scan a site, and list its addresses.
3. **Scrape.** Fetch one address as clean Markdown.
4. **Crawl.** A recursive crawl of a whole site, for a large batch.

It also ships a Skill for OpenClaw, so you can call these in natural language, without writing code.

**The setup is short.**

1. Register at https://www.xcrawl.com/?keyword=ut0qflxk and get a key.
2. A new account gets 1,000 free credits.
3. Hand OpenClaw the Skill docs: https://docs.xcrawl.com/zh/doc/developer-guides/openclaw/
4. OpenClaw installs the Skill.

## Scraping all of Simon Willison

### Step 1: Map, to get every post address

Map walks the sitemap and the graph of links, and returns the addresses that match. I filtered by year, and kept the last three years.

**The result: 233 post addresses.**

Simon is prolific. About 100 posts a year. By March 2026 he already had 24.

### Step 2: Scrape each body

Scrape is precision-guided. One address, one clean Markdown file. No navigation bar. No comments.

**The result.**

- 233 posts, in under 10 minutes.
- Clean Markdown for each one.
- Headings, code blocks, and links kept.

### Step 3: Save it locally, and analyze it with an AI

Because the output is Markdown, I had OpenClaw write the files into a local folder. Then I opened a Claude Code session on that folder.

I can now ask this.

> What does Simon think about SQLite?
> Has he written best practices for applications of language models?

**The result:** I have a working copy of Simon's brain. When I want to learn something, I ask.

## Building a library in a field you do not know

The case above assumes you already know who to learn from. More often, you do not even know whose work to read.

Add Search. Find the best sources first. Map each site. Then Scrape only the documents that match what you intend.

### A case: learning WebAssembly from scratch

**Step 1: Search for a direction.**

Query "WebAssembly learning." You get structured results: title, address, snippet, and rank.

From 40 hits, I kept five high-quality sites.

- A site of core documentation.
- A deep blog.
- An awesome list.

**Step 2: Map each site.**

Some sites had 20 essays. Some had 500 pages, mostly reference for an API.

Map lets you judge before you scrape, and keep only the slice that is valuable.

**Step 3: Scrape on purpose.**

Same as above. Fetch only what matches the intent.

**The result.**

- 80 high-quality documents.
- All of them clean Markdown.
- Saved locally as a knowledge base.
- **From "I know nothing about WebAssembly" to "I have 80 core documents of my own," in under two hours.**

![Asking an AI against a local knowledge base](../../assets/inline-learn-by-scraping-02.jpg)

## Five notes

### 1. Map first. Always.

No matter how sure you are, run Map and look at how the addresses are structured. A lot of sites do not match the pattern you imagined. Map saves you from a pile of junk pages.

### 2. The language of the search matters

The same keyword in English and in Chinese returns a completely different set. In a technical field, search in English first. The quality of the sources is usually higher.

### 3. Markdown output is the real convenience

Because the output is already Markdown, OpenClaw can drop the files straight into a local vault of notes. There is no conversion. It is ready to use.

### 4. Stability was better than I expected

XCrawl rotates IP addresses under the hood. A few hundred posts still run fast. Privacy and security felt fine to me. Some open-source stacks get blocked. I did not hit that here.

### 5. On compliance

XCrawl checks `robots.txt`, and it only collects pages that are public. Still, confirm the target site's policy on crawling yourself.

## How the loop of learning changed

**Before, it was this.**

1. Find the sources yourself.
2. Read them yourself.
3. Take the notes yourself.

**Now, it is this.**

1. Search for the sources.
2. Map the terrain.
3. Scrape.
4. Save it locally.
5. Learn in a conversation with an AI.

## The biggest shift

**The bottleneck moved from "I cannot find good content" to "can I ask a good question?"**

That is what learning should look like in the AI era.

## The essence

Take high-quality writing that is scattered across the internet. Turn it into a private library. Let an AI help you digest it.

---

**Original:** https://x.com/i/status/2034793001864872440

## Related posts

- [[cli-ai-revival|CLI: the command-line revival in the AI era]]
- [[x-3-open-source-tools-autoclip-cloud-mail-open-lovable|Three open-source tools from X: AutoClip, Cloud-Mail, Open Lovable]]
