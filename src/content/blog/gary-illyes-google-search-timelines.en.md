---
title: 'Gary Illyes’ Google Crawl / Index / Serve Clocks: How to Read Them'
description: 'Gary Illyes shared Google''s internal crawl, index, and serve timelines: three stacked clocks, not an SLA, plus how to triage stale results.'
pubDate: '2026-11-15'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-gary-illyes-google-search-timelines-en.jpg'
tags: ['工具', '教程', '工程']
lang: en
translationKey: 'gary-illyes-google-search-timelines'
---

"I changed the title yesterday—why hasn't Google updated it yet?" Most of the time, Google is not broken. Teams simply lump **three separate clocks** into one and forget that their delays **stack**.

On 2026-10-05, [Barry Schwartz at Search Engine Roundtable](https://www.seroundtable.com/google-crawling-indexing-serving-data-42225.html) documented internal timelines that Gary Illyes shared at Europe's **Google Search Central Live Deep Dive**. Each process lists a Typical duration alongside a Slowest case (a fastest column was mentioned on stage, though public write-ups center on these two). John Campbell of We Are Roast called it the highlight of the day, and Neil McCarthy shared the charts as well.

Gary later added a crucial caveat for Barry: **this was an exercise to see whether the audience could relate to numbers pulled internally into the slides**, not a public service-level agreement (SLA).

![Gary Illyes crawling / indexing / serving timeline chart](../../assets/inline-gary-illyes-google-search-timelines-01.jpg)

## 1. Two caveats before the tables

Keep two framing rules in mind before reading a single number:

| Caveat | Meaning | Practical takeaway |
|---|---|---|
| Linked processes | No crawl → no index; upstream delay stacks | “~1.5h end to end” ≠ “homepage in 1.5h after Inspect” |
| Not an SLA | Internal analysis + room calibration | Typical is magnitude; Slowest often quality / conflict veto |

When troubleshooting, identify which layer you are in before looking up a row:

| Layer | Symptom | Check first |
|---|---|---|
| Crawling | Long “Discovered – not indexed” / crawl cliffs | robots, capacity, server errors, sitemap |
| Indexing | Crawled but not indexed, or canonical thrash | quality, duplicates, rendering, structured data |
| Serving | Indexed, but title / snippet / image stale | snippet cache, manual actions, core / spam updates |

## 2. Crawling: discovery can be fast; revisits are often slow

Start at the upstream crawling layer.

![Crawler discovering and revisiting site corridors](../../assets/inline-gary-illyes-google-search-timelines-02.jpg)

| Process | Typical | Slowest |
|---|---|---|
| Discovery (new URL) | ~20 hours | Weeks to never |
| Refresh (known URL) | ~30 days | Weeks to never |
| Sitemap processing | ~24 hours | Up to 14 days, or never (quality) |
| robots.txt update | ~24 hours | 25 hours |
| Crawl capacity update | 4 hours to 1–2 weeks | 1–3 weeks (in recovery) |
| Crawl demand update | ~20 hours | Weeks to months |

Two practical points stand out:

1. **Roughly 20 hours for a new URL** measures discovery, not when a page starts ranking.
2. When a server struggles, **crawl capacity can drop in seconds**, while recovery follows the crawl capacity update row and takes anywhere from hours to weeks.

Known-URL refresh sitting at around **30 days** Typical explains most tickets that begin with "I edited the copy and the SERP (search engine results page) didn't budge."

## 3. Indexing: end-to-end can be fast; conflicts stretch into months

Once a page has been fetched, it moves into the indexing layer.

![Documents flowing into an index vault](../../assets/inline-gary-illyes-google-search-timelines-03.jpg)

| Process | Typical | Slowest |
|---|---|---|
| Rendering | Seconds to render, hours in the queue | Days to weeks |
| Meta annotations | 45–90 minutes | 1–4 days |
| Link annotations | Minutes to 1–3 weeks | Months |
| Indexing (end to end) | ~1.5 hours | Months or never (quality) |
| Removal | 1–3 weeks | Months |
| Canonicalisation change | 1–3 weeks | Months (conflicting signals) |
| Site move | 1–3 months | 6 months to 1 year+ |
| Structured data updates | Hours to 1–2 weeks | Weeks or never (quality) |
| Images | Hours to days | Weeks to months |
| Videos | Hours to days | Weeks to months (deep analysis) |

Four details matter when reading this table:

- **Roughly 1.5 hours end to end** reflects the magnitude when every critical path clears smoothly.
- **Canonical changes and removals** usually operate on a scale of weeks, and conflicting site signals can push them into months.
- **Site moves** typically take 1–3 months, though a *small* move can settle in weeks depending on scale and signal consistency.
- Images and videos run on their own clocks, with video deep analysis moving more slowly.

## 4. Serving: owner removals are fast; core updates are slow

Even after indexing finishes, the serving layer updates search cards on its own schedule.

![SERP cards refreshing at different speeds](../../assets/inline-gary-illyes-google-search-timelines-04.jpg)

| Process | Typical | Slowest |
|---|---|---|
| Removal in Search Console (owner) | ~2 hours | 24 hours |
| Snippet update | 1–2 days | Several weeks to months |
| Title update | 1–2 days | Several weeks to months |
| Text result image update | 1–2 weeks | Several weeks to months |
| Manual action removal | 1–2 weeks | 4–6 weeks, or much longer (dormant sites) |
| Core update change | 3–6 months to recover | 6 months to 1 year (next core update) |
| Spam update change | 1–2 weeks (continuous) | Months (batch refreshes) |

Three nuances are easy to mix up:

- A **core update** rolls out over roughly **2–4 weeks**, while the *feeling* of traffic recovery often takes **3–6 months**.
- A **spam update** rolls out in roughly **1–2 days**, with continuous scanning typically showing effects within 1–2 weeks.
- An owner removal in Search Console (SC), at around 2 hours, is a completely different request from waiting days or months for a new snippet after editing a title.

## 5. Misread vs better read

Putting the five most common misreads side by side makes the gaps obvious:

| Misread | Better read |
|---|---|
| ~1.5h end to end → ranks tomorrow | Still stack discovery / refresh, quality, serving cache |
| Stale SERP after edit = Google broken | Known-URL refresh ~30d; serving has its own clock |
| Site move in one weekend | Months typical; conflicts can run a year+ |
| Core-update bounce next week | Recovery often quarterly; slow path = next core |
| Sitemap submit guarantees inclusion | Slowest includes `never (quality)` |

Notice how **quality vetoes** keep appearing in the Slowest column for sitemaps, indexing, and structured data. Waiting does not compound in your favor here—you have to improve crawlability, uniqueness, and content signals.

## 6. Triage for "why hasn't it updated yet?"

When a ticket lands in your queue, walk through this decision tree before chasing ghosts:

```mermaid
graph TD
  Q["Page changed, search result didn't"] --> A{"Search Console URL Inspection: indexed?"}
  A -->|"No, not crawled"| C["Crawling: robots, server errors, sitemap, internal links"]
  A -->|"No, crawled not indexed"| I["Indexing: quality, duplication, canonical"]
  A -->|"Yes"| B{"Last crawl after your change?"}
  B -->|"No"| R["Wait for revisit: known URLs ~30 days typical; request a recrawl"]
  B -->|"Yes"| S["Serving: titles and snippets 1–2 days to weeks"]
```

Most tickets land in the two bottom-right boxes: the page was indexed long ago and Google either has not fetched the updated version yet, or fetched it while the serving layer has not refreshed. Neither case is a failure. Identify the box first, then decide whether to wait or investigate.

Remember that "Request indexing" only nudges the crawl step. It does nothing for the quality judgment or serving caches downstream, so do not expect it to speed up every clock at once.

## 7. Set review times by change type

Finally, translate the tables above into a practical review schedule—when to check back first, and when to escalate:

| Change | First check | Escalate after |
|---|---|---|
| New post | ~1 day, to see if it was discovered | Two weeks undiscovered: check sitemap and internal links |
| Title / description edit | 2–3 days | Weeks unchanged: check whether Google rewrote it, or the page wasn't recrawled |
| Canonical change / page merge | 1–3 weeks | Months of flip-flopping: look for conflicting signals |
| Site move | 1–3 months | Unstable after six months: audit redirects and old-URL signals one by one |
| Traffic drop after a core update | 3–6 months for recovery | Wait for the next core update; change content, not tech |

The real value of this table is **managing expectations**. Put the review date directly in the ticket, and most "is Google broken?" follow-ups never happen.

## Related posts

- [[geo-vs-seo-same-or-separate|GEO vs SEO]]
- [[chatgpt-cite-bing-pageone-overlap|Only ~25% of ChatGPT citations sit on Bing page one]]
- [[bot-trap-invisible-link|Invisible link traps: crawlers and humans see different pages]]
