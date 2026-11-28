---
title: '100 papers as an undergrad? Reddit splits China’s ML “volume” into incentives — not ethnicity'
description: "Reddit on Chinese ML volume: weekly papers and long author lists. Comments blame graduation metrics, and still credit open source. Filter by code."
pubDate: '2026-11-12'
heroImage: '../../assets/cover-china-ml-research-volume-reddit-en.jpg'
tags: ['LLM', '工程']
lang: en
translationKey: 'china-ml-research-volume-reddit'
---

> Source: [Can we talk about the ML research coming from China? [D]](https://www.reddit.com/r/MachineLearning/comments/1xteym8/can_we_talk_about_the_ml_research_coming_from/) (r/MachineLearning, about 161 upvotes and 55 comments; 51 of them scraped)

The original poster says they are not trying to bash Chinese researchers. The curiosity is still sharp. Machine-learning output from China, especially from researchers based in China, looks like it defies common sense. Undergraduate and graduate trajectories with 100 to 200 papers. A paper a week is not unheard of. Scholar profiles are packed with submissions. Coauthor lists run into the dozens or the hundreds on benchmarks and surveys. The work clusters in language models and multimodal models. It is thin on new mathematics, and thick on experiments, sometimes about 100 pages. Run the prose through ChatGPT or Claude, and suspicious sections light up. Pieces still land at ICLR and AAAI. They wonder about a publishing and hiring stack that is relatively closed, with jobs advertised on Xiaohongshu, Douyin, and Bilibili, and whether networks that endorse each other mint credentials.

The flair is `[D]`. The thread goes wide. Paper mills. Sturgeon's law. A PhD in Guangzhou. Jokes about "Zhang et al." Here is the map.

## What the fight is actually about

![Volume spectacle: incentives or ability?](../../assets/inline-china-ml-research-volume-reddit-01-en.jpg)

The fake question is whether Chinese people can do research. The real stack is three layers.

1. **Incentives.** Graduation, tenure, and funding are settled in paper counts and in the tier of the venue.
2. **Scale.** A huge system makes sins that exist everywhere more visible. Spam. Gift authorship. Drafting with a language model.
3. **Filters.** Serious readers already ignore the nationality on a PDF. They look for weights, code, and whether the work can be reproduced.

### Chart 1: one observation, three chains of explanation

```mermaid
flowchart TB
  Obs[Visible: volume / mega-authorship / LLM voice]
  Obs --> A[Incentive chain<br/>hard graduation quotas · tenure · funding KPIs]
  Obs --> B[Scale chain<br/>large base → more extremes → more visibility]
  Obs --> C[Contribution chain<br/>optimization tricks · open source · production use]
  A --> Risk[Spam · gift authorship · paper-as-a-service]
  B --> Risk
  C --> Value[Industry adoption · reproducible assets]
```

## Camps in the comments. There are 51

![KPIs, spam, and real contributions coexist](../../assets/inline-china-ml-research-volume-reddit-02-en.jpg)

### 1. Institutions, not magic

The top long comment, from someone who studied physics in Russia years ago, names the mechanism. You publish in order to graduate. Pay is tied to impact factor. So everyone is on every paper, and the boss is on every paper. A paper every few days is arithmetic. Someone notes that Western labs also put the boss on papers as a gift. The form is different.

People inside or near the system get concrete.

- A PhD in Guangzhou: top schools often want **multiple papers at the top tier** in order to graduate. Tenure counts the same way. A first author may do 80% or more of the work, and still feel forced to add people who did not contribute.
- Ordinary master's programs: four papers, of mixed size, crammed into the last two years of a three-year track.
- A master's at a C9 school: an annual review, and the bottom 10% is reviewed again. Fail, and you leave the doctoral track or leave entirely. The pressure is like a tenure track on steroids.

The thread's shorthand is **benchmaxxing**. Bureaucrats score people on metrics. Academics chase funding and prestige with the same yardstick.

### 2. Quality: scatter-guns, fake ablations, engineering wearing a research label

It is not only that there are many. It is how there are many.

- The old pattern: the same work, a new name, new equipment, submitted again years later.
- The newer pattern: tricks in the style of distillation, to lift the numbers, then a useless "novel module" for sale. Sloppy ablations. Stale baselines.
- On the review side: an undergraduate submission to ICLR was withdrawn. The profile showed six more withdrawals.
- A rant from a lab in the US, where about 90% of the students are Chinese: ChatGPT for the ideas, the analysis, the experiments, the code, the figures, and the decks for lab meeting. They present work they do not understand.

Others stress that papers from Chinese researchers **abroad** are often strong. The variable is local incentives and local filters. It is not bloodline.

### 3. Pushback: do not narrate an outlier as the average

Can you name one person you actually know with 100 papers in a year? One commenter says about 30 is the most they have seen, with heavy advising and a 996 schedule. Examples from Zhihu and from X, of 100 or more papers as a PhD, or 200 papers on language models with 24 accepted, get posted. The counter is immediate. Going viral proves an **outlier**. It does not prove that this is normal for an undergraduate. A Nature piece on mills in other countries gets linked too.

Detectors eat crow in the thread itself. Someone fed in a paper written with zero AI, and got 73% labeled as generated. The charge that they only prompt does not survive a broken detector.

### 4. Contribution: Sturgeon's law, plus real shipments

Junk paper mills are everywhere. The scale of Chinese academia just makes them more visible. The filter in production is colder.

> We look at the repository of weights, and at code that can be reproduced. No code, and the PDF gets ignored, whatever flag is on it.

And yet Chinese machine learning **does** ship techniques for optimization that became defaults in industry. Not only the DeepSeek flagships. A lot of solid open source. Sturgeon's law shows up. **When 90% is crap, a larger total still yields a larger absolute 10%.**

Someone who has worked on both sides: there is no hive mind. Nepotism may be worse than in the US. **The Chinese median feels stronger. The top 1% is on par.** The same pressure squeezes out both shady work and genuine work.

![Paper mills and reproducible crates can coexist](../../assets/inline-china-ml-research-volume-reddit-04-en.jpg)

| Camp | Core claim | Typical evidence |
|---|---|---|
| Incentive / KPI | High volume is first an arbitrage of the rules | Graduation quotas, the math of tenure, a paper in a few days as arithmetic |
| Quality / spam | Not only more. How it is more | Renames, fake ablations, engineering rebadged as novelty, withdraw after submit |
| Pushback | Do not narrate outliers as the mean | Viral stories of 100 papers prove rarity. Detectors are unreliable |
| Real contribution / open source | Sturgeon, plus an industrial filter | Weights and code speak. The absolute 10% also scales with volume |

### Chart 2: the mass of comments. A rough cut by hand, of 51

```mermaid
pie showData
  title Comment stance (approx.)
  "Incentive / KPI framing" : 14
  "Quality / spam critique" : 12
  "Pushback on overgeneralizing" : 9
  "Credits real contributions / OSS" : 8
  "Jokes / other" : 8
```

## My take

![Filter by reproducibility, not flags](../../assets/inline-china-ml-research-volume-reddit-03-en.jpg)

Put the original poster's confusion together with the thread's teardown. A steadier line is this.

| A misread | A steadier read |
|---|---|
| A paper a week means magic, or ancestry | First it is a hack of the incentives. Language models only accelerate an old disease |
| Outliers mean all Chinese researchers | A large base means more extremes, and more surface on the timeline |
| Either it is all spam, or it is all gold | Both can be true at once |
| Acceptance at a venue means trust | Dumps with no code and no weights get downranked by default |
| Race the volume of PDFs | Chase the 10% that became a habit in industry, and open source |

Science is in a phase of content inflation. The thread's word for it is enshittification. The fix is not a different flag. It is **changing the metrics that settle the score**, and readers voting harder with whether the work can be reproduced.

## A domestic echo, the next day

The same week, a fall-recruiting thread on V2EX mirrored this post. On paper, the venues, the internships, and the agents look elite. Follow-ups on tokens, prefill, and the KV cache land, and it falls apart. Half understood. Anxious, and accelerating. Abroad asks how output can be this high. At home, you see what that height looks like across an interview table. The paired write-up is [[paper-arms-race-reddit-v2ex|Two sides of the paper arms race]].

## Related posts

- [[paper-arms-race-reddit-v2ex|Two sides of the paper arms race: Reddit × V2EX]]
- [[geo-vs-seo-same-or-separate|Is GEO really separate from SEO?]]
- [[ai-era-clarity-matters|The scarcest skill in the AI era: saying things clearly]]
- [[judge-dev-ability-in-ai-era|How to judge coding ability in the AI era]]
- [[selling-software-still-a-business-ai-vibe|Is selling software a fake problem now?]]
