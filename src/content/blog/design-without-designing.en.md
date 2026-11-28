---
title: "Design Without Designing: how engineers ship design with AI"
description: "An engineer with no design background now ships design every week. The harness has three layers: borrowed taste, a canvas, and a daily eye."
pubDate: '2026-03-21'
heroImage: '../../assets/cover-design-without-designing-en.jpg'
tags: ['设计', 'Agent', '工程']
lang: en
translationKey: 'design-without-designing'
---

I am an engineer. Three months ago I had never touched interface design.

I now ship design every week.

Not because I suddenly learned design. Because I built an agent harness for it. Three layers. They let me deliver design from one end to the other, without becoming a designer.

![An engineer at a late-night design desk](../../assets/inline-design-without-designing-01.jpg)

## Agents change how much one person can cover

Engineer and designer used to be two jobs. Engineers wrote code. Designers designed.

Agents are moving that line.

I have been pushing myself into work I could not do before. Design was the largest gap.

Pixels, spacing, type, and color. These things make people trust a product before they read a word.

I had none of those skills. So I built a harness. Three layers. They give me design capability I can actually use. They do not require me to become a designer first.

## The three-layer design harness

### Layer 1: Skills, which is other people's expertise

Skills are instruction files you install into an AI agent. Claude Code, Cursor, Codex. They all work.

They move someone else's design experience into your workflow. You are borrowing the taste of a designer who has already done the work.

#### Impeccable (@pbakaus, founder of jQuery UI)

This is the Skill I use most. It has 20 or more commands: `/audit`, `/polish`, `/animate`, `/typeset`, `/arrange`.

It catches the habits that make an AI-made interface look obviously made by AI.

- Too many fonts.
- Gray text on a colored background.
- Pure black.
- Cards nested inside cards.

My favorite command is `/delight`. I use it often. Every time, it brings in something that surprises me, and it lifts how the whole product feels. That one command changed how my output looked, overnight.

#### Emil Kowalski's Design Engineer Skill

Emil is a design engineer at Linear. Before that, Vercel. He made Sonner and Vaul. 15 million or more downloads a week.

His Skill writes down how he thinks about animation, about polishing an interface, and about detail.

I use the free version to borrow the way Emil sees, and I occasionally apply it to my own work. The full version includes his course at animations.dev.

#### Interface Design (@Dammyjay93)

This one fixes the most annoying problem in design done with AI. Between sessions, the agent forgets every design decision.

The Skill stores your spec in a persistent `system.md`, and loads it on its own. The spacing grid. The palette. How depth is handled. The patterns of components.

#### UI Skills (@ibelick, founder of motion-primitives)

Created by Julien Thibeaut. He also built motion-primitives.

Fifteen open-source Skills. They cover the basics of an interface, accessibility, how animation performs, and metadata.

I do not use it as often as Impeccable. It is there when I need it.

### Layer 2: the agent canvas, which is the surface

I also call these agent shells. They are surfaces for design, with no agent built in. They use yours. Claude Code, Codex, whatever you run on your own machine.

The canvas is the shell. Your agent is the kernel.

#### Paper (@paper)

I have been using this more lately. The canvas is real HTML and CSS. It is not a private format.

What you design is the code. There is no layer of translation. There is no handoff.

It exposes MCP tools, with full access to read and to write. Because nothing has to be converted, it works with local agents as soon as you open it.

Most of the time I use Paper for the design system, for tokens, and for how a page changes. Then I treat it as both the source and the design reference, while I build the product.

Paper has a free tier. The quota of MCP calls is limited.

#### Pencil (@tomkrcha)

A different bet. It uses a `.pen` format based on JSON. You can diff it in Git. An agent can operate it over MCP.

My design files live in the repository. They are versioned like code.

Pencil also has a swarm mode. I can start several agents on the same canvas at once, up to six.

- One works on type.
- Another works on layout.
- A third spreads the design system.

The first time I watched a swarm work on my canvas, I was stunned.

Pencil is free for now. I often run Pencil and Paper together.

### Layer 3: inspiration, and the eye

Skills give me expertise. Canvases give me a surface. I still have to train an eye. I have to know what good is, before I can ask an agent to do it.

#### Variant (@variantui)

Type an idea. Scroll through interpretations that do not repeat.

The feature that stands out is Style Dropper. Point at any design. It takes in the visual character: the palette, the rhythm of the type, how dense the space is. Then it moves that onto another design.

I spend about 20 minutes a day scrolling it. It has become how I warm up my eye, before any design work.

For me, Variant is more than inspiration. I pick things I like from the community. I ask for variants. I explore directions. When I find one I like, I can copy the code, export React, or copy a prompt that includes an HTML reference, straight into an agent that writes code.

From there I pull out tokens or components, and I start building more views and pages. The bridge from inspiration to a real product is smoother than I expected.

#### Mobbin (@mobbin) and Awwwards (@awwwards)

These have been known in design for a long time. I use them to take in the best work that has already been picked, and to learn taste from it.

Mobbin covers mobile apps and sites. When I need to see how a top app handles the first run, settings, or checkout, that is where I go.

Awwwards is scored by a jury. It sits at the edge of craft on the web. They also run conferences, and an academy.

#### Cosmos (@thecosmos)

This is where I keep every inspiration and every idea. It is also where I look through other people's collections.

Web design, interiors, type, photography, architecture. Anything that catches my eye.

I keep finding things through a search by hex color, or even through a description that is fuzzy. It finds what I am looking for in ways that still surprise me.

I use it to build clusters of visual reference. Those clusters slowly change how I think about design.

![Three design layers stacked](../../assets/inline-design-without-designing-02.jpg)

## The pattern

Three layers. Skills, for expertise. Canvases, for agents to work on. Inspiration, to train the eye.

I am not a designer. I do not have years of trained intuition. My taste is still forming. I learn every day.

But I opened a door for myself. I went from being unable to design at all, to shipping design every week, and being all right with what I ship. Three months ago there was nothing.

## The point

**You do not need to become a designer. You need the right harness.**

The same three layers apply to any field.

- Find the expertise. That is Skills.
- Find the surface where the work happens. That is the canvas.
- Train your eye. That is inspiration.

Then you can deliver in that field, even without years of background.

Agents change how much one person can cover. Do not stay inside the old lines of a role.

---

**Original:** https://x.com/i/status/2034786360356204934

## Related posts

- [[stitch-design-md-infrastructure|Why Stitch's DESIGN.md matters: from image tool to design infrastructure]]
- [[ai-ui-design-workflow|Why AI-generated UI isn't shippable — and the combo that works]]
- [[stitch-claude-ai-design-workflow|Google Stitch 2.0 + Claude Code: an AI design workflow]]
