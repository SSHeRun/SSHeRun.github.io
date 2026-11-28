---
title: 'Why Code Search Makes Coding Agents So Expensive'
description: "Sonar's comparison: semantic navigation cut cost by about 5% to 36%. The harder question is whether green tests mean every site that needed a change was found."
pubDate: '2026-08-30'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-why-code-search-agents-expensive-en.jpg'
tags: ['Agent', '工程', '效率']
lang: en
translationKey: 'why-code-search-agents-expensive'
---

A coding agent is rarely told exactly which lines to change. You give it the task. It has to find the code: search for a name, open files, connect them, and search again. **A surprising share of the time and the tokens burns before a single line is written.**

In a Sonar guest post on Turing Post, a controlled comparison pins this down. Semantic code navigation cut cost by about **5% to 36%**. It also raises a harder question. Did the agent find every place that needed to change?

## Three ways text search fails

![Code graph and reference edges](../../assets/inline-why-code-search-agents-expensive-01.jpg)

`grep` matches characters. When the hits on a name roughly equal the real edit sites, that is enough. When the ratio breaks, three causes show up.

1. **A flood of noise.** The real sites sit next to hundreds of irrelevant hits on the same name. The agent can only open the matches one by one, and spend budget ruling them out.
2. **A structural link with no shared text.** An implementation of an interface, or a call that goes through something else. The search string never appears near the target.
3. **The same name, on the wrong symbol.** An overload, or a field hidden by a local variable. The text lines up. The identity does not.

The first and the third mostly make agents **slower and more expensive**. The second is different. Miss a file on a simple rename, and the build often breaks. Miss code that is linked only by a change in behavior, and **everything may still compile and pass the tests**. Nobody wrote a test for a connection they did not know about. The bug shows up later, somewhere that looks unrelated.

## Treat the repo as a graph

Build the code into a graph: classes, methods, fields, and interfaces, plus calls, implementations, inheritance, and references. Each one points at an exact file and an exact line. It is the same idea as Find All References and Go to Implementation in an IDE.

Sonar Vortex lets the agent ask these questions through the SonarQube CLI, or through an **MCP server**, and get exact locations instead of another name to search. The graph does not need a compiler or a language server to rebuild, so code that is broken mid-edit stays usable. Roughly a thousand files take seconds to build, and about a millisecond to update after a change. That local compute sits **outside the billed usage of the agent**. In the study it was added as an extra tool. It was not a swap for the search that was already there.

## What the numbers looked like

Six tasks, four languages. The ground truth was real open-source commits that had already been merged. The prompts came **without** file names or line numbers. Ten runs on each side. A strong model, at high effort. Only runs that pass the build and the tests count.

The drops in cost included these. A Java interface change, minus 36%. A related package rename, minus 20%. Python and C# cases, about minus 20%. TypeScript, minus 5%. A Java argument-order fix, minus 15% on the typical run.

When finding the code was not the bottleneck, because of a build and test loop, or because the volume of edits was huge, the cost stayed about the same either way. **Having the capability did not hurt.** The wins clustered where the same edit had to land on **every implementor** of a shared interface or a base class, and text search could not list those implementors cleanly.

![Agent discovery and cost variance](../../assets/inline-why-code-search-agents-expensive-02.jpg)

## Cheaper is not the only point

A structural graph enumerates **locations that are connected**, not matches in the text. That is closer to "every site was touched" than "the tests passed." Many teams have not measured this gap. In a refactor driven by an agent, how much was verified as complete, and how much was only assumed complete because nothing failed out loud?

The same root cause sits in three seats.

- The developer: the agent rereads files it has already seen.
- The engineering lead: the cost of similar tasks jumps, with no clear trail.
- The product: a late defect, with no obvious origin.

The open question is not only how fast a large refactor finishes. It is **how you would know, concretely, that the agent found everything.**

## Where the two approaches differ

```mermaid
graph TB
  subgraph Text search
    A1["grep the name"] --> A2["Hundreds of hits"]
    A2 --> A3["Open and read each one"]
    A3 --> A4["Rule out noise, try another term"]
    A4 --> A1
  end
  subgraph Structural query
    B1["Ask: who implements this interface"] --> B2["Exact files and lines"]
    B2 --> B3["Edit directly"]
  end
```

Every lap of the loop on the left costs tokens, and the loop ends only when the agent decides it has seen enough. The right side gets the boundary from one query. The money saved comes from fewer laps. The risk that drops comes from a boundary that is known, rather than guessed.

## Using this in your own team

Not every task needs this capability. Decide by the shape of the task.

| Task shape | Is text search enough? | Suggestion |
|------------|------------------------|------------|
| Change a uniquely named function | Yes | No extra tooling |
| Change an interface signature or base-class behavior | No. The implementers are scattered | Add find-implementations and find-references first |
| Rename a common word (`get`, `id`, `status`) | Extremely noisy | Query by the identity of the symbol |
| Cross-language or cross-service calls | Neither is enough | Rely on contracts and on integration tests |
| Generate a lot of new code | The bottleneck is the build and the tests | Harmless to add, but do not expect savings |

## How to know it found everything

The open question in the article turns into a few everyday habits.

1. **Ask for the list before the edit.** Have the agent list every implementation and every call site, and look at the list before it starts. The list becomes the criterion for acceptance.
2. **Reconcile after the edit.** Compare the list with the files in the diff. Any location left untouched needs a reason.
3. **Add one test for each implementation of a shared interface.** Green tests mislead, because nobody writes a test for a connection they do not know about. Writing the tests from the list turns the unknown into the known.
4. **Keep a ledger.** Track the tokens an agent spends, by the type of task. The types whose cost jumps around are usually the ones where finding the code is hardest.

## Takeaway

> Give the agent navigation at the level of "find references," not only `grep`. A green continuous-integration run is not the same as a complete change.

Source: [Turing Post — Why Code Search Makes Coding Agents So Expensive](https://www.turingpost.com/p/why-code-search-makes-coding-agents-so-expensive) (Sonar guest post)

## Related posts

- [[coding-agents-reshape-epd|How Coding Agents Reshape Engineering, Product, and Design]]
- [[lovable-future-saas-agent-capabilities|Lovable CTO: The Future of SaaS Is Apps That Agents Can Use]]
- [[warp-self-improving-agents|Warp Self-Improving Agents and the RSI Boundary]]
