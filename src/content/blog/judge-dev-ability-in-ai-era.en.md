---
title: 'When Everyone Uses AI, How Do You Judge a Developer?'
description: "A V2EX career thread: the same AI does not make skill equal. Interviews should weight direction, course-correction, architecture, and maintainable delivery."
pubDate: '2026-09-05'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-judge-dev-ability-in-ai-era-en.jpg'
tags: ['Agent', '职业', '思考']
lang: en
translationKey: 'judge-dev-ability-in-ai-era'
---

> Source: [When every programmer uses AI, how do we judge ability?](https://www.v2ex.com/t/1238034) (V2EX · Career)

## Core takeaway

Tools becoming common does **not** flatten skill. The same AI in different hands produces very different outcomes.

Move the evaluation from "can they type code" to four signals.

1. **Direction.** How they frame the work, and how they split it.
2. **Course-correction.** Can they pull the model back when it drifts.
3. **Architecture and domain judgment.** What to pick, what to refuse, and how to cover the edge cases.
4. **Maintainable delivery.** Not a pile of vibe-coded debt.

![AI collaboration desk metaphor](../../assets/inline-judge-dev-ability-in-ai-era-01.jpg)

## What the original poster asked

If everyone can use AI, do interviews still grill people on textbook questions? Does pedigree matter more? Do likable, articulate people sail through more easily?

Under those hiring questions sits a sharper one. **Once coding speed stops being the yardstick, what replaces it?**

## Community consensus: same weapons, different fights

The analogies in the thread keep coming back to the same point.

- A strong eye technique is still only as strong as the person using it.
- Everyone owning an AK does not make a battle a draw.
- The same car, with a different driver, is a different drive.
- Calculators did not retire the fundamentals of math. Coding oriented around Google, becoming coding oriented around AI, follows the same logic.

A line you can carry out of the thread: **without a human setting the direction, AI digs deeper into the wrong hole.**

One reported case: a strong engineer with a mid-tier model beat a rigid thinker with a top model. Expensive tokens do not patch weak judgment.

![Same tool, different outcomes](../../assets/inline-judge-dev-ability-in-ai-era-02.jpg)

## What rises, what falls

**Rising in weight:** understanding the task, depth in architecture and in the business, covering exceptions, communication, self-drive and speed of learning, and useful output per token.

**Falling, but not gone:** raw typing speed, and textbook trivia as the only filter. Weak vibing still shows up as systems that are hard to maintain and counter-intuitive to operate. That is a signal.

Interview practice splits. Some say keep the fundamentals, and expect even more ways to screen people. Some say keep about 80% and add a test of adapting to change. Some want a take-home of a real feature, delivered in days. Some say stop interviewing for the title "programmer" and interview for whatever role comes next. The cold water is this: many firms will still run algorithm puzzles and trivia next week.

The boss's lens is blunt. **Less story about your experience. More value that actually shipped.**

## Five checks for hiring or a self-audit

1. **Break down a fuzzy brief.** Look at direction and boundaries, not at how fast the keys move.
2. **Catch the drift.** Plant a bad path for the AI, and see whether they notice.
3. **Look at maintainability.** Ask about the cost of a handover, the failure modes, and rollback. Not only whether it runs.
4. **Ask why the design is this way.** Algorithms and systems are still fair game. Demand the rationale.
5. **Look for evidence of amplification.** Real results that AI scaled, not a line that says "I use Cursor."

## An interview task you can use as-is

Turn the five checks into a 45-minute hands-on session. Prepare a small repository of a few hundred lines, and a vague brief such as "add an export to the orders list." **Any AI tool is allowed.** The interviewer watches the process.

| Time | Stage | What the interviewer does |
|---|---|---|
| 0–10 min | Clarify | Answer only what is asked. See whether they ask about format, data volume, and permissions |
| 10–30 min | Build with AI | Plant a trap in the repo, say a paginated API with a hard cap, and see if they notice what the AI missed |
| 30–40 min | Explain trade-offs | Ask why this way, and what happens if the data grows 100× |
| 40–45 min | Handover | Have them write three lines for the next person who picks this up |

Score the session on these, not on how many lines they wrote.

| Dimension | Good signal | Bad signal |
|---|---|---|
| Direction | Asks about boundaries before building | Pastes the brief straight into the AI |
| Drift catch | Finds the planted trap and explains it | Accepts whatever the AI says |
| Design judgment | Can name the option they rejected | Can only describe what they did |
| Maintainable delivery | Has tests or a rollback idea, and the handover note is clear | The code runs, but nobody can follow it |

The task rewards people who are fluent with AI, but only when their judgment keeps up. That is the point about the same weapon and a different fighter.

## Three questions for yourself

- The last time the AI got something wrong, how did you find out: tests, reading the code, or an error in production?
- Can you explain which option you **rejected** in your last feature?
- If you handed this code to a new hire tomorrow, how many questions would they need to ask you?

If you can answer all three, AI is amplifying your judgment. If you cannot, it may only be amplifying your speed.

Job titles may change. Judgment and the quality of delivery will not. Before worrying about how other people get scored, ask which side of these five checks you sit on.

## Related posts

- [[ai-era-programmer-survival-guide|AI-era programmer survival guide]] (addendum: ordinary people + Agents vs programmers)
- [[ai-economy-jobs-demand|AI economy and human jobs]]
- [[programmer-35-crisis-and-self-rescue|35+ programmer crisis]]
