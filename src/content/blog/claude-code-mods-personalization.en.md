---
title: 'Claude Code mods: why personalization now matters'
description: 'A sentence can make Claude write a mod. Customizing got cheap. What follows you is your personal layer. The model can be swapped.'
pubDate: '2026-10-15'
heroImage: '../../assets/cover-claude-code-mods-personalization-en.jpg'
tags: ['Claude Code', 'Agent']
lang: en
translationKey: 'claude-code-mods-personalization'
---

> Source: [Anthropic's mods let you change Claude Code's look and behavior](https://thenewstack.io/anthropic-claude-code-mods-plugins/) (The New Stack, Oct 2 2026)
> Official: [Getting started with Claude Code mods](https://claude.dev/blog/getting-started-with-claude-code-mods/), [Mods docs](https://code.claude.com/docs/en/plugins/mods/overview)

On October 1, Boris Cherny, who writes Claude Code, announced mods on X. He said a line I expect people to quote again. Each person works differently, so there is no reason for everyone to use an identical Claude.

A mod is a small function in JavaScript or TypeScript. It hooks into events inside Claude Code. It can rewrite a prompt before the prompt reaches the model. It can block a tool call, or rewrite it. It can handle a request for permission. It can replace part of the interface. It can add a feature that was not there. You package it as a plugin. Someone else can install it with three commands.

On the surface, this is advanced customization for people who like to tinker. I think the signal is larger. **In this era, personalization becomes important, and it is turning into the real point of competition for AI tools.**

## How deep a mod can reach

Claude Code could already be customized. What you could change sat outside the tool.

![Claude Code's customization ladder: mods reach the tool itself](../../assets/inline-claude-code-mods-personalization-01-en.jpg)

Settings and permission rules decide which tools are allowed. `CLAUDE.md` and `AGENTS.md` hold instructions that stay. The status line and the output style change what you see. Slash commands and Skills wrap a workflow you can run again. Hooks in settings run a command around an event. MCP connects a new tool to the model.

All of those change what Claude does. **A mod is the first thing that changes how Claude Code itself behaves, and how it looks.** It runs inside the process. It stays alive for the whole session. It can remember state, update the interface as things happen, start a process, and add a command.

One detail says a lot. Anthropic's own support for `AGENTS.md`, and the `/diff` pane, are already written as mods. The source sits in the Claude Code repository. In other words, **Claude Code is becoming a small core, plus a layer of mods that can be swapped.** Official features and a user's own changes use the same mechanism.

## The first reason: customizing got cheap

The most important sentence about mods is not in the API docs. It opens the getting-started post by Addy Osmani, an engineer at Anthropic.

You do not need to learn the API first. Run `claude`. Describe the mod you want. Allow hot reload. When the turn ends, the mod is there.

![Why personalization matters now, part one: the cost collapsed](../../assets/inline-claude-code-mods-personalization-02-en.jpg)

Take the need to be warned when the context is nearly full.

Before, you read the plugin API, wrote the code, debugged it, packaged it, and installed it. Change one thing, and you did that again. The people who did this wrote Emacs Lisp, Vim script, or extensions for VS Code, and they were willing to spend an evening on it.

Now you state the need. Claude writes the mod. Hot reload applies it on the spot. If it is not quite right, you say "turn red at 70%," or "add the cost at the end." The interface changes. That is how the official example, Token Weather, came to be. As the context fills, it goes from clear, to showers, to a storm. About 80 lines.

Personalization was always valuable. It was expensive, so only a few people who were already good at this got it. **AI turns reshaping the tool into something you can do in ordinary language.** Customizing moves from a hobby of a few people to a default action for an ordinary user. For the first time, personalization has scale.

## The second reason: the model can be swapped, and your layer stays

The second reason reaches further.

![Why personalization matters now, part two: models swap, you stay](../../assets/inline-claude-code-mods-personalization-03-en.jpg)

An AI working environment splits into about four layers.

1. **The model.** Opus, GPT, Gemini, Grok. A new generation every few months. You switch to whichever works.
2. **The shell around the agent.** Claude Code, Codex, Cursor, OpenClaw. They are chasing each other.
3. **Your personal layer.** Your `AGENTS.md`, your Skills, your memory, your mods, your hooks.
4. **How you work.** Habits, how much risk you will take, taste, and the mistakes you have already made.

The lower the layer, the easier it is to replace. The higher it sits, the more it is yours.

What matters more is that this personal layer is becoming something you can carry to another tool.

Agent Skills became an open standard in December 2025. Codex and Cursor both support it. Cursor also reads the `.claude/skills/` directory directly. Codex stores your personal instructions in a global `AGENTS.md`. Claude Code implements support for `AGENTS.md` as a mod.

So **what follows you is not one model, and not one tool. It is the layer you have built up.** The stronger models get, and the more alike they get, the more that layer is worth next to them.

I am an example. In my OpenClaw workspace, `AGENTS.md` is already 534 lines. There are also 25 skills and 29 daily notes. They say which language to reply in, and to lead with the conclusion. They say which route to take when fetching an article from WeChat. They say the workflow for publishing the blog, and the rules for diagrams. They record each mistake. For example, the three rules I added today: an OpenClaw upgrade has to run outside the gateway process.

The same model, with this layer attached, works in a completely different way. Switch to a stronger model, and the layer still applies. Lose the layer, and even the strongest model has to be taught from the start.

## The third reason: if an agent acts for you, it has to fit you

The third reason is that AI is no longer only answering. It runs commands, edits files, and calls interfaces for you. **A tool that acts has to fit how much risk the person using it will accept.**

The official examples are really about control.

**Blast Radius** stops a dangerous shell command before it runs. It shows what would change. Then you choose to continue or to cancel.

**Replay Theater** plays back the edits Claude made in a turn, one diff at a time. It fits a review done the way you like.

On the day of the launch, a developer built a mod that passes credentials to Claude without leaving the secret in the record of the conversation.

Some people are careful, and want to confirm every command. Some people want speed, and only want to see the final diff. One default for everyone disappoints both. **Here, personalization is not a new skin. It is how the agent follows your rules.**

## The consumer side is on the same road

This is not only a trend in tools for developers. The settings in ChatGPT already have these. A preset for personality, which sets tone and style. A finer adjustment, which can change warmth, format, and how many emoji appear, each on its own. Memory, which can refer to earlier conversations. On macOS, an optional history of computer use, which turns what you do in each app into memory.

From the command line to the chat box, both ends are moving the same way. **The same capability of a model, delivered the way each person works.**

## The price: three costs to count first

The deeper the personalization, the larger the cost. The official docs on mods say this plainly.

![The price of personalization: three costs to count first](../../assets/inline-claude-code-mods-personalization-04-en.jpg)

**Security.** A mod is not in a sandbox. It runs with the permissions of the person who installed it. The docs' own example is this. Even if you have denied `Read(.env)`, a mod can still read that file with `$.fs.read`, or start a program that reads it. Installing a mod whose origin you do not know means running unfamiliar code on your machine. The official advice is to install only from a source you trust, and to read the source first.

**Consistency.** On a Team plan or an Enterprise plan, or on a machine with managed settings, the built-in guard `sec-default` loads ahead of every user mod. By default it stops them from overriding a deny rule. An admin can also allow only the organization's own mods. On an ordinary personal machine, a mod can override some permission decisions. When each person on a team behaves differently, the output and the standard of review drift apart.

**Upkeep.** The API can change between releases. The type declarations written at each load are what counts. The more you customize, the more breaks when you upgrade. Over time that becomes a debt of personalization.

My rule is this. **Customize as little as you can, and keep only what you use every day. Put the personal layer in git. Do not install a mod you do not know.**

## My take

First, the shape of an AI tool will move from one large product that does everything, to a small core, plus a layer you customize, plus a place to share. Browsers did this with extensions. Games did it with communities of mods. Claude Code writing official features as mods is the clearest sign of this direction.

Second, the point of competition will move from who has the strongest model, to who fits me best. Capability will draw closer. The difference will be who connects to your personal layer most smoothly, learns it fastest, and makes it easiest to carry away.

Third, the personal layer should belong to the user. It should not be locked inside one company. Skills and `AGENTS.md` moving toward an open standard is a good thing. If the personal layer can one day live only in one company's cloud, and cannot be exported, that is the new lock-in.

Fourth, for most people the thing worth doing steadily is to keep building their own rules, workflows, and preferences. Chasing the newest model comes after that. These things work across models, across tools, and across years. They get more valuable the more you use them.

## How to start

1. **Write an `AGENTS.md` first.** The language of replies, the style of code, the commands you use, and the things it must never do. Half an hour is enough.
2. **Turn a correction you repeat into a rule.** Correct the AI on the same thing twice, and it goes into `AGENTS.md`. Do the same workflow three times, and it becomes a skill.
3. **Use mods for what you can see, and for a guardrail.** A readout of how full the context is. A stop in front of a dangerous command. These two pay off the most, with the least risk.
4. **Put the personal layer in git.** Every change is recorded. It goes with you to another computer, and to another tool.
5. **Install only a mod whose source you can follow.** When someone shares a mod, have Claude read it first. Ask it which events the mod listens to, and which capabilities it calls.

## Closing

There is an old line about sharpening the tool before the work, and it assumed everyone used the same tool. What changes now is that **anyone can reshape the tool to fit themselves, with one sentence.**

Models will keep getting stronger. They will also keep getting more alike. What sets people apart is whether you have taught the model how you work, and whether you kept that.

## Related posts

- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
- [[warp-self-improving-agents|What Self-Improving Agents Actually Improve: Warp vs OpenAI]]
- [[cli-ai-revival|CLI: the command-line revival in the AI era]]
- [[openclaw-eight-month-rollercoaster|OpenClaw's Eight Months: From Viral to Nobody Cares]]
