---
title: 'Taste at Speed: when building is cheap, PM skill changes'
description: "Anthropic's Boris Cherny ships 20–30 PRs a day, all written by Claude. When building isn't the bottleneck, the PM job is to evaluate fast and kill most of it."
pubDate: '2026-03-20'
heroImage: '../../assets/cover-taste-at-speed-pm-skill-en.jpg'
tags: ['产品', 'Claude Code', '效率']
lang: en
translationKey: 'taste-at-speed-pm-skill'
---

Boris Cherny's first PR (pull request) at Anthropic was rejected—not because the code was bad, but because he had written it by hand. His onboarding buddy told him to try Clyde, the predecessor to Claude Code. He spent half a day learning the tool, and the AI then produced a usable PR in one shot.

That was September 2024. By December, Opus 4.5 was writing 100% of his code, and he uninstalled his IDE. Today he lands 20–30 PRs a day while running five Claude instances in parallel. His team built Cowork into a complete product in roughly ten days, testing hundreds of versions during prototyping with no PRD (product requirements document) and no Figma.

![A pile of prototypes being filtered out](../../assets/inline-taste-at-speed-pm-skill-01.jpg)

## The printing-press analogy

Boris uses a historical comparison to frame the shift: in the 1400s, literacy in Europe sat under 1%, and kings hired scribes to copy texts. After the printing press arrived, printing costs fell 100× while output grew 10,000×. Scribes vanished, and a new profession—the writer—emerged.

In his analogy, software engineers are today's scribes, PMs (product managers) are the kings who hire them, and AI coding is the printing press. As the cost of building drops toward zero, the bottleneck shifts from "can we build it?" to "should we ship it?"

PRDs existed because building used to be expensive and required sign-off before committing engineering time. When a working prototype takes 45 minutes instead of six weeks, nobody needs a document to authorize exploration. Teams need someone who can look at running software and say, "This one stays; that one goes."

## What Taste at Speed is

Taste at Speed—taste multiplied by speed—is the ability to evaluate running software rapidly, cut most of what gets built, and ship only the survivors.

**It acts as a filter rather than an accelerator, and an 80% kill rate is the point.** As Boris puts it: "Half my ideas are bad. You just have to try. Try something, put it in front of users, talk to them, learn, and maybe you find a good idea. Sometimes you don't." Without taste, speed just means building the wrong thing faster—a feature factory on steroids.

## The old loop and the new loop

The contrast shows up clearly in the delivery cadence. The traditional workflow runs in a straight line from an idea to a PRD, then through design, engineering, QA, and launch—taking eight to twelve weeks.

The AI-era workflow works as a tight loop: start with an idea, spin up five prototypes, evaluate them, kill four, write a spec for the survivor, and ship in one to two weeks. The spec did not disappear; it moved from step 2 to step 6. You figure out what is worth building first, and document it after.

## Compounding speed

Faster cycles quickly widen the skill gap. A PM who evaluates 15 prototypes a week sharpens judgment far faster than one who reviews a single spec a month. After six months, that gap in pattern-matching turns into a gap in taste, and eventually a career gap, compounding every week. People who start building that muscle now earn a steep head start.

![Judging a running prototype](../../assets/inline-taste-at-speed-pm-skill-02.jpg)

## Five lenses on a prototype

When looking at a running prototype, a PM needs five checks running in parallel:

- **Empathy:** does this solve a real user problem?
- **Simulation:** what breaks once this scales?
- **Strategy:** does this align with where we are heading?
- **Taste:** is this the best version among all options?
- **Creative execution:** can I picture a version that is 2× better?

AI tools will commoditize. Once everyone has roughly the same model capability, the only lasting edge is the human judgment applied on top of what the model produces.

## How Boris actually works

Day to day, Boris keeps five terminal tabs open, each holding a parallel checkout of the repository. Every task begins in Claude Code's plan mode, and he rotates across tabs; once the plan is solid, Opus 4.6 implements it in one shot almost every time. He even kicks off agents from his phone in the morning, so a third of the code is waiting by the time he sits down at his desk.

His view on plan mode itself is blunt: "Plan mode may have a limited lifespan. Maybe we won't need it in a month." Hearing that from the person who built the feature sounds bold, yet it fits his core rule—build for the model six months from now, not today's model. As he explains, "Every part of Claude Code has been written and rewritten. Nothing that exists today existed six months ago."

## Can you copy this?

Anthropic is undeniably a special case: the team consists almost entirely of senior full-stack engineers, Boris brings 15+ years of experience from Instagram, the product itself is the AI tool they use every day, and hiring density is extreme.

Still, the underlying habits travel well: a prototype-first evaluation loop, the discipline to test dozens or hundreds of versions, a culture of showing running software instead of writing long docs, and writing specs only after a winner survives.

Boris's forecast is stark: "By the end of the year, everyone is a PM and everyone writes code. The software-engineer title disappears and gets replaced by builder." The real question is not whether this workflow becomes standard, but when.

## References

- [Original](https://www.news.aakashg.com/p/taste-at-speed) (Product Growth, Aakash Gupta)
- [Boris Cherny interview](https://www.youtube.com/watch?v=PQU9o_5rHC4)

## Related posts

- [[coding-agents-reshape-epd|How coding agents reshape engineering, product, and design]]
- [[gstack-yc-ceo-factory|gstack: the Claude Code factory YC's CEO uses]]
- [[whatnot-cpo-regrets-pm-exists|Whatnot's CPO: "We regret that the PM function exists"]]
- [[software-engineering-splits-three|Software engineering is splitting into three layers]]
