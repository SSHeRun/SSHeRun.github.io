---
title: 'The V2EX Investing Inverse Law: When the Crowd Says No'
description: "Two V2EX threads: bottom-fishing A-shares drew mostly no, and a US selloff drew mostly buy. The inverse law is a thermometer, not a steering wheel."
pubDate: '2026-11-27'
heroImage: '../../assets/cover-v2ex-invest-inverse-law-en.jpg'
tags: ['思考', '创业', '效率']
lang: en
translationKey: 'v2ex-invest-inverse-law'
---

Disclaimer: this is a note on the mood of a forum, and on behavioral finance. It is **not** investment advice. You own your losses.

The two threads read better as a pair.

1. [Is it time to bottom-fish?](https://www.v2ex.com/t/1259867). ChiNext plus CSI 500 ETFs, spare cash, no leverage, a hold of 3–5 years, and a target of about 20%.
2. [Should I flee today? US stocks crashed](https://www.v2ex.com/t/1254880). The title says flee. The comments mostly say buy.

The line was not free-floating. In the bottom-fish thread, someone pasted the link to the flee thread and told the poster to have an AI count the page, then dropped a line that is half a joke and half a doctrine.

> Have an AI count how many people on this page lean for it, and how many lean against it. **The higher the ratio of opposition, the more you should do it.** The V2EX investing inverse law always holds. Most people here have money because they are programmers. On investing, most of them are still big retail leeks.

## Thread A: what people actually advised

![Sentiment layers in the A-share bottom-fish thread](../../assets/inline-v2ex-invest-inverse-law-01.jpg)

| Cluster | Typical advice |
|---------|----------------|
| Wait / avoid | Not the bottom; wait for lower levels or dead volume; avoid A-shares; weak credit impulse; 20% in 3–5y is not free |
| Conditional yes | No all-in; DCA / tranches / grid; tiny starter size; only if you can stomach −20% first |
| Change venue | Get a HK bank path; look at Nasdaq / Hang Seng Tech |
| Product nerding | Dividend / low-vol for long holds; ChiNext concentration and export risk |
| Meta | The inverse law itself; “fade V2EX, buy a seaside villa” after a bounce |

A few bits are executable, and they show up across the camps.

1. **Process beats calling the exact low.**
2. **Write down the drawdown you can live with before you enter.**
3. **Access constrains the universe.** No rails overseas is not the same as "you must eat A-shares." The original poster said the Hong Kong Stock Connect threshold is high, he has no reliable path to US stocks, and a QDII regular purchase is capped at ¥10 a day, which is why he felt stuck with A-share broad ETFs. Someone replied that a Southern Fund Nasdaq product allows ¥200 a day.

His original plan was not a regular purchase. He meant to buy in a few tranches over several months, hold, and sell in tranches after it was up 20%. He later narrowed that to four or five buys over one or two months. In a supplement he wrote that the comments shook him and he did not buy; if he did, it would only be a little.

The wait camp also brought numbers: new social financing in October was ¥1.14 trillion, against ¥3.55 trillion in September, and renminbi loans fell by ¥100 billion that month. The comment framed this as firms not expanding and households not adding leverage, and labeled it not advice. Another reply defined a bottom as volume under ¥1 trillion and most people no longer watching the market. The date that keeps coming up for the rate decision is December 10.

## Thread B: the title says flee, the comments say buy

![One-sided buy chorus on a US down day](../../assets/inline-v2ex-invest-inverse-law-02.jpg)

It is the same community. Threads about A-shares lean cynical. Threads about a down day in US stocks lean toward buying the dip, toward being greedy when others are fearful, and toward a regular purchase that ignores one day. The minority says: it is not done falling, a truck reversing can still run you over, and if the premium is rich, wait.

That is path dependence. It is not proof. One reply made the memory specific: every deep Nasdaq hole eventually got told as a new high, while the A-share peak at 6,000 points is the one that still hurts.

The chorus includes people who acted on it. One said they borrowed to buy 20% of the dip. Another warned that a truck reversing is not always there to pick you up; it can also run you over. After the premarket recovered half the drop, the original poster wrote that Monday would have to take off. The same day, someone reported SanDisk down 22% with ¥100 million of net inflow.

```mermaid
xychart-beta
  title "Share of the majority side, among clear leans (%)"
  x-axis ["Bottom-fish, in-thread", "Bottom-fish, recount", "Flee thread, buy"]
  y-axis "Share %" 0 --> 100
  bar [70.2, 62.7, 86.5]
```

The first two bars are opposition. The third is the buy share. Same formula, and the majority switches sides when the question does.

## The AI counts

The labels are noisy. There are jokes, sarcasm, and follow-ups from the original poster.

### The bottom-fish thread (1259867)

| Cut | Lean enter | Lean wait/no | Opposition among clear |
|-----|------------|--------------|------------------------|
| In-thread AI (~first 106) | 25 | 59 | **70.2%** (59÷84) |
| Our recount (182 replies, clear subset) | 28 | 47 | **62.7%** (47÷75) |

Opposition is above 50% either way.

### The flee thread (1254880)

| Lean buy / don’t flee | Lean flee / don’t add | Buy share among clear |
|-----------------------|-----------------------|------------------------|
| 32 | 5 | **86.5%** |

Flip the same formula. A **stampede to buy** should lower your confidence in "add leverage today." It should also warn you against panic-selling into the peak of the narrative. Bind the law to a **specific decision**, not to the word "up."

![Opposition-ratio table](../../assets/inline-v2ex-invest-inverse-law-03.jpg)

## The math shell

Among the comments you can label:

\[
r = \frac{N_{\text{against}}}{N_{\text{for}} + N_{\text{against}}}
\]

The claim is that, on V2EX investing threads, \(r\) correlates with the direction that later looks like the one you should have taken.

It is useful only as a **proxy for crowding**. Small samples, the polarity of the question, and hindsight all eat the part that says "always holds." The useful question is this. Am I trading cash flows, or the temperature of the comments?

## The human-nature core

![Salary skill is not investing skill](../../assets/inline-v2ex-invest-inverse-law-04.jpg)

1. **An illusion about where the income comes from.** Scarcity in coding is not scarcity in pricing risk.
2. **Engineering that reaches past its lane.** Charts treated as dashboards, and too much confidence about the tails.
3. **Identity that ping-pongs.** A bear philosopher on A-shares, and a buyer of dips in US names.
4. **Contrarian as a costume.** "I fade them" is often just another crowded trade.

Treat "mostly leeks here" as a safer starting assumption than "this is a lounge for smart money."

## How to use it

| Scene | Use the signal to… | Don’t use it to… |
|-------|--------------------|------------------|
| High opposition on "buy the dip?" | Stress-test a regular purchase, or a small size | License a full-portfolio all-in |
| High buy chorus on "should I flee?" | Check the leverage, and whether you are afraid of missing out | Force a panic exit to flat |
| Any landslide | Write the constraints: cash, horizon, and whether you can sleep | Outsource the thinking to a tally |

One line: **the inverse law is a thermometer, not a steering wheel.**

## Related posts

- [[v2ex-lying-flat-meta-or-hometown|V2EX on lying flat]]
- [[ai-economy-jobs-demand|Will AI shrink total jobs?]]
- [[codex-reset-game-theory|Codex quota resets and game theory]]
