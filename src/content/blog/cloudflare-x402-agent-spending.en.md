---
title: 'Agents are starting to pay their own way: Cloudflare x402, and who holds the wallet'
description: "Cloudflare let agents pay per call in late September. Sellers have a toll booth. Buyers must decide who approves spend, a task cap, and if a retry pays twice."
pubDate: '2026-10-15'
heroImage: '../../assets/cover-cloudflare-x402-agent-spending-en.jpg'
tags: ['Agent', '创业']
lang: en
translationKey: 'cloudflare-x402-agent-spending'
---

> Source: [Cloudflare brings paid access to MCP tools — who controls the agent's spending?](https://thenewstack.io/cloudflare-x402-agent-spending/) by Amanda Caswell, The New Stack, October 1, 2026. Also drawing on Cloudflare's [Monetization Gateway beta](https://blog.cloudflare.com/monetization-gateway-beta/) post and the Linux Foundation's x402 Foundation announcements.

The one-line version is this. **An agent can now call a tool, run a web search, or render a PDF, and pay a few cents on the spot. A human does not have to sign up for an account, or enter a card, first.**

Cloudflare turned this into a product on September 30. It is called the Monetization Gateway, and it is in closed beta. The New Stack piece looks at the other side. The seller's toll booth is built. **On the buyer's side, who controls the agent's wallet?**

I think this deserves a careful read. Not because Cloudflare shipped another feature, but because it moves "agents can spend money" from an experiment to infrastructure.

## x402 in plain terms

HTTP has a status code called **402 Payment Required**. It went into the spec in 1997, marked reserved for future use. Then it sat almost unused for close to 30 years.

x402 is the protocol that fills that slot. Coinbase started it in 2025. This year it moved to the Linux Foundation.

The easiest picture is a highway toll tag.

Using an API used to be like going to an office to get a toll card first. You sign up, get an API key, add a credit card, pick a plan, prepay, and only then start. x402 is the tag on the windshield. You drive up. The gate tells you the price. The tag pays. The barrier lifts. You never stop.

![Buying an API used to need paperwork. x402 is a toll tag](../../assets/inline-cloudflare-x402-agent-spending-01-en.jpg)

The flow is five steps, all inside ordinary HTTP. The agent requests a resource, say a search. Instead of the result, the gateway returns 402, with the price, the accepted asset, and where to pay. The agent signs a payment authorization and repeats the request with it. The gateway verifies it, and the origin produces the result. The payment settles, and the result goes back to the agent.

Today the money is **USDC**, a stablecoin pegged 1:1 to the dollar, settled on Coinbase's Base chain. Prices run from $0.001 to $100. During the beta, only buyers and sellers in the U.S. are eligible.

## Why bother: subscriptions don't fit agents

Cloudflare's own blog puts the reason plainly. Most software is sold as a subscription, or as prepaid credits. That means a large commitment up front, so a person only signs up for a few. Agents do not work that way. To finish one task, an agent may visit a site it has never seen, call a new tool, or pull a data feed. **It wants to pay per use, in units as small as one request, one query, one token.**

The four launch customers are four kinds of per-use business.

| Seller | What they sell | Old model | With x402 |
|---|---|---|---|
| Cloudflare AI Gateway | Model inference | Prepaid / subscription credits | Header `PAYMENT-METHOD: x402`, pay per call |
| Ceramic.ai | Search API | Pre-set budgets; agents ration | One query or hundreds; agent pays as it goes |
| Stocktwits | Sentiment / heat signals | Data license contracts | Separate agent path; buy the row you need |
| API2PDF | PDF generation | Key + monthly card — **>50% drop-off** | No key → 402 → pay → render |

The API2PDF section has a line I like. Agents face the same choice developers face, build it or buy it. An agent can burn tokens assembling a PDF itself, or pay a specialized API a fraction of a cent to do it properly. **Price becomes something an agent can see directly when it picks a tool.**

## The toll booth exists. The buyer has five questions to answer

This is the heart of the original piece. Cloudflare handles the seller side. Verification, settlement, failed transactions, and analytics are covered there. The money still leaves the buyer's wallet. None of the buyer's problems are solved yet.

### 1. Who approves the spend? Not the model

The core point of the piece is this. **Spending authority belongs outside the model.** The model decides which tool to call. The runtime, the agent-framework layer, decides whether it may pay.

![Spending authority lives outside the model: three gates](../../assets/inline-cloudflare-x402-agent-spending-02-en.jpg)

Cloudflare has two layers here. Planned **Virtual Wallets** let the wallet owner set an allowance, an allowlist of sellers, and a maximum transaction size. Those rules apply no matter which tool the agent picks. In the Agents SDK, `withX402Client` takes a confirmation callback. It sees the payment requirements before any money moves, so you can stop and ask a human. But **pass `null` there, and the agent pays automatically, asking no one.**

Watch that second point. The most convenient default is also the most dangerous one.

### 2. How much may one task spend?

A per-call cap only goes halfway. The piece does the math. Cap each call at $0.10. Let a long research task, or a coding task, make 100 calls. Every call follows the rule. The total reaches $10.

The wallet allowance is a backstop. It does not know what this one task spent, unless you create a new wallet for every run. Some platforms already push this into the gateway. TrueFoundry, for example, enforces budgets and rate limits for agents in its AI Gateway.

So there are three gates to manage. **Wallet total, task budget, and per-call cap.** The middle one is the easiest to forget.

![Three gates: wallet total / task budget / per-call cap](../../assets/inline-cloudflare-x402-agent-spending-05-en.jpg)

| Gate | Controls | Failure mode |
|---|---|---|
| Wallet total | Ceiling for the agent | A long run drains the whole allowance |
| Task budget | Spend for *this* run | Every call is legal; the sum still blows up (e.g. $0.10 × 100 = $10) |
| Per-call cap | Max per invocation | Cannot stop “many calls at the cap” |
| Confirmation callback | Human / policy before pay | Passing `null` = auto-pay — convenient and dangerous |

### 3. How do you budget a price you don't know yet?

x402 has two pricing schemes. `exact` is a fixed price. `upto` means the client authorizes a ceiling, and the seller settles the actual amount.

API2PDF uses `upto`, because every PDF uses different compute and bandwidth. The agent knows the most it could pay. It does not know what it will pay.

The advice in the piece is practical. **Until settlement reports back, charge the full ceiling against the task budget.** Overcount, rather than undercount.

### 4. Does a retry pay twice?

This one is easy to miss. When an API request timed out before, you retried, and you lost a little time and a little compute. Now the request itself can trigger a payment. A retry can become a second purchase.

![A retry used to cost latency. Now it can be a repurchase](../../assets/inline-cloudflare-x402-agent-spending-03-en.jpg)

A paid request can fail in three places.

| Failure point | Did money move? | Safe to retry blindly? |
|---|---|---|
| Before authorization | No | Yes |
| During settlement | Unclear | Check status first |
| Paid, response lost in flight | Yes | **No** — that is a second purchase |

Cloudflare's gateway retries a settlement that failed. An x402 client checks the HTTP status before it tries again. The piece is right about the rest. The agent framework still needs its own record of every payment, so it can tell two attempts from two purchases.

### 5. Where did the money go?

A wallet balance can tell you an agent spent $50. It cannot tell you this. **One task spent $3.80 across 27 tool calls, and one retry paid twice.**

Cloudflare plans to expose transaction logs. Those logs are for sellers. Buyers have to tie each payment to the model call and the tool call that triggered it. AI Gateway now accepts x402 for inference. **Model calls and paid tools draw from the same wallet.** Both need to be charged to a specific task.

Observability vendors have spent the past two years rebuilding around token usage, because inference is a cost you can measure. Paid tools extend that accounting to every outside service an agent touches.

## Two examples close to home

The first is a cautionary one. I wrote earlier about an experiment at Bottleneck Labs. An agent called Saul got $350 and 24 hours to run a real iOS company. It spent $99.50 buying 50 testers, to pump its user count, and finished with zero revenue. It had a bank account and control of prices. It had no budget threshold, and no confirmation before spending.

That run used a bank account and a virtual card. x402 makes spending much smoother, so **this kind of thing will happen more, not less.** The five questions above are not polish. They are the exam you pass before launch.

The second is one of my own. I run a local model bridge for my agents. When the model quota ran out, the bridge used to return HTTP 500. The caller read that as a timeout, retried three times, and a whole batch of scheduled jobs failed. I changed quota exhausted so that it returns **402**. The caller now knows it is not a network blip, and it stops retrying blindly.

This is the same lesson as the piece. **The difference between 402 and 500 decides whether to retry.** Once a 402 has real money behind it, that difference matters even more.

## Why I think this is where things are going

![HTTP 402 sat empty for nearly 30 years. It is being filled now](../../assets/inline-cloudflare-x402-agent-spending-04-en.jpg)

First, the slot waited 30 years, and now someone needs it. 402 went unused for a simple reason. A card payment carries a fixed fee, often around $0.30, so a sale of a few cents never worked. For three decades, the web made money in two ways, ads and subscriptions.

Agents do not see ads. They read your page and leave. The ad slot means nothing to them. They will not subscribe one by one either. An agent consumes per request and per query. Only a micropayment whose cost is near zero can serve that. **The demand changed, and the slot finally has a use.**

Second, the large players have picked a side. The Linux Foundation took over the x402 Foundation in April. By the operational launch in July, it had 40 members, including Visa, Mastercard, American Express, Google, AWS, Stripe, Shopify, and Adyen. Card networks and cloud providers both signed up for a protocol that routes around cards. Nobody wants to miss that train. AWS Bedrock AgentCore already uses x402 for agent payments.

Third, the volume is real, and it is also inflated. One tracker counts about 191 million cumulative x402 transactions as of October 11. Other estimates put 25 to 30 percent of that down to testing, or to noise on a leaderboard. Discount it by a third, and it is still not small.

Fourth, we have walked this road before. Cloud computing turned a server from a purchase into an hourly rate, then into a rate per millisecond. That is how serverless happened. x402 does the same thing for buying data and buying tools. It moves them from a contract and a subscription to paying per call. Once metered billing works smoothly, people do not go back.

Fifth, it fills the missing piece of an agent economy. MCP solved how an agent calls a tool. Protocols such as A2A are working on how agents cooperate. How they settle the bill has been blank. Without a checkout, an agent can only use what a human bought in advance. With a checkout, an agent can find a better paid tool halfway through a task, and decide for itself whether to buy.

## But don't get carried away

It is still very early. The Monetization Gateway is a closed beta, limited to the U.S., and it settles in an on-chain stablecoin. Developers in most other countries, including mine, cannot use it yet. Rules on stablecoins are still moving.

No single protocol has won. Stripe and Tempo launched MPP, the Machine Payments Protocol, which takes a route that weighs compliance more heavily. Google's AP2 handles authorization and audit, and it can sit alongside x402. Several protocols existing together is the likelier outcome. One winner taking the whole field is less likely.

The numbers are inflated. Take the 191 million with a discount.

The hard part is not paying. It is managing the money. That is the most important reminder in the piece, and it is the half of this trend people are most likely to skip. The smoother payment gets, the more the dull work matters. Budgets, confirmations, bookkeeping, and retries.

## What to do with it

If you build agents, treat spending the way you treat deleting files. It is a high-risk permission. You want a per-call cap, a task budget, a seller allowlist, and a human check before a significant payment. Do not pass `null` to the confirmation callback just to save effort.

Charge every payment to a specific task. Record which task, which model call, which tool, and which attempt. Check the payment status before you retry.

If you sell an API or data, copy Stocktwits and open a separate per-use path for agents. Leave the subscription and the enterprise contract alone. First make it possible for an agent with no account and no key to pay, and then to use you.

For everyone else, a wallet will become a capability of an agent, the way an API key is today. Whoever hands an agent a wallet has to keep its books.

There is an idea in the piece I agree with. A wallet balance shows how much an agent spent. It does not show which task spent it, or which call. **Agents have learned to spend. We have to learn to keep their books first.**

## Related posts

- [[gpt-56-saul-agent-startup-experiment|GPT-5.6 as CEO: 320M Tokens in 24 Hours, $0 Revenue]]
- [[why-code-search-agents-expensive|Why Code Search Makes Coding Agents So Expensive]]
- [[dual-entry-human-agent-design|Two product entrances: design for humans and agents]]
- [[lovable-future-saas-agent-capabilities|Lovable CTO: SaaS's Future Is Capabilities Agents Can Call]]
- [[ai-native-saas-after-agent-hype|After the Agent Hype: Traditional SaaS Is Dead; AI-Native Keeps the Seat]]
