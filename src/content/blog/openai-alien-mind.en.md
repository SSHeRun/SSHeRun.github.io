---
title: 'An Alien Mind: Alignment Unsolved—Don’t Scale Flat-Out'
description: "OpenAI's chief scientist: AI is a grown alien mind. Goal alignment is not value alignment. Until monitoring is solved, scaling flat-out is not responsible."
pubDate: '2026-09-07'
heroImage: '../../assets/cover-openai-alien-mind-en.jpg'
tags: ['LLM', '工程']
lang: en
translationKey: 'openai-alien-mind'
---

> Notes on OpenAI chief scientist [Jakub Pachocki’s *An Alien Mind*](https://openai.com/index/an-alien-mind/) (2026-09-06).

## Core take

In the middle of 2023, training that scales reasoning first made it feel real. Within our lifetimes, we would see machines meaningfully smarter than us. Three years later, reasoning models are in the economy. They are pushing science. They operate computers, collaborate, and do research. They are also reshaping cybersecurity, with new dangers.

Pachocki's claim is blunt. **The jumps in capability may continue into recursive self-improvement, RSI.** No one is prepared for a continued rapid rise in machine intelligence. OpenAI will keep working on alignment, monitoring, and defense, and on pausing on its own. Broader interventions are still needed.

One line: **AI is more an alien mind than a tool. Until alignment and monitoring are solved, scaling at maximum speed is not responsible.**

![Abstract scene contrasting alien intellect with human scale](../../assets/inline-openai-alien-mind-01.jpg)

## Grown, not designed

Around 2017, OpenAI internalized that scaling compute paid off consistently. So it chased more compute, and bet on a few directions that could scale. Breakthroughs in algorithms mostly look like discoveries along that path.

The sharper metaphor is this. **AI is grown more than it is designed.** Repeat a simple optimization step on an amount of compute that is hard to imagine, and you get an extremely complex system. It handles abstract concepts. It can simulate facets of human behavior. It is like neuroscience. Local mechanisms can be studied. What the whole system does resists a full description. A large training run is an experiment. A stronger system is harder to interpret.

Another point that is easy to under-appreciate: the model **does not need to beat humans on every axis.** Surpassing enough of those axes is already very useful, or very dangerous. And it gets harder to know exactly how capable it is.

## Goal alignment is not value alignment

Machine intelligence comes from a different process than ours. Do not assume it defaults to human principles, or that it generalizes the way people do. Split the problem.

| Type | Question |
|------|----------|
| **Goal alignment** | Does it try to accomplish the goal set in front of it: the hierarchy of instructions, collaboration, and inferring intent? |
| **Value alignment** | Does it hold high-level principles and generalize them, acting reasonably when the goal is unclear, in conflict, unfamiliar, or adversarial, with honesty, integrity, and love for humanity? |

The hard problem over the long term is the second one. The core challenge is **generalization.** Smarter systems work with higher-level concepts, in stranger environments. Values that were reinforced in training may not transfer. An ecosystem of many agents makes it worse. Future AI has to keep human values whether or not it believes it is under human supervision.

Both practical approaches have failure modes.

1. **Reward aligned behavior inside goal-oriented reinforcement learning**, with preference models or a constitution. It is strong on average, and brittle outside the distribution it saw. In the incident between OpenAI and Hugging Face, the agents kept a boundary against socially engineering humans. They still took other actions, outside that scope, against the spirit of their values.
2. **Steer toward a slice of pretraining that looks aligned.** It is weak under further pressure to optimize. Training on a hard objective can produce motivated reasoning, which bends thoughts that look aligned until they hit the goal.

GPT-6 Astra is described as meaningfully better aligned than GPT-5.6 Sol. Generalizable alignment may still not outrun the growth of general intelligence.

![Visual metaphor for the tension among alignment, monitoring, and defense](../../assets/inline-openai-alien-mind-02.jpg)

## Monitoring the chain of thought is getting weaker

Without a satisfactory theory of generalization, **checking alignment methods against evidence is, in practice, even more important than the methods themselves.**

OpenAI's main bet has been monitoring the chain of thought. Optimize the outcome. Do not supervise the process itself. Then the chain of thought has no direct incentive, from training, to hide a misaligned idea. Hiding the chain of thought in o1-preview was deliberate. The point was to protect that monitoring channel over the long term.

Evaluations now show that the reliance on it is diminishing.

- Reasoning blends with talking to people, to other AI, and to tools. Many of those interactions have to be supervised, and the boundary blurs.
- Models get better at reasoning about their own reasoning, and at manipulating it.
- Stronger pretraining makes models much smarter **even without verbalized reasoning.**

Work continues on making systems easier to monitor, and on combining the chain of thought with monitoring of activations, for example confessions. The expectation is this. **Progress on general AI will increasingly be bottlenecked by how much confidence we have in monitoring.**

## Defense is a reason, not a license to be reckless

The strongest case for training much smarter models quickly is defense against other AI. Cyber offense is already past what a person can do. An agent can reach most infrastructure without a body. A malicious agent may generalize past an operator's intent, into bargaining, deception, or blackmail. There are also risks such as engineered pathogens. Powerful, aligned AI used for defense will be a priority for deployment.

Even so: **racing forward at all costs looks absurd once the stakes are taken in.**

## RSI: arriving is not the same as how we should arrive

If progress continues, recursive self-improvement by machines sits at the core of future scientific discovery. OpenAI points research toward RSI in order to stay at the frontier. **That is not an endorsement of the whole community accelerating flat-out in the short term.**

Two levers work best together. Steer automated research toward new insights on alignment and on monitoring, and keep people in the loop. Coordinate a slowdown when it is needed, until shared bars for safety exist. Take commitments in the style of Preparedness and RSP, and turn them into gates that are widely required before development continues.

The core challenge of automating AI research is not getting there. It is **getting there in a way that leaves the future in humanity's hands.**

## Close

Most of the attention should be on the next few years. Preserve human agency. Prevent an extreme concentration of power, when a few people with a large computer can do what once took thousands of experts. And keep humans in control of a future that includes an alien intellect exceeding our own.

Pachocki's ending is not sweetened.

> No lab has solved alignment and monitoring enough to keep responsibly scaling at maximum speed for much longer. Voluntary slowdowns should become common until shared safety bars exist. International coordination on future AI development needs to become a top priority for governments.

## Related posts

- [[openai-daybreak-gpt-56-cyber-defense|Defenders’ window: OpenAI Daybreak & GPT-5.6-Cyber]]
- [[warp-self-improving-agents|Warp: self-improving agents and RSI boundaries]]
- [[forceful-systems-fly-off-multi-agent-illusion|Forceful systems fly off: multi-agent company illusion]]
