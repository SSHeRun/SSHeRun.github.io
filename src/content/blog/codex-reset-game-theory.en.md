---
title: 'Do Codex quota resets cost you? A game-theory ledger'
description: '195 replies argue whether a Codex quota reset is a gift. If the refill date stays, it is. If the window restarts, paced users fund the ones who burn fast.'
pubDate: '2026-09-30'
heroImage: '../../assets/cover-codex-reset-game-theory-en.jpg'
tags: ['产品', 'LLM']
lang: en
translationKey: 'codex-reset-game-theory'
---

> Source: [I really can't understand the idea that resetting the cycle makes you lose](https://www.v2ex.com/t/1245140) (V2EX, 195 replies, 13.7k views)

Tibo, who leads OpenAI Codex, keeps resetting everyone's usage limits. An outage gets a compensation reset. A new model gets a celebration reset. Free stuff should draw no complaints. Instead, one thread on V2EX ran to 195 replies.

The original poster's view was blunt. A reset only lets you resume early. At worst, it changes nothing. How could you lose? His analogy was a set meal. The owner swaps in a fresh one at any moment. Where is the loss?

The replies pushed back almost all the way. The fight came down to one detail. **After a Codex reset, the next automatic refill moves to seven days later.**

**A reset that keeps your refill date is a pure gift. A reset that restarts the window is a transfer.** A break-even line, and a payoff matrix, make the case.

## Do the math first: a break-even line

A weekly limit really caps your average rate of use. That is the weekly quota divided by 7 days. Inside the window you can go light and then heavy, or heavy and then light, as long as the week adds up.

Reply #189 put it most clearly.

If you burned **faster than a steady pace** before the reset, you owed a slowdown. The reset wipes that debt. **You gain.**

If you burned **slower than a steady pace**, and you were planning to spend later, the reset wipes what you saved and pushes the next refill back. **You lose.**

![Break-even line: above or below steady pace at reset](../../assets/inline-codex-reset-game-theory-02-en.jpg)

A rule of thumb, from #15 and #144. **If usage at the reset is below days elapsed, times the weekly quota, divided by 7, you lose.**

How much? Take a concrete case, from #95. The window starts on day 0. You have used only 10% by day 6, and then a job that needs 80% lands.

![90% left at reset: how much can you use over the next 7 days](../../assets/inline-codex-reset-game-theory-01-en.jpg)

Without a reset, days 6 through 13 give you the remaining 90%, plus a fresh 100% on day 7. With the reset, that stretch gives you 100%. **The loss equals exactly what you had left at the moment of the reset.**

## Who actually loses

The damaged cases in the thread are not nitpicking.

| Case | What happens |
|------|-----------|
| Saving for a late burst (#95, #121) | You go light early to sprint at the end; the savings are wiped |
| Expiring, not renewing (#102, #111) | 40% left, you could use 140%; after reset, 100% |
| Work straddling the window boundary (#77, #116, #167) | A weekend release could draw on two windows; now one |
| Across a monthly subscription (#69, #53) | Four refills become three; one user's simulator shows late-window users can lose up to 25% of a month |
| Just used a reset card (#48, #76) | You restarted your own window, then a global reset hit — card wasted |

The original poster's side has a point too, in #24. Over a long stretch, resets create more windows, so the total supply goes up.

**Both sides are right, against different baselines.** The original poster counts a month's total supply. The critics count what they actually have on the days they need it. When the demand cannot be put off, which is #75, the latter is the real cost.

## Through game theory: it looks like a gift, and it is a mechanism

### The players and what they get

Split users by how they pace themselves. People who load the front. People who stay steady. People who load the back. People who are about to expire and will not renew. The platform has at least five policies to choose from.

![Payoff matrix: five reset policies, who gains and who loses](../../assets/inline-codex-reset-game-theory-03-en.jpg)

Line them up and the contrast is plain.

Claude's approach refills the quota and keeps the refill date. Everyone gains. It costs the platform the most. That is a real gift.

Codex's approach resets the quota and restarts the window. People who load the front gain. People who load the back, and people who are expiring, lose. It costs the platform much less, because **the people who lose are funding the people who gain.**

Reply #53 put it accurately. This is not a case of a small favor turning into a grudge. You gave my rice to someone else, and I am supposed to thank the person who took it.

### The equilibrium: pacing gets punished

When future supply is uncertain, the rational move is to keep a buffer. Economists call that **precautionary saving**.

A Codex reset wipes exactly that buffer. So the best response changes.

1. The expected value of saving goes down. **Using it up early becomes the dominant strategy.**
2. Everyone shifts use forward, and hits the cap sooner.
3. People who hit the cap are more likely to upgrade to a more expensive plan. That is #171.

The platform does not need to persuade anyone to use more. It only needs to make pacing costly. And it can time the reset for when the servers are idle, which is #14. Load can be steered toward the hours it wants.

That is mechanism design. **Do not change the price. Change the rules, and let users walk themselves onto the equilibrium you want.**

### Why there is no switch to sit this one out

Some people proposed a switch. If you think the reset hurts you, you can opt out. That is #126 and #169. People who sided with the original poster liked it. Opt out, and stop complaining.

Reply #170 cut through it. **OpenAI will not do this.** With a switch, everyone chooses what suits them. People who load the front turn it on. People who load the back turn it off. Nobody loses. The cross-subsidy the platform relies on disappears.

This is adverse selection, the same shape as in insurance. Let people choose, and the pool that was mixed together comes apart. A reset card works the same way. It hands the user the **option** of when to reset. An option has value. The platform will not give that away for nothing.

### A game that repeats: the voices are lopsided, and trust erodes

This game is played again and again. Two things are uneven.

**Information is uneven.** The platform sees everyone's rate of use, and can pick the moment that suits it. Users cannot even measure the true size of their own quota. That is #29.

**Voice is uneven.** The people who gain cheer loudly. The people who lose stay quiet, or get mocked as people obsessed with getting a bargain. That is #151. What the platform hears is always the rosier crowd.

What makes it harder is that the same stretch also brought smaller quotas and swings in model quality. That is #25, #40, and #43. Those sit on top of resets that arrive at random. Users cannot separate the effect of each one. They are left with one feeling. **This plan cannot be predicted.**

Reply #186 said it well. Users buy a plan for a predictable quota and a predictable window, at a fixed price. They are not paying to enter a draw on when the next reset lands.

## The fight over metaphors: a good one keeps the anchor

The set-meal analogy took the most heat, because it leaves out the key fact. **The refill date moves.** The thread offered closer ones.

An electricity card, from #51. The landlord loads 100 kWh every Monday. You plan to run the dryer on the weekend. On Friday he fills the card by force, and announces that the next top-up is now next Friday.

Water in the desert, from #80. One bucket lasts seven days. You ration for six days so you can bathe on the seventh. On the sixth night the bucket is filled again. The next fill is another seven days out.

Tomorrow's dinner, from #100. Halfway through dinner, the owner takes the plate and brings a new one. That new one is tomorrow's.

All three keep the anchor in time. Others warned, in #49 and #73. **A metaphor is for explaining. It is not for proving.** Define what "loss" is measured against, and then do the math.

## For people who build products

1. **Do not move a user's anchor when you compensate them or give them a perk.** The refill date, the billing date, the expiry date. Once the anchor moves, what you handed out has become a transfer.
2. **If you need to control cost, say so.** Cutting the quota by way of a random reset gets paid back as lost trust.
3. **The same action can pay off in opposite directions for different users.** Split them by how they pace their use before you judge a policy. Do not go by the average, and do not go by the loudest group.
4. **Being predictable is part of the product.**

## For users

Under these rules, the rational response is this. **Use it early. Save little.** Do not plan a large job across the edge of the window. If you are about to expire and you are not renewing, use what is left now.

In the end, what the original poster could not understand was not the arithmetic. It was that **different people stand in different places under the same rule.** A rule that is a gift to you can be a cost to someone else.

## Related posts

- [[software-not-valuable-ai-era|Is Software Worthless Now? Even Custom Work Commoditizes]]
- [[ai-fatigue-truth-10x-workload|AI didn't 10x your output. It 10x'd the work.]]
- [[v2er-ai-math-failure-metaphors|Failure’s Worth, Through V2er Metaphors: Waterfall, Helicopter, Map]]
