---
title: 'Product Design with Coding Agents: HTML Specs, Design Systems, Subtraction'
description: "A playbook for coding agents: know good design, draft in HTML, start from components, and treat the design system as a constitution. iOS needs another path."
pubDate: '2026-09-07'
heroImage: '../../assets/cover-agent-product-design-playbook-en.jpg'
tags: ['产品', '设计', 'Agent']
lang: en
translationKey: 'agent-product-design-playbook'
---

> Notes from an essay on product design with coding agents. The author says it was written entirely by hand. At the end I add my take on whether an HTML design draft works for iOS.

## Core takeaway

Do not worship a single prompt that spits out a flashy interface. What actually works is old-school discipline that an agent can execute.

Know what good design is. Draft in HTML. Start from a component library. Treat the design system as a constitution. Subtract boldly. Compare options in isolated files. Then iterate with patience.

For native iOS, the jump from an HTML demo to a real device is often rough, unless you render on a simulator or on a device from the start.

![Metaphor of a design system and UI skeleton](../../assets/inline-agent-product-design-playbook-01.jpg)

## First, know what good product design is

It sounds trivial. It is the whole game. A wrong direction turns effort into waste.

One example: Claude's warm background, plus serif type, once looked tasteful. It now often reads as an interface nobody polished. The green form look that GPT likes is aging the same way.

The only reliable fix is to look at products that are genuinely good, go to the primary source, and avoid secondhand taste.

## Beauty is a means, not always the goal

Design is not art for its own sake. The job is to solve a problem, meet a need, and hit a goal. Looking good is neither necessary nor sufficient.

Imagine a web tool that checks the quality of an IP address. Users want an answer quickly after they open the page. If you pile on highlights, shadows, materials, and Three.js in the name of beauty, the page loads slowly and the experience suffers. The design has drifted away from the need.

## Use HTML files as the design medium

When the bar is extremely high, Figma or Paper still makes sense. For most cases, **HTML is already the better carrier.** That is true for web apps, and for early exploration on many native projects.

HTML is almost as friendly to an agent as Markdown. Edits to style and to interaction are cheap. The browser built into an agent client can open the draft, annotate it, and take a screenshot.

### A sidebar: does this apply to iOS?

My answer: **partly. Do not treat HTML as the default bridge to native.**

HTML is good for exploring information architecture, flows, copy, and a rough layout. An agent can edit it and compare versions quickly. Shipping that demo to iOS is another story. Materials, navigation patterns, gestures, safe areas, typography, and the meaning of system controls all diverge. The middle often breaks.

The smoother path is to **start by rendering on a simulator or on a device.** Keep HTML for low-fidelity exploration. Use a SwiftUI or UIKit preview, or a real device, for high fidelity and for acceptance. Do not expect one pass that translates HTML into native.

![Medium gap from web mock to mobile](../../assets/inline-agent-product-design-playbook-02.jpg)

## Use a component library. Do not invent everything

A solid library saves time and keeps things consistent. Pick by taste and by how mature the project is. Shadcn UI, Hero UI, and Base UI are the usual names.

## Build a design system: the agent's constitution

This is the core technique.

A design system is the constitution for how the agent designs a page. Color, type, layout, spacing, shadow, components, interaction, and the voice of the copy, written down in one HTML file or in one folder.

Doing this before the project starts saves endless small tweaks. After every new module, ask whether it matches the current design system.

It is the same idea as Stitch and as `DESIGN.md`. Consistency comes from a spec file, not from the model remembering the colors it used last time.

## Subtract, and do it aggressively

Models love extra detail. Delete what is not needed.

After a round of edits, ask the agent to extract the design principles behind those decisions, and fold them back into the system. The constitution gets sharper as you use it.

## Compare, but inside a bound

Stuck on a module? Have the agent produce several options, but only in **separate HTML files**. Do not change the real project while you are still exploring.

## Do not worship doing it in one shot

Ignore the demos on social media where one prompt "finishes" a product. Better preparation and a clearer intent make the project go faster. Whether it takes one round, two rounds, or ten rounds does not matter.

Patient polish is the normal case.

## A checklist

| Principle | Practice |
| --- | --- |
| Taste | Study products that are actually good |
| Goal | Solve the problem. Beauty is a means |
| Medium | HTML for the web. For iOS, explore in HTML and accept on a device |
| Start | A component library |
| Constitution | A design-system file, and a self-check after each module |
| Iterate | Subtract, and write the principles back |
| Explore | Compare options in isolated HTML |
| Pace | Do not mythologize the one-shot |

An agent accelerates the edits. It does not replace your judgment of what good design is. That part you still have to train.

## Related posts

- [[ai-ui-design-workflow|Why AI-generated UI isn't shippable, and a workflow that fixes consistency]]
- [[stitch-design-md-infrastructure|Why Google Stitch's DESIGN.md matters: from image tools to design infrastructure]]
- [[design-without-designing|Design Without Designing: engineers shipping quality design with AI]]
