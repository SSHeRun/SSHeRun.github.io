---
title: "Why AI-generated UI isn't shippable, and what works"
description: "Stitch looks beautiful, but every page drifts. Pencil is consistent and a bit dull. Set the rules in Pencil, then let Stitch beautify that skeleton."
pubDate: '2026-03-29'
heroImage: '../../assets/cover-ai-ui-design-workflow-en.jpg'
tags: ['设计', '产品', '工具']
lang: en
translationKey: 'ai-ui-design-workflow'
---

I recently used AI to generate a UI, and walked into a hole.

The screens from Google Stitch really are pretty. Then I asked for a second page, and a third.

**Every page had different button sizes, different spacing, and different colors.**

If you are a developer, you know what that means.

- Components cannot be reused.
- Every page needs its own CSS.
- Maintenance explodes.
- The redundancy makes you want to swear.

**AI-generated UI is beautiful, and it is inconsistent.** That is the house disease of AI design tools.

![Scattered, inconsistent interface fragments](../../assets/inline-ai-ui-design-workflow-01.jpg)

## Why is it inconsistent?

Each generation is its own act of creation. The model does not remember the color on the last page. It does not know how tall a button should be. It does not know the spacing spec.

It is like asking ten designers to each design one page. Everyone has taste. Glue the pages together and you get a disaster.

**AI is good at inventing. It is bad at obeying a system.**

## The fix: Pencil + Stitch

I landed on a two-step combination.

### Step 1: let Pencil set the rules

Pencil is an AI prototyping tool. Its strength is not that it is pretty. Its strength is **discipline**.

You can tell it the rules.

- The primary color is `#3B82F6`
- Buttons are 40px tall
- The gap between cards is 16px
- Titles are 24px

Then have it generate a series of pages against that spec.

**Result:** every page lines up, like a formation.

**Cost:** it is not pretty enough. There is little visual pull.

### Step 2: let Stitch dress it

The workflow is this.

1. Generate a disciplined prototype in Pencil. Black and white is fine.
2. Export the images.
3. Import them into Google Stitch.
4. Ask Stitch to beautify from those prototypes.

**The point:** Stitch is not inventing from zero. It is optimizing a skeleton you already set.

It cannot wander, because the frame is fixed. It only adds visual detail.

- Better color.
- Finer shadows.
- More modern icons.
- More comfortable gradients.

**Result:** you keep the consistency, and you get the beauty.

## Why this works

### 1. Separate the concerns

- **Pencil owns the system.** That is consistency.
- **Stitch owns the finish.** That is the visual lift.

It is like a house. Foundation and frame first, which is Pencil. Then the interiors, which is Stitch.

### 2. Constrain the model's creativity

Creativity cuts both ways.

- With no constraint, every screen is a new product. That is a disaster.
- With a constraint, it invents inside the system. That is the point.

Giving Stitch a prototype is giving it a constraint. It knows where the button is, and what the layout is. It only has to make the screen look better.

### 3. Friendly to the people who build it

What you hand to engineering is this.

- One design system.
- A consistent set of components.
- Code that can be reused.

Nobody rewrites styles for each page. They reuse the components.

## A real case

I used this on ten pages of a SaaS product.

**Stitch alone:**

- Time to generate: 2 hours
- Time to build: 3 days, because every page needed adjustment
- Maintenance: high. Change one thing, and you change it ten times

**Pencil + Stitch:**

- Time to generate: 3 hours, because of the extra Pencil step
- Time to build: 1 day, because of reuse
- Maintenance: low. Change it once, and it applies

**One extra hour of design, two days of engineering saved.**

## The same disease in other tools

This is not only a Stitch problem. Almost every AI UI generator has a version of it.

### v0.dev

- It is fast, and it looks good.
- Each generation is independent.
- The pages do not share a system.

### Galileo AI

- It goes from text to a UI.
- It does not guarantee that the design system stays consistent.

### Uizard

- It goes from a sketch to a UI.
- It has the same consistency problem.

**The core is the same. The model does not remember the context, and it does not obey a spec.**

![Texture laid over a skeleton](../../assets/inline-ai-ui-design-workflow-02.jpg)

## Three principles

When you design UI in the AI era, keep three things in mind.

### 1. System before pretty

Pretty without a system is a disaster. Set the system, then chase beauty.

### 2. Constrain the model's creativity

Give it a frame. Let it invent inside the frame, not in the open air.

### 3. Design for the people who ship it

Design is not there to look good. It is there to land. Consistency beats beauty.

## Tool notes

**Pencil:** disciplined prototyping.

- Strength: consistency. You can define a system.
- Weakness: the visuals are average.

**Google Stitch:** an AI beautifier.

- Strength: it looks good.
- Weakness: no consistency, unless a prototype constrains it.

**Together:** Pencil first, Stitch second. System, then beauty.

## Bottom line

The biggest problem with AI-generated UI is not that it is ugly. It is that it will not stay consistent.

**The fix is simple.**

1. Pencil sets the system. That is the skeleton.
2. Stitch beautifies it. That is the flesh.
3. Hand it to engineering. That is the reusable part.

**System before pretty, and you can have both.**

UI design in the AI era is not letting the model run free. It is a frame, and invention inside that frame.

That is the right way to open these tools.

---

**Tools mentioned:**

- Pencil: disciplined prototyping
- Google Stitch: an AI beautifier
- v0.dev: text to UI
- Galileo AI: AI UI design
- Uizard: sketch to UI

**The lesson:** one extra hour on the system saves two days of engineering.

## Related posts

- [[stitch-design-md-infrastructure|Why Stitch's DESIGN.md matters: from image tool to design infrastructure]]
- [[stitch-claude-ai-design-workflow|Google Stitch 2.0 + Claude Code: an AI design workflow]]
- [[design-without-designing|Design Without Designing: how engineers ship high-quality design with AI]]
