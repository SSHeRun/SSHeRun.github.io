---
title: "Stitch's DESIGN.md: from image tool to design infrastructure"
description: "Stitch is worth watching because DESIGN.md turns a design system into a spec people and agents can both run. The point is not drawing pages a bit faster."
pubDate: '2026-03-28'
heroImage: '../../assets/cover-stitch-design-md-infrastructure-en.jpg'
tags: ['设计', 'Agent', '产品']
lang: en
translationKey: 'stitch-design-md-infrastructure'
---

I recently sat with two pieces on Google Stitch at the same time.

One is the official documentation of the `DESIGN.md` format. The other is a practitioner's account on X of what is actually good about Stitch 2.0.

Read together, the feeling is clear.

**What is worth watching in Stitch is not whether it can generate an interface a bit faster. It is that it is turning the design system into infrastructure an AI can read, run, and reuse.**

`DESIGN.md` is the critical layer in that direction.

![Design-system infrastructure](../../assets/inline-stitch-design-md-infrastructure-01.jpg)

## The point up front: the job moved from generating one page to generating a consistent set and keeping it that way

Most AI tools for interfaces can now produce a page from a sentence.

The problem was never whether they can output something. From the second page, the style drifts. Color, type size, and the logic of components do not agree. A new project means explaining the style again. The intent dies on the way to the agent that writes the code.

The hard job is this.

> **How do you generate a whole interface system that stays in one visual language, can keep changing for months, and can be handed to the next agent.**

That is the problem Stitch is clearly trying to solve.

## What `DESIGN.md` actually is

From the official docs, `DESIGN.md` is not a casual Markdown note.

It has two layers.

### Layer 1: a design summary for people

Think of it as a specification of the design system. It says what the overall style is, how color is defined, how type is paired, what constrains a component, and what to do and what not to do.

This layer is for design, product, and engineering to read together.

### Layer 2: structured tokens for machines

The docs are explicit. Behind `DESIGN.md` sit structured tokens that Stitch maintains.

You see Markdown. What Stitch actually consumes is structured design data.

That is the important part.

> `DESIGN.md` is not a design diary written in passing. It is a format a person can read and a machine can execute.

That is a different object from a traditional design document.

## Why this matters: a prompt is not enough

A lot of AI design still runs on prompts. Make the landing page feel a bit more technical. Use a dark theme. Take Linear and Stripe as references. Soften the corner radius of the cards.

You will get a picture.

A prompt has defects of its own. It is unstable. It is hard to reuse. It drifts from page to page. It is hard to hand to a later agent that writes code. It is hard to turn into an asset a team keeps.

That is the job `DESIGN.md` takes. It sits on top of the prompt as a spec that stays.

Define it once, and use it the next time. Import it, or export it. Carry it to another project. An agent can read it directly. The whole system can become a long-term asset.

If you need an analogy, it is like a requirements document in product, a component spec on the front end, and an API schema in code. It just lives at the design layer.

## The upgrades in Stitch 2.0 show it wants more than pictures

The thread on X is useful because it is not a concept piece. It is how the product feels in use.

A few points sit next to `DESIGN.md` especially well.

### 1. A theme system

Stitch now lets you pick a theme, switch among color pairings, and change the theme color by hand. After you change it, existing pages update across the whole set.

What does that mean? The thing underneath is no longer a single page. It is a set of **design variables that apply globally**.

That is the same logic as the tokens behind `DESIGN.md`.

### 2. An infinite canvas

The author says the interface now feels more like Figma. There is a canvas that can keep extending.

The goal is no longer one landing page. Stitch is moving toward a **space for designing a product that has many pages**.

### 3. Prototypes you can click, right away

Pages connect inside Stitch. The system can infer which screen a button should open.

It now covers the static visual, the relationship between pages, and the interaction in a prototype. That is a move from drawing a picture toward a design process.

### 4. Export HTML, then code and audit with AI

The author's actual loop looks like this.

1. Generate the interface in Stitch.
2. Export the HTML and the design images.
3. Hand them to Claude Code or Codex to implement.
4. Send a sub-agent to audit spacing, type size, color, and the hierarchy of the layout.
5. If the audit fails, fix it and repeat.

This loop is worth sitting with. It is not how a traditional designer works. It is a chain.

> **Design with AI, build with AI, then audit with AI.**

Drop `DESIGN.md` into that chain and it is the middleware that carries the visual spec.

### 5. An MCP server

The author also notes that Stitch already has an MCP server. You can plug it into Claude Code or Cursor.

The ambition is not only a tool in the browser. It wants to be **the vendor of design capability inside an AI coding environment.**

If that lands, it is a large deal.

![Humans and machines reading the same spec](../../assets/inline-stitch-design-md-infrastructure-02.jpg)

## Three things worth keeping from both pieces

### Insight 1: design assets are becoming text

Design assets used to be Figma files, palettes, component libraries, and a pile of loose specification documents.

They will look more like Markdown specs, design tokens, schemas an agent can consume, and design notes that travel between projects.

`DESIGN.md` is a typical artifact of that trend.

### Insight 2: a design system can, for the first time, be consumed by an agent in a stable way

When AI wrote the front end, the design input was screenshots, prompts, a verbal description, or a screengrab from Figma. None of that is stable.

A format like `DESIGN.md` is the first real chance for a design system to become input an agent can read, parse, execute, and pass on.

That is a large change for the way people code with AI.

### Insight 3: Stitch looks more like a new layer of design infrastructure than a replacement for Figma

On the surface, Stitch is a tool that generates design comps with AI.

Put the capabilities together. A theme system, design tokens, `DESIGN.md`, interactive prototypes, HTML export, and an MCP server. What it is actually trying to open is this chain.

**A description of the design, then a design system, then a page prototype, then code, then an audit of consistency.**

That is not the logic of a tool that only makes pictures.

It is a new layer of design infrastructure.

## What this means for independent developers, and for people who run agent workflows

There are at least three practical takeaways.

### 1. The design system can settle before the code

A lot of independent developers used to write the pages first, fix the interface later, and watch the style fall apart.

A more reasonable order now looks like this.

1. Prototype in Stitch.
2. Freeze the system in `DESIGN.md`.
3. Let an agent that writes code implement it.
4. Add an agent that audits fidelity.

The design system becomes an earlier asset.

### 2. Several agents working together gets more natural

A natural chain is this. Stitch owns the source of the design. `DESIGN.md` carries the spec. An agent that writes code implements it. An agent that audits checks whether the design stayed consistent.

That is more reliable than one agent doing the whole job.

### 3. What separates AI design is consistency

What will separate products is who can ship a set of pages that look like one product, change a theme and have it apply everywhere, carry a system from project to project, and keep the next implementation agent from drifting.

Speed does not show that. Emitting a page in ten seconds is not the point.

That is the value you can productize.

## The last point

If you treat Google Stitch as an AI tool that generates interfaces, you will undersell it.

What is worth watching is that it is turning the design system into a middle layer. A person can read it. A machine can execute it. Another project can reuse it. An agent can consume it.

`DESIGN.md` is the core of that layer.

**In one line:**

> What Stitch is after is infrastructure: a design system you can pass on, execute, and reuse in the AI era. A few more pages are a side effect.

If that direction holds, the change may be as large as design systems themselves were for front-end engineering.

## Related posts

- [[stitch-claude-ai-design-workflow|Google Stitch 2.0 + Claude Code: an AI design workflow]]
- [[ai-ui-design-workflow|Why AI-generated UI isn't shippable — and the combo that works]]
- [[design-without-designing|Design Without Designing: how engineers ship high-quality design with AI]]
