---
title: 'A checkup after 106 posts: what I changed on this blog, and why'
description: 'After 106 posts and ~180k Chinese characters, a blog checkup fixed an overloaded tag, added search, a TOC, and a start page, and expanded 10 short posts.'
pubDate: '2026-11-16'
heroImage: '../../assets/cover-blog-checkup-after-106-posts-en.jpg'
tags: ['设计', '工程', '效率']
lang: en
translationKey: 'blog-checkup-after-106-posts'
---

When this blog reached its 106th post and roughly 180,000 Chinese characters of body text, I did something I should have done earlier: **instead of writing something new, I stopped to check whether what I had already written was easy to read.**

The answer stung a little. Writing more does not automatically make a site better to read, and a growing archive made older posts harder to find. Here is what the checkup turned up, what changed, and the reasoning behind those changes.

## What the checkup found

![A blog checkup starts with the data](../../assets/inline-blog-checkup-after-106-posts-01.jpg)

Before changing anything, I pulled the numbers first. Five metrics stood out right away:

| Problem | Data | Consequence |
|---|---|---|
| One tag covering half the site | "Thinking" was on 49 of 106 posts, about 46% | Opening that tag was the same as opening every post; filtering stopped working |
| Thin short posts | The 10 shortest averaged under 750 characters | Readers finished them with nothing to take away |
| Missing links | 3 posts had no related-posts section; 3 English versions used an inconsistent heading for it | Each post was a dead end with no next step |
| No entry for newcomers | The homepage was a plain chronological list | First-time visitors had no idea where to start |
| Long posts without a table of contents (TOC) | Ten posts run past 3,000 characters | Reaching a specific section meant scrolling all the way |

The audit also caught a quiet bug in the styling: the homepage referenced a CSS variable, `--bg`, that did not exist, so the background had been falling back to the browser default all along. It stayed invisible in light mode and only showed up after switching themes. Issues like that rarely surface until you inspect the whole site.

## The reader side: easy to find, easy to keep reading

With the problems listed, I started on the reader path. Every change aimed at one question: **can a first-time visitor find a post they want within five minutes, and keep reading from there?** Along that journey, each stop gained one missing piece:

```mermaid
graph TD
  A["Homepage"] --> B["Start here: 3 first reads + 4 reading paths"]
  A --> C["Read by theme"]
  A --> D["All posts: search + tag filters"]
  B --> E["Post page"]
  C --> E
  D --> E
  E --> F["Side TOC: jump to a section"]
  E --> G["Related posts: read the next one"]
  G --> E
```

Across the actual pages, that meant five updates:

- **Homepage**: added a stats strip (posts, words, themes, and languages), theme-based entry points, and six featured posts. Featured cards now place the image on top and the title below, because the cover already prints the title and overlaying another text layer only adds clutter.
- **"Start here" page**: added a dedicated guide featuring three first reads and four reading paths (agents, product, career, and models), with four posts each ordered so one topic builds on itself.
- **Post list**: added a search box (press `/` to focus it) and tag filters synced to the URL, making filtered results such as "Agent tag, searching claude" directly shareable. Grouping moved from years to months, since 103 of the 106 posts were written this year and grouping by year separated almost nothing.
- **Post page**: added a floating TOC on wide screens that highlights the active section, `#` anchors next to headings for sharing specific passages, horizontally scrollable wrappers around tables so they no longer break phone layouts, and automatic captions under images.
- **Footer**: expanded one line of copyright text into three columns covering site navigation, RSS, and entry points for agents.

## The content side: splitting a tag and deepening posts

Once the navigation was in place, I turned to the two gaps in the content itself: tags and short posts.

![Where readers start](../../assets/inline-blog-checkup-after-106-posts-02.jpg)

**The tag split** followed one clear rule: "Thinking" stays only on posts that argue a point of view or method. Posts on model capability moved to LLM (large language models), posts on agents moved to Agent, and posts on SEO (search engine optimization) and crawlers moved to engineering and tools. In total, 24 posts were retagged, bringing "Thinking" down from 49 posts to 25 so the tag page works as a filter again.

Because each cover prints its tags, every retagged post needed a new cover image: 24 posts across Chinese and English meant 48 images. That kind of batch work belongs to a script, leaving me to spot-check the output.

**Deepening** followed one rule of its own: **no padding, only additions readers can put to work right away.** In practice, those additions took three forms:

| Form | Example |
|---|---|
| Comparison tables | Troubleshooting: "symptom → real cause → fix" |
| Flow diagrams | Which checkpoints a request passes through; how to triage a ticket |
| Checklists | Pre-launch checks, a four-week validation board, an interview task you can use as-is |

The 10 shortest posts grew from 7,415 to 11,577 Chinese characters of body text, an increase of about 56%. Word count was never the goal; each new section had to pass a simple test: after reading this paragraph, can the reader go and use it immediately?

## The side facing agents

After tidying up for human readers, I also checked the experience for another audience. Since the [very first post](/en/blog/hello-world/), this blog has aimed to be agent-friendly, so the checkup cleaned up those entry points as well:

- The footer lists `llms.txt`, `llms-full.txt`, RSS, and the sitemap so both people and agents can spot them quickly.
- Replacing the trailing `/` on any post URL with `.md` returns a plain-text version.
- The [hidden-link trap](/en/blog/bot-trap-invisible-link/) continues counting crawlers that ignore the rules.

People read web pages and agents read plain text. Both pull from the same content through different doors.

## A few lessons

Looking back at the whole checkup, four takeaways stand out:

1. **Tags are filters for readers, not moods for the writer.** While drafting, every post felt like it had some "thinking" in it. Readers click a tag to narrow the list, and a tag covering almost half the archive stops narrowing anything.
2. **A start page helps newcomers more than homepage polish.** However clean the homepage looks, it remains a chronological list. One "Start here" page tells new visitors which three posts to read first.
3. **Checks should catch omissions.** The `verify:blog` step in the publishing flow validates covers, tags, and cross-links. After this cleanup, it dropped from 5 lingering warnings to zero, not because the rules relaxed but because the gaps were actually closed.
4. **Looking back is harder than writing forward.** Finishing a new post brings quick satisfaction, while fixing old ones is a pile of small, fiddly edits. Yet those small edges are exactly where readers get stuck.

The next checkup will probably happen around post 200.

## Related posts

- [[hello-world|An agent-friendly blog]]
- [[bot-trap-invisible-link|Hidden-link bot trap on a static site]]
- [[dual-entry-human-agent-design|Two product entrances: design for humans and agents]]
- [[gary-illyes-google-search-timelines|Gary Illyes: how long crawling, indexing, and serving take]]
