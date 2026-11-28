---
title: "Nvidia's Risky Business: AI Funding Enters the Danger Zone"
description: "From 1873 railroad bonds to hyperscaler debt, Google equity, and Nvidia's $500B platform. Each funding layer is riskier than the last."
pubDate: '2026-08-26'
heroImage: '../../assets/cover-nvidia-risky-business-ai-funding-en.jpg'
tags: ['创业', 'LLM']
lang: en
translationKey: 'nvidia-risky-business-ai-funding'
---
Where is the money for AI infrastructure coming from? Over the past year, the answer slid from free cash flow to debt, then to equity, and now to pension funds and insurance floats.

[Ben Thompson's latest post on Stratechery](https://stratechery.com/2026/nvidias-risky-business/) uses **railroad bonds from the 1870s** as a mirror for the **Risky Business** that Nvidia, Google, and the hyperscalers are playing today. Satya Nadella naming Ahamed's _1873_ on Microsoft's earnings call was not small talk. When capital expenditure, scaled to the size of the economy, hits roughly **$600B a year**, the funding structure itself becomes the risk.

## 1873: how retail bonds triggered a panic

![AI infrastructure capital stack](../../assets/inline-nvidia-risky-business-ai-funding-01.jpg)

In 1864, Congress chartered the Northern Pacific Railway, trading 40 million acres along the proposed line for the construction. Six years of failed financing ended when Jay Cooke took the underwriting. The deal was a **12% commission on the bonds**, plus $200 of Northern Pacific stock for every $1,000 in bonds sold.

Institutions refused, so Cooke went retail: 1,500 salespeople, 1,300 newspapers, and a patriotic story. It was the same playbook he had used to sell war bonds. When credit tightened globally in September 1873, Jay Cooke & Company failed. That triggered the **Panic of 1873**: railroad bankruptcies, a depression that lasted years, and deflation that lasted decades. The line was eventually finished, through repeated bankruptcies, then merged into BNSF. Berkshire Hathaway bought the parent in 2009.

The conversion in Ahamed's _1873_ is stark. About $500M a year flowed into U.S. railway bonds in the early 1870s. Scaled to the size of the economy, that is roughly **$600B in 2026**. That is about what the major technology companies are projected to invest in AI this year.

![Google infra and equity raise](../../assets/inline-nvidia-risky-business-ai-funding-03.jpg)

## The funding ladder: each step is riskier

A year ago, you could still argue that Big Tech's spending on AI was not funded by debt. Not now.

| Layer | Status |
|-------|--------|
| **Free cash flow** | Microsoft reported **$19.6B** of free cash flow last quarter. It is still the outlier hyperscaler that is not leaning on debt |
| **Investment-grade debt** | Oracle, Meta, Alphabet, and Amazon issued **$108B** in 2025, and **$194B** already in 2026 through July. 86% of the new bonds trade above the yield at issuance |
| **Equity** | Google announced **$85B** of equity in June 2026, including **$10B** from Berkshire Hathaway |
| **Long-run safe assets** | Nvidia is partnering with six asset managers, targeting **$500B+** of third-party capital for AI infrastructure |

Spending all of your free cash flow is one thing. Tapping the bond market is another. Bringing equity and pension money in is a **new and nerve-wracking thing**.

![CUDA moat under pressure](../../assets/inline-nvidia-risky-business-ai-funding-04.jpg)

## Google: losing the frontier, winning the infrastructure?

SemiAnalysis was blunt: **Gemini is Cooked, but GCP is Cooking**. DeepMind's CEO, Demis Hassabis, moved to chairman. Core researchers, including Jeff Dean, left. SemiAnalysis argues that DeepMind is **no longer a frontier lab**.

Internally, **Thomas Kurian's GCP won the fight over compute**. Gemini and GCP no longer fight for the same TPUs. Growth in cloud revenue should accelerate.

Thompson had argued earlier that Hassabis bet on **world models**, rather than on text and code alone. That may be why Gemini's coding, especially over long context, trails Anthropic and OpenAI. Google had a chatbot a year before ChatGPT, and did not ship it, for fear of disrupting search. Bureaucracy and strategic timidity run deeper than talent.

**On infrastructure, Google is still aggressive.**

- Kurian positions GCP as a **platform player**. Rent TPUs to OpenAI, Anthropic, and others, and monetize the full stack.
- TPUs may be **cheaper than Nvidia GPUs**. Anthropic is buying TPUs for its own data centers, turning a marginal cost of compute into a capital cost.
- Google shares capacity, and even issues equity. Thompson's analogy is Berkshire: the profits of See's Candies, set against BNSF Railway, which is heavy on capital and high on profit. The target is **absolute profit**, not margin.

## Nvidia: a $500B platform, and a 25% residual backstop

![Debt and equity funding chain](../../assets/inline-nvidia-risky-business-ai-funding-02.jpg)

Jensen Huang announced partnerships with Apollo, BlackRock, Blackstone, Brookfield, Goldman Sachs, and KKR. The aim is to mobilize **$500B+** of third-party capital through financing platforms that can be repeated.

The narrative is this. **Compute from an Nvidia AI Factory is becoming an asset class you can invest in.** It produces revenue, it serves a broad market, performance improves as CUDA iterates, and it can be redeployed.

Many AI companies, enterprises, and clouds have demand for compute, but they cannot get financing at the scale or the cost they need in order to build quickly. The new platforms are aimed at exactly that gap.

**Set next to Google's equity, the structure is sharply different.**

- Equity dilutes the shareholder's upside without adding risk to the company.
- Nvidia's structure **keeps the margin** by shifting the risk onto new pools of capital.
- **The cost:** Nvidia backstops projects with up to **25% of residual value**. That signals the market trusts the "investable asset" pitch less than Huang does. It is, in effect, a **hidden price cut**.
- If capital is the constraint, builders may choose **TPUs or Trainium chips that are cheaper upfront**, rather than Nvidia chips that are more efficient per token.

## The CUDA moat: more pressure than in 2024

Thompson wrote in 2024 that, before ChatGPT, CUDA's software moat was clear and the use cases were murky. Now the use cases are obvious, but they live **above** CUDA, at the model layer. The pressure to leave Nvidia, and the possibility of doing it, rose together.

In 2026 it is worse. Anthropic has not depended on CUDA for years. OpenAI is moving away from it for inference. If the frontier labs keep pulling ahead, Nvidia's margins get squeezed. The residual backstop is already a tell. Huang's **letter in defense of open models**, sent before the financing platform, is consistent with that logic.

## The danger zone: AI must pay before it is too late

Thompson's close is direct.

- If AI revenue truly explodes, debt markets reopen, and infrastructure goes back to being funded by free cash flow. Nvidia's guarantees may cost nothing.
- **Right now is the danger zone.** The hyperscalers are burning through the debt market. Google is tapping equity. Nvidia is bringing insurance and pensions to GPU factories.
- Cooke's innovation in retail bonds **spread the pain** when it blew up.
- Free cash flow, then debt, then equity, then long-run capital that is seeking safety: **each layer is riskier**.
- **AI must deliver real revenue before it is too late.**

For people building products, this is not gossip about a chip stock. A hyperscaler buildout does not instantly fund the application layer. The structure of compute cost, building your own TPUs versus renting Nvidia, is reshaping what labs choose. When pensions start buying GPUs, **the debt layer was not enough**. That is risk being priced at the macro level.

---

**Source:** [Nvidia's Risky Business — Stratechery](https://stratechery.com/2026/nvidias-risky-business/)
**Related:** [The Google Capital Company](https://stratechery.com/2026/the-google-capital-company/) · [Nvidia Waves and Moats](https://stratechery.com/2024/nvidia-waves-and-moats/)

## Related posts

- [[youmind-nonconsensus-startup-choices|Notes on YouMind's non-consensus startup choices]]
- [[first-principles-startup-review|First-principles review of a startup plan]]
- [[gpt-56-saul-agent-startup-experiment|GPT-5.6 as a startup boss experiment]]
- [[programmer-35-crisis-and-self-rescue|The 35-year-old programmer crisis]]
