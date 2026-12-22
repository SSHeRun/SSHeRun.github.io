---
title: 'Making E-E-A-T Real with GEO Entities: How Five AIs Break Down Queries, and Why Trust Comes First'
description: 'Search your own name and the AI says "possibly different people with the same name." After 12 rounds in a month, 100 of 139 disambiguation questions were answered right. A table of how five AIs fan out queries, plus the most overlooked part of E-E-A-T: trust, and that machines only trust third parties.'
pubDate: '2026-12-22'
heroImage: '../../assets/cover-geo-entity-eeat-ai-search-en.jpg'
tags: ['LLM', '工程', '创业']
lang: en
translationKey: 'geo-entity-eeat-ai-search'
---

Source: X [@GoSailGlobal](https://x.com/GoSailGlobal/status/2134828827905773837) (2026-12-21) by Jason Zhu (Yansen Zhu), founder of Agent Skills Hub and GoSailGlobal LLC, a former search/recommendation and knowledge-graph algorithm engineer at a large platform. The original is a write-up of his talk at the Shenzhen SEO year-end meetup.

On 1 December, he searched his own pinyin name and Google's AI Overview said: "public records are fairly limited, possibly involving different people with the same name." There are 10.4 million pages mentioning Jason Zhu, and at least 18 same-name nodes in the knowledge graph.

After 12 rounds of changes over a month, on 13 December the same search returned his role as founder of Agent Skills Hub (~300,000 skills) and GoSailGlobal LLC, his prior work as an algorithm engineer, and his report *Blue Book of Agent Skills 2026*. Across four disambiguation sets, 100 of 139 answers were correct, with only 7 confusions.

Two parts of the original are worth the read: his measured comparison of how five AIs split queries and cite sources, and the three moves that make E-E-A-T real. Here they are.

## How five AIs break down a Chinese question

![Making E-E-A-T real with GEO entities — overview](../../assets/inline-geo-entity-eeat-ai-search-01.jpg)

Take "how do I fix a lawn overgrown with weeds". Classic search cuts the sentence into "fix" and "lawn". AI search first runs a query fan-out in the background, splitting into "best lawn herbicide", "weed control without chemicals", "how to prevent weeds in a lawn" and other sub-queries, retrieves each, then blends the answer.

| Platform | How it splits and where it searches | Citing habits |
|---|---|---|
| ChatGPT | Often rewrites Chinese questions into English, then queries Bing | When a brand term appears, 63% of the time in the site's data it appends "official" and locks to `site:` for the official source |
| Claude | Triggers multiple search rounds as needed | Adds a Chinese-language source query for Chinese questions; strict IP risk control for domestic IPs |
| Gemini | Shortest search terms (median 5–6 words), exposed in the API, hidden in the app | Chinese questions often do not trigger web search at all |
| Google AI Mode | Uses classic organic rankings as the base, runs fan-out in parallel | Sub-queries never exposed; relies heavily on existing index weight |
| Perplexity | Runs real-time RAG on every question | Conclusion-first guest posts or backlinks easily win citations, but the body rarely names your brand |

Two conclusions fall out of the table. **First, overseas businesses need an English site**—Gemini often will not search the web for a Chinese question. **Second, real user queries are an asset you must store yourself**: Search Console and GA4 queries expire, while keyword-suggestion tools produce synthetic phrasing far from what people actually type.

Do not average across platforms. Split by "engine × free/paid user state" and store the original user query, phrasing source, fan-out sub-queries, whether the site was cited, and whether the brand was named.

There is also a data-science reminder. SEO retrospectives love to screenshot a traffic bump two weeks after an edit and call it a win; that is only correlation. A/B controls or causal inference are what count. On a small evaluation set of a few dozen questions, the effect often has to be 23 to 118 percentage points wide to have statistical power.

## In E-E-A-T, trust is the base

Google's Search Quality Rater Guidelines, revised 10 December 2026, say plainly in section 3.4: among Experience, Expertise, Authoritativeness and Trust, **trust is the core**. The example given: an experienced financial scammer with solid expertise and slick talk still gets the lowest page-quality rating if the underlying source cannot be trusted.

One common myth to clear up: many think the model crawls your page's JSON-LD the moment it answers. A slide at Google Search Central Live Zurich on 4 December, *Where Structured Data Goes: Clarifying the AIM Myth*, clarified that structured data enters Google's cleaning and indexing pipeline first, settles into "Verified Indexed Entities", and AI Mode grounds its answers on those verified entities.

Where does Google verify that you are trustworthy?

1. How you describe yourself on your own site;
2. What real substance the main content shows;
3. What independent third-party sources say about you.

**When your own description conflicts with a third party, the machine always believes the third party.** Third-party reputation takes time; the first two are yours to control.

One causality trap: people envy the nice Google Knowledge Panel to the right of a competitor's name and assume creating the panel creates authority traffic. The real chain runs the other way—first build cross-verifiable trust and authority across the web, and the Knowledge Panel surfaces as a natural result.

## Three moves, and three pitfalls

![Making E-E-A-T real with GEO entities — detail](../../assets/inline-geo-entity-eeat-ai-search-02.jpg)

**One, a single site-wide @id + ORCID.** In the JSON-LD of every page across three sites, pin one identifier (e.g. `https://jasonzhu.ai/#person`) wherever the person is mentioned, with sameAs pointing to 12 platform profiles; the author of works, founder of products, and founder of the company all point back to the same @id. Then register a free ORCID, fill in the Chinese/English/pinyin names and the site, and add it to sameAs. By 5 December, checking OpenAlex showed 10 patents and works that had been scattered under different same-name authors now merged under his name.

> Pitfall: in the semantic spec, sameAs may only hold "the same person's profiles on different platforms"; stuffing article URLs muddies the graph. Check structured data against the live rendered HTML, not local notes—his local checklist said "sameAs cleaned up", but the live HTML still had 10 article links mixed in.

**Two, align names, avatars and bios across platforms, and link both ways.** GitHub, X, LinkedIn, Kaggle, YouTube and ORCID use identical display names, avatars and one-line bios, with the website field pointing back to the homepage; the site's sameAs points out, and each profile links back.

> Pitfall: mixing a personal English alias, a company name and an X account under one name made the model collapse "you the person" and "your company" into one fuzzy entity. Splitting the company name off for the LLC and keeping only personal profiles in the person's sameAs cleared the relationship.

**Three, own data nobody else has, with attribution in the first sentence.** Google's criteria at the event: "focus on original data and real-world results that AI models cannot synthesize from public web data alone." He turned three years of overseas payment-platform checkout links and transaction distributions into five original datasets, uploaded them to Zenodo for permanent DOIs, bound them back to ORCID, and wrote the attribution in the first sentence. On 13 December, searching the unbranded phrase `"200000 checkout links"`, the AI Overview's first sentence credited "Jason Zhu (jasonzhu.ai)" and the report's full title.

> Pitfall: server logs showed AI crawlers' top 20 most-read pages; 13 of them had no attribution in the opening paragraph at all—feeding anonymous material to the models. Fix those 20 pages first; the return is highest.

## The honest scorecard: recognizing you is not recommending you

| Item | Result | Takeaway |
|---|---|---|
| Disambiguation (4 sets, 139 questions) | 100 right, 7 confusions | Fixed @id + two-way sameAs works immediately |
| Unbranded data trace ("200000 checkout links") | AI Overview first-line attribution | Original data + DOI + first-paragraph credit holds |
| Unbranded citation rate (4 platforms, 1,248 answers) | 5%–47% | Recognized ≠ recommended; category terms still depend on overall weight |
| Conclusion-first test (3 rounds) | positive direction, p ≈ 0.07 | not past the 0.05 significance bar |
| Knowledge Panel subtitle | not stable yet | still needs third-party authoritative media |

## A 30-minute self-check

1. Open the homepage source and search for `@id`—does every page referencing you or the company use the same identifier?
2. Open three to five profiles you run—are names, avatars and bios aligned, and do they link back to your site?
3. Pick a number only you have published, ask several AIs, and see whether they credit your name.

The author open-sourced the checklist as [github.com/zhuyansen/geo-seo-skills](https://github.com/zhuyansen/geo-seo-skills).

## Related posts

- [[geo-vs-seo-same-or-separate|Is GEO really separate from SEO? Three Reddit threads say the quiet part out loud]]
- [[chatgpt-cite-bing-pageone-overlap|Only about 25% of sites ChatGPT cited were on Bing's first page]]
- [[gary-illyes-google-search-timelines|Gary Illyes' Google crawl, index and serving clocks]]
