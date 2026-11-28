---
title: 'The eternal complement: genius machines, boring work'
description: "Ideas and execution are complements. AI makes execution cheap and taste scarce first. Inside firms, people already got faster while the organization did not."
pubDate: '2026-10-15'
heroImage: '../../assets/cover-openai-eternal-complement-en.jpg'
tags: ['LLM', '组织']
lang: en
translationKey: 'openai-eternal-complement'
---

> Source: [The eternal complement](https://openai.com/index/the-eternal-complement/) by Hemanth Asirvatham and Elliott Mokski, OpenAI "Intelligence Age" platform, October 1, 2026. Authors' note: their views, not OpenAI's.

This is the first essay in the "next economy" series on OpenAI's new Intelligence Age platform. The title is poetic. The subtitle states the conclusion plainly. **Genius machines might prove their greatest value doing monotonous work.**

My first reaction was that it offers a framework. The framework ties together several notes already in my second brain. Why people got faster with AI, while companies did not. Why a "virtual company" made of many agents usually fails. Why most people still do not feel AI in daily life. The essay first, then those additions.

## What the essay says

### Progress keeps getting more expensive

It opens with telescopes. Galileo widened our sight with two lenses and a tube, and a few dozen hands. The James Webb Space Telescope cost ten billion dollars. It came from 300 organizations across 14 countries. Its 18 mirror segments are engineered to 50 nanometer precision.

> It didn't just take brighter minds to see farther. It took a larger bureaucracy.

![Progress keeps getting pricier: it takes a civilization](../../assets/inline-openai-eternal-complement-01-en.jpg)

The numbers come from Nick Bloom and coauthors' well-known paper, "Are Ideas Getting Harder to Find?". Sustaining Moore's law takes more than 18 times as many researchers as in the early 1970s. Since the 1930s, effective research effort rose 23-fold, while measured research productivity fell by a factor of 41.

The economy still advances. A much larger research enterprise offsets the falling yield per unit.

### Ideas and execution are complements

Economists call two inputs complements when more of one raises the value of the other. A better telescope makes a good question more valuable. A better question makes the telescope more valuable.

Some complements are physical. Accelerators, energy, machinery. Others are invisible. Laws, bureaucracy, funding, supply chains. The authors name the latter **institutional intelligence**, "the uncelebrated intelligence of execution."

The line I like most is this one.

> We sometimes imagine superintelligence as a billion Einsteins. But a civilization of a billion Einsteins still needs most of them to mine the quarries and manage the accounting.

### Scarcity moves

![Scarcity moves: execution → taste → execution](../../assets/inline-openai-eternal-complement-02-en.jpg)

The authors see three stages.

Before, execution was scarce. Most filmmakers never get two hundred million dollars to shoot their shot. Most game designers spend their careers building other people's visions. Institutions decide who gets to build.

Today, taste is scarce. AI writes code, searches unfamiliar literature, and turns a sketch into a prototype. One person can do what once took an organization. What is scarce is judgment. What is worth making. Which question is worth asking. Which of a thousand plausible directions to pursue.

Tomorrow, execution may be scarce again. Once AI proposes good ideas on its own, and the authors think math is already showing signs, ideas arrive faster than infrastructure can absorb them.

### Two civilizations

The key variable is this. **How far can thought travel before it must make fresh contact with reality.**

In a depth civilization, reasoning and existing evidence go a long way. Reality still has to be consulted, but the consultation is radically economical. Simulations rule out most options. Only a few decisive experiments remain. The authors compare it to a jigsaw puzzle. Easy at the start, easy at the end, hardest in the middle. Mendeleev predicting missing elements, and the Standard Model predicting the Higgs decades early, are both cases of the gaps telling you what belongs in them.

In a width civilization, intelligence makes each consultation with reality cheaper, and it also discovers many more reasons to consult reality. Biology and new drugs are the archetype. Simulation still cannot replace a large human trial. More candidates from the machine make empirical testing a bigger bottleneck.

The sharpest line in the width section is this.

> A superintelligence could design a century of experiments in an afternoon, then spend the century waiting for nature and machinery to follow through.

Hence the conclusion. On the width path, the distinctive strength of superintelligence might not be genius. It might be a willingness to be the bureaucracy. Almost all machine intelligence would be deployed not to do the brilliant work, but to do the boring work.

The authors stress that both are directions, not forecasts.

## Addition one: the bottleneck is already visible inside companies

The essay works at the scale of a civilization. Complements failing to keep up is already happening inside firms.

![The complement bottleneck is here: people got faster, firms didn't](../../assets/inline-openai-eternal-complement-03-en.jpg)

My second brain has a long piece from Founder Park. The title, roughly, is that ChatGPT made everyone a super-individual, and did not make your company a super-organization. Its numbers are these.

DX tracked 400 companies for 16 months. AI tool usage was up 65%. Code shipped was up less than 10%. An NBER survey of 6,000 executives found that over 80% saw no measurable effect on productivity. In the METR experiment, experienced developers using AI were 19% slower, while believing they were 20% faster.

The diagnosis is that individual output rose, while approvals, coordination, and quality control stayed the same. **The bottleneck moved from not producing enough, to not being able to absorb it.** The Muse team at Xiaohongshu reached the same conclusion. Coding is one link in the chain. Standards checks, alignment across roles, QA, and rework eat back the time that was saved.

In the essay's terms, institutional intelligence is the complement that lagged. The Founder Park piece also has the classic analogy. Factories installed electric motors in the 1890s. Output barely moved for 30 years, until the 1920s, when someone redesigned the production line around electricity. Genius designs the monument. Institutions lay the stone. It is the same story.

## Addition two: machines should be the bureaucracy, not imitate one

The essay ends by saying that machine minds must be bureaucrats too. That is easy to read as an instruction to let AI play each role in a company.

I think that reading is the trap. My notes include a piece on why a "virtual company" of many agents usually fails. The failure mode is naming the agents PM, architect, developer, and tester, then having them hand documents down the line the way departments do. The verdict in that piece is this.

> It solves a human bottleneck, not a model bottleneck.

Humans divide labor because attention is limited, expertise sits in silos, and switching is expensive. Copying that structure onto models adds a lossy handoff at every step.

The Muse answer looks much more like real institutional intelligence. Every role shares one context. Every turn runs a programmatic check. An action with a side effect pauses for confirmation, and it is logged. Task state is stored in a form that is structured and recoverable.

So my reading is this. **The institutional intelligence that AI provides should live in shared context, verification, audit, and rollback. It should not live in a copied department chart and a reporting line.** The value of a bureaucracy is getting a long chain of local actions right. It is not in having many offices.

## Addition three: taste is scarce now, and judgment bandwidth breaks first

The essay says taste is the scarce input today. Two notes make that concrete.

One is "Taste at Speed". Taste is a **filter function**, not an accelerator. The workflow it describes builds five prototypes for an idea, kills four, then writes the spec for the survivor. Anthropic tried hundreds of versions while prototyping Cowork. The 80% kill rate is the point. Without taste, speed just means doing the wrong thing faster.

The other note is from the Founder Park piece. A private equity firm got 10 deals last year and 50 this year. Each pitch deck had been polished by AI. Five times the noise. The same signal.

Together they show the prelude to the essay's claim that tomorrow may be starved of execution. **Once ideas multiply, judgment bandwidth breaks first.** Labs and factories come after that. Taste is not only picking well. It is also being willing to cut.

## Addition four: depth moves first, width moves slowly

![Depth vs width: how far thought travels before it must touch reality](../../assets/inline-openai-eternal-complement-04-en.jpg)

The two civilizations are speculation about the future. They are also a useful way to place the fields we have today. The chart above is my placement, based on my notes.

Math is what the essay calls the purest depth domain. When I wrote about OpenAI's text watermarking a few days ago, the technical report admitted that detection is markedly weaker on math. Each step of a derivation has essentially one correct form. There is no randomness of word choice to borrow. One correct answer per step is exactly why reasoning can travel so far on its own.

Software is different in a useful way. A test is a cheap simulation, so you can consult reality often, and you can do it fast. That may be why AI coding matured first.

Existing data is the next case. The essay notes that an archive recorded to answer one question may hold the answer to many others, without gathering a new photon. That is also why I keep a second brain. The material is already there. What is missing is time to understand it.

AI research itself sits on the other side. In "An Alien Mind", OpenAI's chief scientist says algorithmic progress tends to track access to compute. Follow that through, and **recursive self-improvement is itself a width process.** It waits on fabs, on power, and on data centers.

Chips make the wait concrete. From my notes on TSMC, Apple gave TSMC a whole generation of chips on the condition that TSMC commit nine billion dollars and 6,000 workers to new capacity. TSMC's new fabs consumed a third of Taiwan's new electricity.

New drugs are the essay's own example. More candidates means a longer queue for human trials.

The chart also explains what Nathan Lambert described in "When will average people feel AI's impact?". Knowledge work is approaching a change on the scale of electricity. Food, housing, and transport have barely moved. **Knowledge work leans depth. Daily life leans width. They run on two different clocks.**

## Addition five: where people fit

The last section of the essay gives three reasons that human curiosity still matters. Our duty to understand does not vanish because a machine is smarter. Even if we are worse at both kinds of intelligence, we may have a **comparative advantage** in frontier ideas. Variety has value in itself.

Two field examples from my notes fit.

In a V2EX thread on AI and jobs, someone put it simply. AI does AI's work. Humans do human work. Humans have work because they are cheaper than AI. That is comparative advantage, in a folk version.

In an interview with Chinese fan-translation crews, AI takes transcription, timing, and the first draft. People keep proofreading, the taste of typesetting, and the community. They do not fear AI, because the goal is to let people understand what they love. The goal is not to preserve each step of the job.

My own experience matches. Most of what my agent workspace does every day is exactly the boring work in the essay. Scheduled fetching. A check before publishing. Rolling back an upgrade that failed. What actually needs me is deciding what to write, what to cut, and what to trust.

## My reservations

The place of publication matters. One critique points out that the essay sits on the platform of a company that sells frontier intelligence. The story that intelligence and execution are complements, and that execution is the bottleneck, suits that business. The authors' disclaimer helps. Keep the setting in mind while you read.

The data is mostly solid. The 18 times, the 23-fold rise, and the factor of 41 in Bloom and coauthors match the paper. The figures on technicians, on equipment use, and on the cost of a fab are secondary citations.

The two civilizations cannot be falsified. The authors say so themselves. The claim that can most readily be tested is the humblest one. Once AI makes a prototype cheap, does the scarce skill shift toward judging what is worth building? My notes already hold plenty of evidence that it does.

Institutional intelligence is treated as a black box. The essay does not say where an institution actually gets stuck. The cases above suggest the choke points are coordination, the handoff of context, review, and the bandwidth of verification. Those are precisely the bureaucratic jobs AI can take on first, provided the process is redesigned around it.

## What to do with it

If you are working alone, train taste. Execution is cheap now. Make prototypes quickly, cut most of them, and keep what you learn from the cut.

If you are on a team, put AI into the boring parts of the organization. Review, alignment, verification, audit. Build a shared context before you add more agents.

When you choose a field, ask whether it is depth or width. A depth domain, such as software, math, or the analysis of data that already exists, moves fast, and so does the competition. A width domain, such as biology, hardware, or energy, moves slowly. The bottleneck is matter and organization. Selling the complement is the steadier business.

Do not look down on boring work. If the future leans width, that is where most of the value sits. Machines will do it. People will keep doing it too.

The essay closes on this. Our story to come, and the pace of its progress, depend on whether a great mind needs more of the world, or whether it does more with less. Inside today's companies, at least, the answer is already clear. Build the other half of the world first.

## Related posts

- [[ai-organization-redesign|AI made people faster. Why didn't the company get stronger?]]
- [[muse-fast-code-slow-delivery|Code Is Fast, Delivery Isn't: Muse and One Context]]
- [[forceful-systems-fly-off-multi-agent-illusion|Why "virtual company" multi-agent setups usually fail]]
- [[taste-at-speed-pm-skill|Taste at Speed: when building is cheap, PM skill changes]]
- [[when-average-people-feel-ai|When Average People Feel AI: Electricity for Knowledge Work, a Rounding Error Outside]]
- [[openai-alien-mind|An Alien Mind: Alignment Unsolved—Don’t Scale Flat-Out]]
- [[hanhua-groups-least-afraid-of-ai|Why fan-translation crews may fear AI the least]]
