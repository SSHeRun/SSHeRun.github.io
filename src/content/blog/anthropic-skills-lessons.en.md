---
title: 'Lessons from hundreds of Skills inside Anthropic'
description: "Anthropic runs hundreds of Skills. Thariq's lesson: the useful ones are folders of scripts, assets, and data, not a single Markdown file."
pubDate: '2026-03-20'
heroImage: '../../assets/cover-anthropic-skills-lessons-en.jpg'
tags: ['Skills', 'Claude Code', 'Agent']
lang: en
translationKey: 'anthropic-skills-lessons'
---

Anthropic runs hundreds of Skills in production. Engineer Thariq recently wrote down what the team actually learned from using them.

A common myth is that a Skill is just a Markdown file. The interesting ones are folders. They hold scripts, assets, and data. An agent can discover them, explore them, and operate on them.

![A cabinet of skill archives](../../assets/inline-anthropic-skills-lessons-01.jpg)

## Nine kinds of Skill

After they sorted everything they had, the Skills clustered into a few categories that keep showing up. The best ones sit cleanly in one category. The confusing ones straddle several.

### 1. Library and SDK

How to use a library, a command-line tool, or an SDK correctly. Snippets, plus a list of the mistakes Claude keeps making. The edge cases in your internal billing library. When to use each subcommand of your internal command line.

### 2. Verification

How to test, or how to verify, that the code actually works. Usually with Playwright, tmux, and other tools outside the model.

Anthropic thinks verification Skills are useful enough that an engineer should spend a full week sharpening one. Two tricks: have Claude record a video of the output, so you can replay the test. And make a programmatic assertion at every step.

### 3. Data and monitoring

Connect the data systems and the monitoring systems. Credentials, dashboard identifiers, and the query workflows people actually run. For example, which events you have to join before you can see the path from signup to activation to paid.

### 4. Workflow

Turn a repetitive workflow into one command. A useful trick is to save the historical results to a log, so the model stays consistent from one run to the next.

### 5. Scaffolding

Generate the frame for a specific feature in the codebase. This is especially useful when the need is written in natural language, and a pure code template cannot cover it.

### 6. Code quality

Enforce a standard for the quality of the code. It can include a script whose result is determined, or it can run as a hook, or as a GitHub Action. The most interesting example is adversarial-review. It spawns a sub-agent with a fresh point of view, criticizes the code, applies the fixes, and iterates until the findings have degraded into nitpicks.

### 7. Continuous integration and deploy

Help fetch the code, push it, and deploy it. One example is babysit-pr. Watch the pull request, retry the flaky checks, resolve the merge conflicts, then turn on automatic merge.

### 8. Debugging

Start from a symptom. A Slack thread, an alert, or the signature of an error. Investigate across tools. Produce a report with a structure.

### 9. Maintenance

Do the routine operations, with a rail around anything destructive. Find an orphaned resource, post it to Slack, wait out a window for confirmation, and only after the user confirms, clean it up in a cascade.

## Nine ways to write a better Skill

### Write what Claude does not already know

Claude already knows a lot about coding, and it has strong default tastes. If your Skill is mostly knowledge, write the information that pushes Claude off those defaults.

Anthropic's internal frontend-design Skill is the example. It exists to avoid Inter, and to avoid purple gradients. That is Claude's house look.

### Gotchas are the highest-signal section

The strongest part of a Skill is usually the chapter of gotchas. Accumulate it from the real points where Claude fails while using the Skill, and keep updating it.

### Use the folder so disclosure can be gradual

Put the detailed signatures of the API in `references/api.md`. Put the templates in `assets/`. Tell Claude which files exist. It will read them when it needs them. The filesystem is context engineering.

### Leave room. Do not specify every case

A Skill is meant to be reused. Instructions that are too specific shrink the set of cases they fit. Give Claude the information it needs, then leave room to adapt. This is the same idea as Garry Tan's plan-ceo-review: define a stance, not a syllabus.

### Store the user's config in `config.json`

If the Skill needs context that belongs to the user, a Slack channel for example, put it in `config.json`. If the config is missing, have the agent ask.

### The description is a trigger, not a summary

When Claude starts, it scans the description of every Skill to decide what to load. Write when this should fire. Do not write what the Skill is.

### Give the Skill a memory

Store data in the Skill's directory. Logs, JSON, even SQLite. The standup-post Skill keeps a history of each post, so the next run can see what changed.

### Give Claude code, not only instructions

Scripts and libraries let Claude compose and decide, instead of rebuilding the boilerplate.

### Use hooks as rails for safety

`/careful` blocks `rm -rf`, `DROP TABLE`, and a force-push. `/freeze` only allows edits in certain directories. Turn them on when you need them, not for every session.

![Sharpening a skill under guardrails](../../assets/inline-anthropic-skills-lessons-02.jpg)

## Distribution: from a repository to a marketplace

A small team can commit Skills into `.claude/skills/`. At a larger scale, every Skill costs context in the model, and you need an internal marketplace for plugins.

Anthropic's path is to discover them organically. Try one in a sandbox folder. List it formally after it has traction. No central team decides what ships. You still need curation, because a low-quality Skill, or a duplicate, is too easy to create.

They also use a PreToolUse hook to track usage. Which Skills are hot. Which ones never fire.

## How this sits with the other posts

Together with the earlier pieces, this is a picture of Agent Skills.

- Google's five design patterns define the shapes of the architecture.
- The plan-ceo-review from the CEO of YC shows what a top Skill does on a real task.
- This note from Anthropic is the method: how to classify one, how to write one, how to distribute one.

The three together roughly cover what a good Skill is, how to write one, and how to use one.

## References

- [Original post](https://x.com/i/status/2033949937936085378)
- Author: Thariq (@trq212), an engineer at Anthropic

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[agent-skills-hub|Agent Skills Hub: finding and managing good Skills]]
- [[top-skill-yc-ceo-review|What a top Skill looks like: YC CEO's 600-line review prompt]]
- [[dual-entry-human-agent-design|Two product entrances: design for humans and agents]]
