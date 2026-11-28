---
title: 'Five design patterns for Agent Skills'
description: "Five Agent Skill patterns from Google Cloud: wrap a tool, generate from a template, review against a checklist, ask before you build, and gate each step."
pubDate: '2026-03-19'
heroImage: '../../assets/cover-agent-skills-five-design-patterns-en.jpg'
tags: ['Agent', 'Skills']
lang: en
translationKey: 'agent-skills-five-design-patterns'
---

Google Cloud Tech, in the "Advent of Agents Season 2" series, published something useful: five design patterns for Agent Skills.

The Agent Skills spec, at agentskills.io, defines the package. A `SKILL.md`, plus `references/`, `assets/`, and `scripts/`. The format is only a container. The real question is what goes inside.

The five patterns answer that.

![Five skill artifacts](../../assets/inline-agent-skills-five-design-patterns-01.jpg)

## What is an Agent Skill?

A common mix-up: a Tool and a Skill are not the same thing.

A Tool is a function: `readFile()`, `calculator()`, `gitCommit()`. It has no state, and it is deterministic. Tell it what to do, and it does that.

A Skill is a cognitive pattern. It includes judgment, memory, and the ability to correct itself. A Skill knows when to ask, when to stop, and when to read from a cache instead of computing the answer again.

## The five patterns

### 1. Tool Wrapper

This is the simplest pattern, and the one people use most.

Package the conventions of a library or a framework as knowledge the agent can pull on demand. The instructions say which rules to follow. `references/` holds the long documentation. There are no templates, and there are no scripts.

Google's ADK Core Skills, Vercel's React best practices, and Supabase's Postgres guide are this pattern.

Use it when you only need the agent to use a tool correctly.

### 2. Generator

Fill reusable templates in `assets/` to produce structured output. `references/` holds the rules for quality.

The structure stays the same. The content changes. A technical report, API documentation, a commit message: repetitive output with a fixed shape is a job for a Generator.

Use it when you need the agent to generate in a fixed format.

### 3. Reviewer

Evaluate the code against a checklist in `references/`, and group the findings by how severe they are.

The key split is this. "What to check" lives in the checklist file. "How to check" lives in the review protocol. Swap the checklist, and the same Skill produces a completely different review.

A real case: Giorgio Crivellari used an ADK governance Skill to move code quality from 29% to 99%.

Use it when you need the agent to score code, or content, against a standard.

### 4. Inversion

The Skill interviews you before it acts.

It asks structured questions through defined stages, and it sets a hard gate: "Do not start building until every stage is done."

This fixes a common failure. Agents rush, then generate a pile of output from assumptions instead of from real requirements. Inversion forces the questions to come first.

Use it on complex work that needs a complete brief.

### 5. Pipeline

The steps run in order, and each one has an explicit gate. "Do not enter step 3 until the user confirms."

This is the most complex pattern. It is also the only one that reliably stops an agent from skipping a verification step.

Use it on a flow with many steps, where each step has to be confirmed.

## Patterns combine

These five are not mutually exclusive. A Pipeline can contain a Reviewer step. A Generator can use Inversion to collect the inputs.

An arXiv paper found that production systems use about two patterns per Skill, on average.

## Three cognitive modes

Shuva Jyoti Kar, writing on the Google Cloud Community, maps Skills onto three cognitive modes. The scenes make the difference between a Skill and a Tool concrete.

### The Scout

The problem: a developer says "map the codebase." The agent runs `ls -R`. Five thousand paths flood the context. Hallucinations start.

The fix is progressive disclosure. Show the top-level directories first. Ask which one to go into. Explore one layer at a time. If a new layer looks like the last one, stop. You have hit the bottom.

The agent is no longer reading files. It is navigating.

### The Resilient Patcher

The problem: a config file has a syntax error. The tool crashes.

The fix: the Skill does not reject the bad input. It repairs it. Try strict JSON first. If that fails, a loose parser fixes the common mistakes, such as single quotes and trailing commas.

The user may never notice there was a problem. That is what capability means here.

### The Librarian

The problem: analyzing a 500MB CSV takes 30 seconds. The user asks a second question. The agent reads the file again.

The fix is a local cache. Check the hash of the file. If you have already analyzed it, read from the cache. Thirty seconds becomes zero.

The agent can answer "what do you already know?" That is long-term memory.

![Exploring a layered archive](../../assets/inline-agent-skills-five-design-patterns-02.jpg)

## A decision tree

- You only need to pass on knowledge or conventions. Use a Tool Wrapper.
- You need structured output. Use a Generator.
- You need to evaluate or review code. Use a Reviewer.
- You need to collect requirements before acting. Use Inversion.
- You need several steps, with a check at each one. Use a Pipeline.

## Why this matters

Agent Skills are becoming a standard that crosses platforms. The spec on agentskills.io has been adopted by 26 or more platforms, including Claude Code, OpenAI Codex, Gemini CLI, GitHub Copilot, and Cursor.

Google's official ADK Skills install with one line:

```bash
npx skills add google/adk-docs -y -g
```

When you upgrade an agent from a faster command line to a teammate that can think, design patterns are the layer in the middle. They say: do not write more code. Design better patterns, so the agent acts like a senior engineer. Look before you leap. Fix your own mistakes. Learn from experience.

## References

- [Google Cloud Tech post](https://x.com/GoogleCloudTech/status/2033953579824758855)
- [Cognitive patterns — Google Cloud Community](https://medium.com/google-cloud/beyond-tool-use-implementing-cognitive-patterns-with-google-antigravity-skills-c0eea90fa430)
- [Reddit discussion](https://www.reddit.com/r/agentdevelopmentkit/comments/1rqq414/5_design_patterns_for_structuring_agent_skills/)
- [Agent Skills spec](https://agentskills.io)
- [Code repo](https://github.com/shuvajyotikar13/agent-design-patterns)

## Related posts

- [[agent-skills-hub|Agent Skills Hub: finding and managing good Skills]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
- [[top-skill-yc-ceo-review|What a top Skill looks like: YC CEO's 600-line review prompt]]
- [[hello-world|An agent-friendly blog]]
