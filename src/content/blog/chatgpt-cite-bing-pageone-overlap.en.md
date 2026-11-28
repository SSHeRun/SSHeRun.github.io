---
title: 'Only ~25% of ChatGPT’s Cited Sites Sat on Bing Page One'
description: "A test of 38 keywords: about 25% of cited sites were on Bing page one, 24.5% on Google, and 60.5% on neither. Bing is not a proxy for citations."
pubDate: '2026-11-15'
heroImage: '../../assets/cover-chatgpt-cite-bing-pageone-overlap-en.jpg'
tags: ['创业', 'LLM']
lang: en
translationKey: 'chatgpt-cite-bing-pageone-overlap'
---

If ChatGPT's retrieval is basically Bing, then **tracking Bing rank** should double as **tracking ChatGPT citations**.

[u/raja314 on r/TechSEO](https://www.reddit.com/r/TechSEO/comments/1xv27pf/25_of_the_sites_chatgpt_cited_were_on_bings_first/) stress-tested that hope on 2026-10-19. **About 25% of the cited sites were on Bing's first page. 24.5% were on Google's. 60.5% were on neither.** Bing is not a privileged proxy.

Below is the design of the experiment, then the numbers, then how the thread argued. The factions stay, and so do the magnitudes.

## 1. Why they ran it, and how

![Atmosphere: AI citations barely overlapping two SERP ladders](../../assets/inline-chatgpt-cite-bing-pageone-overlap-01.jpg)

In September, r/seo argued whether ChatGPT uses Google's index or Bing's. If the answer is Bing, the Bing trackers a team already has become free monitors of ChatGPT. The author, from RankControl, measured the overlap with real keywords.

| Item | Protocol |
|---|---|
| Date | 2026-10-19 |
| Keywords | 38: software / shopping / how-to / brand |
| SERPs | Same browser, US English UI; Bing + Google page one each |
| ChatGPT | Web app + a data vendor live feed; log every **cited site** |
| Match grain | **Domain-level** (different Forbes URLs still count). Loose, not an exact URL |
| Limits | One run per keyword, one day; browser outside the US |

Those limits matter. A single shot has a lot of variance. Matching on the domain inflates what counts as true overlap.

## 2. The main result: the overlap is thin, and the neither is thick

Of 38 keywords, ChatGPT **actually searched the web for 26**. Twelve were answered mostly from memory, mostly how-to and what-is. Across those 26 searches it cited **147** distinct sites.

| Metric | Value |
|---|---|
| On Bing page one | **25%** |
| On Google page one | **24.5%** |
| On both | **10%** |
| On neither | **60.5%** |
| Pre-cite candidate pool | 220 sites |
| Pool share on Bing page one | **18.6%** |
| Pool share on Google page one | **10%** |

How to read it.

- Bing and Google are about equal as an answer to "was the cited site already on page one for the seed keyword." **There is no Bing proxy privilege.**
- The pool leans toward Bing, 18.6% against 10%. Some people read that as a bias in the retrieval feed. Yet **the final citations still miss page one by a lot.**
- **60.5%** is the headline. Most cited sites are not on either first page for the keyword you tracked.

### By segment

| Segment | Example | Bing overlap | Google overlap |
|---|---|---|---|
| Brand (best) | asana vs monday | ~37% | ~33% |
| Software (worst) | help desk software | ~17% | ~20% |

Brand queries vary less. Vendor sites often show up both in the results and in the citations. Broad software terms get shredded by expansion.

## 3. The mechanism: it does not search the string you track

![Atmosphere: a short seed fanning into long rewritten searches](../../assets/inline-chatgpt-cite-bing-pageone-overlap-02.jpg)

A rewrite sample from the original post.

- What you tracked: `best crm for small business`
- What ChatGPT searched: `best CRM software for small businesses 2026 pricing features comparisons`
- The outcome: **1 of 9** cited sites sat on Bing's first page for the original keyword.

A follow-up from the poster, on 14 keywords.

| Comparison | Site overlap |
|---|---|
| Seed Bing page one vs the rewrite's Bing page one | only **23%** the same |
| Cited sites on the rewrite's Bing page one | **19%** (against 24% for the seed, on the same 14) |

Chasing the rewritten results did **not** improve the prediction of citations here.

**A payroll counterexample. Names beat the rank of the seed.** After the rewrite named Gusto, QuickBooks Payroll, OnPay, and ADP, and asked for official pricing, **5 of 7** cited sites were on that rewrite's Bing page one. The original keyword's page one had **zero**.

## 4. A map of the comments

### A. A separate index, and lag. This was the top comment, up 3

**tamtamdanseren:** do not assume it has live access to the results. Maybe it is a separate index. Test the delays over time.

**The poster.** OpenAI's docs say queries may be rewritten and sent to search providers, with a link to Microsoft's privacy note. So Bing is one feed. Research called **Labrador** claimed about **1.5%** overlap with Bing's top 20. Cloudflare and OpenAI announced a crawler pilot on Oct 15. The next idea: use last month's Bing page one to predict this month's citations.

### B. Brand queries, against broad ones

**Sakshambaranwal25:** about 37% fits brand queries that do not vary much. About 17% shows the damage of expansion on software head terms.

**The poster:** brand sites often show up on both sides. For big categories, making the **list of known names** may matter more than the rank of the seed.

### C. A replication, and page types. Ishan_GS and Growthspree

| Evidence | Number |
|---|---|
| 400 B2B buyer questions | ~**21%** of ChatGPT links on Google page one |
| 200 topics: short vs long (median 6 vs 22 words) | only **24%** of page-one sites in common |
| Link destinations | **98%** company sites; ~**50%** homepages, ~**23%** pricing |

A rank tracker keyed to a phrase like "help desk software" will not see citations of a homepage or a pricing page. They track the citations directly. The product is Salient.

![Atmosphere: vendor doors lit, review stalls dim](../../assets/inline-chatgpt-cite-bing-pageone-overlap-03.jpg)

**The poster:** in September, 12 buyer questions produced 94 cited pages. Only one was a roundup. Pricing, help, and product pages dominate the misses.

### D. A three-layer model. Upstairs_Control_611

The chain is written like this.

```text
tracked keyword → AI-rewritten search / fan-out → final cited source set
```

Sharing some retrieval upstream does not mean the seed's first page predicts the final citations. The **60.5% on neither** is the tell. Rankings are only supporting context.

**brilliantzen** adds the angle of logs and referrals, and a pitch for a product. A crawler fetching a page is not the same as that page being written into an answer.

### E. Bing feeds the retrieval. The model picks from a wider set. romerogers

25% is barely above 24.5%. A Bing tracker still misses about **3/4** of the citations. A pool of 18.6% against 10% can mean Bing helps retrieval, while the selection stays wide. Log the rewrites. The poster said the rewritten results did not make the citations easier to predict. The 60% on neither was not bucketed by type here.

### F. Stability. FailonOB_SEO and the poster

A single day, run once, wobbles. A mini-test the same day: 5 questions times 3 runs. Of 28 named products, 22 appeared every time. The top pick flipped on **2 of 5** questions. Those are names, not addresses. Citations may move more. The plan is to run the same keywords across days.

### G. The denominator, and which way the prediction runs. ArfadiaOfficial. This is the core criticism of the method

![Atmosphere: ranked-only / cited-only / overlap light zones](../../assets/inline-chatgpt-cite-bing-pageone-overlap-04.jpg)

**The share of cited sites that also rank on page one is not the chance that a page-one site gets cited.** The first number starts from citations. It ignores sites that ranked and were never cited.

To test rank tracking as a **predictor**, build a table **per query**.

| Cell | Meaning |
|---|---|
| ranked and cited | true overlap |
| ranked only | ranked, never cited |
| cited only | cited, not on the results you watched |

Same run, same location. Compare inside the query before you pool. Record the size of the pool. Split overlap of the **domain** from overlap of the **page**.

**The poster agrees** on the direction. The weak signal in the reverse direction is only this.

| Engine | Keywords where the number-one site was cited |
|---|---|
| Bing | **7 / 26** |
| Google | **11 / 26** |

The matches were at the level of the domain. The next version should be at the level of the page.

## 5. What to take away

1. **Do not proxy ChatGPT citations with the first-page ranks on Bing, or on Google.**
2. **Run the prompts and log the citations** directly. A panel of several engines is optional.
3. **Log the rewrites.** On broad terms, membership in the candidate list or the brand list can beat the rank of the seed.
4. The next experiments: the same run and location, page level, a confusion matrix per query, lag across days, the pool as the denominator, and buckets for homepages and pricing pages.

Related: [[geo-vs-seo-same-or-separate|Is GEO the same as SEO?]] The base can be shared. The exits have already forked. **A citation is not a ranking.**

## Related posts

- [[geo-vs-seo-same-or-separate|Is GEO actually separate from SEO? Three Reddit threads]]
- [[china-ml-research-volume-reddit|China ML research volume on Reddit]]
- [[overseas-product-zero-cost-cold-start|Low-cost overseas cold start]]
