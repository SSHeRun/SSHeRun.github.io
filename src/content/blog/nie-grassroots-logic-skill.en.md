---
title: 'Book to Agent Skill: Nie’s Grassroots China Logic Toolbox'
description: "nie-grassroots-logic turns Nie Huihua's book into a Cursor and Codex skill. No full text: frameworks for local news and personal choices."
pubDate: '2026-08-26'
heroImage: '../../assets/cover-nie-grassroots-logic-skill-en.jpg'
tags: ['Agent', 'Skills']
lang: en
translationKey: 'nie-grassroots-logic-skill'
---

Someone distilled Nie Huihua's book, **The Operating Logic of Grassroots China**, into an **Agent Skill**.

This is not a PDF dumped into the context window. Recurring frameworks from county, township, and village governance are turned into a toolbox you can call again. Those frameworks are line-and-block relations, a measure of how much power a post carries, dual equilibrium, the "three mountains," the land-finance loop, and the four quadrants of government and enterprise. Cursor, Claude Code, Codex, and Grok can all call it.

[Appinn's write-up](https://www.appinn.com/nie-grassroots-logic/) is by 青小蛙, and 蚁工厂 recommended it. The repo is [ayi-ai/nie-grassroots-logic](https://github.com/ayi-ai/nie-grassroots-logic). It is already past 500 stars on GitHub.

## The book

![Grassroots governance framework](../../assets/inline-nie-grassroots-logic-skill-01.jpg)

The book is on sale. The ISBN is 9787208197473, and the price is about 69 yuan. The author is Nie Huihua. The Douban rating is around **7.7**, which is respectable in a period when few people finish books.

The skill **does not include the full text**. It ships a language for analysis, for explaining what happened and for making a choice.

![How Skills bound the analysis](../../assets/inline-nie-grassroots-logic-skill-03.jpg)

## What the skill does

There are two main uses.

1. **Take apart a news story and the power structure around it.** Why does a poor county still chase investment and sell land? Between a county party secretary and a provincial deputy director, who is actually more wary of whom?
2. **Make a personal decision.** Schooling, the civil-service path, investment, retirement, starting a company, housing, and a child's school district all fit. The more specific the question, the more useful the answer.

| Common confusion | How the skill helps |
|------------------|-------------------|
| The county is poor, yet it still pushes investment and land sales | Split the motive with the three mountains, the land-finance loop, and the hierarchy |
| A county party secretary has a lot of power, yet fears a provincial deputy | Use line-and-block relations, plus resources allocated by rank, to draw the boundary |
| How is a township different from a ministry department? Is a street office worth it? | Compare paths with the three factors of power-weight and the city's tier |
| The county was merged into a district. What happens to housing, schools, and staffing? | One page, split into three scenes: officials, enterprises, and households |
| Subsidies and park projects: how do you negotiate without stepping on a mine? | Use the government-enterprise quadrants, incomplete contracts, and the path for pushing a project |
| Accountability is strict. Can the grassroots still try something new? | Use the red, yellow, and green boundaries of fault tolerance |

## Example: a county merged into a district

![County-level policy decisions](../../assets/inline-nie-grassroots-logic-skill-02.jpg)

青小蛙 handed the skill to Codex for a scenario. The output reads like a toolbox. There is no pep talk, only mechanisms:

1. **School districts.** An administrative change is not the same as instant access to seats in the core city.
2. **Staffing.** Institutions get reorganized. An individual does not automatically move up a grade.

Then it asks which county, when the change was approved, and whether you care about housing, a child's school, or the civil service. With that, it can check a local version and judge the scenario.

Students, parents, job seekers, founders, people buying or investing in housing, and anyone who is simply curious: **all of these are fair questions, and specificity wins.**

## Why a skill beats an unbounded chat

A generic AI chat drifts, reaches for a template, and invents an institutional story that sounds right.

The skill's value is that it **bounds the problem**. You ask in the book's vocabulary of governance, and the model is steered to reason inside the same frame. A bounded conversation is closer to analysis you can reuse. An unbounded one is closer to a one-off hot take.

This is not "watch the movie in five minutes." It is **turning a book into a tool you can call**. Whether you still need the book depends on whether you want a judgment or the full argument. The framework travels. Edge cases and counterexamples often stay in print.

## Install

Clone the repo into your agent skills folder, for example:

- `~/.cursor/skills/nie-grassroots-logic`
- `~/.codex/skills/nie-grassroots-logic`

Then call it the way you call any other skill. The project is open source and does not include the book. Buy a legitimate copy if you want the depth.

---

**For people building their own agent workflow:** "monograph to skill" is a pattern worth copying. Pull **judgment frameworks you can reuse** out of a long text, instead of pasting chunks of a PDF every session. That spends fewer tokens, and the output is steadier.

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
- [[top-skill-yc-ceo-review|What a top Skill looks like]]
- [[ai-multi-advisor-decision-system|A multi-advisor decision system]]
