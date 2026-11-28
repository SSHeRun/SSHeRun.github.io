---
title: 'Google Stitch 2.0 + Claude Code: an AI design workflow'
description: "One person can finish in an hour the design work that used to take weeks. design.md holds the rules, and MCP gives Claude Code the real source."
pubDate: '2026-04-06'
heroImage: '../../assets/cover-stitch-claude-ai-design-workflow-en.jpg'
tags: ['设计', 'Claude Code', '产品']
lang: en
translationKey: 'stitch-claude-ai-design-workflow'
---

## The claim

Google Stitch 2.0, connected to Claude Code over MCP, rewrote the loop for designing a product with AI. **One person can finish in an hour the professional design work that used to take weeks and $3,000–$10,000.** The point is not that AI can generate a screen. The point is a `design.md` file that keeps the design system consistent.

![Design and code linked across two screens](../../assets/inline-stitch-claude-ai-design-workflow-01.jpg)

## What hurt about the old loop

### What the old process cost

| Cost | Old way | Pain |
|---|---|---|
| Money | Designer $3,000–$10,000 | Hard for solo / tiny teams |
| Time | Weeks for a Figma file | Window closes while you wait |
| Implementation | Design still needs landing cost | Design ≠ shippable code |
| Opportunity | Momentum dies in the queue | Cadence breaks |

### The usual way AI design fails

Most apps built with AI look like AI slop. That is not a problem with the model. It is a problem with the **workflow**.

| Symptom | Surface | Root |
|---|---|---|
| Works but ugly | Logic ok, UI generic | Missing design system, not missing a model |
| Page one ok, page two dies | Users judge in two seconds | Prompt context drifts every time |
| “Looks like ten people built it” | Colors / fonts / spacing wander | No single source of truth (`design.md`) |

## What Stitch 2.0 actually changed

### Where it is different

Stitch 2.0 is an **AI-native canvas**. It can do three things.

First, it takes several kinds of input. Screenshots of an app you already have. Inspiration from Dribbble or from 21st.dev. The address of any site, so it can reverse-engineer the design.

Second, it generates several variants. You are not stuck with one output. You can take the best piece from each.

Third, it builds a full design system on its own. A type scale, from display and headline through label, title, and body. Primary, secondary, and tertiary palettes, with complementary colors generated for you. A scale for every hue. Rules and patterns for components. Specs for height and for depth. And the dos and don'ts of the language.

### The invention is `design.md`

Every rule is written into a **`design.md`** file. It is plain Markdown, and it captures the whole language.

**That file is what changes the rest of the work.**

## The loop you actually run

### Step 1: design in Stitch

Gather the material first. Screenshot the main screens of an app you already have. Or take 2–3 images from Dribbble. Use them for a direction, not as something to copy.

Then write a prompt that stays focused. Say what the app does. Name the screens you are redesigning. Set a direction, such as dark mode, minimal, or editorial. **Name the fonts.** Type is the fastest way to change how an app feels. One example is a serif for titles and a clean sans for the body.

Then choose. Do not take the first output. Take the type from one variant, the layout from another, and the color energy from a third.

Voice input is optional. Stitch can now listen, and it turns that into a prompt.

### Why the Stitch output looks more finished

**Stitch makes an image first, and the code second.**

It is not boxed in by HTML and CSS at the start. It can imagine any visual, then build backward from that reference image. That is why the design is more refined than what you get by prompting a coding tool directly.

### Step 2: export `design.md`

1. In the panel on the right, open **Design Systems**.
2. Stitch has already built a system from your design.
3. Click **design.md**.
4. Copy the whole file.
5. Create `design.md` at the root of the project.
6. Paste it, and save.

**That file is now the single source of truth for the whole design language.**

### The problem `design.md` removes

| | Before | After (`design.md`) |
|---|---|---|
| Colors / fonts / spacing | Drift each prompt | Locked to one rule set |
| Multi-screen feel | Looks like ten people built it | Every screen cites the same source of truth |
| Evolution | Oral rules get lost | Markdown updates with the product |

![One spec lighting a whole set of pages](../../assets/inline-stitch-claude-ai-design-workflow-02.jpg)

![design.md pins canvas and code to the same rules](../../assets/inline-stitch-claude-ai-design-workflow-03.jpg)

### Step 3: connect Stitch to Claude Code over MCP

This is where the workflow gets unreasonable.

**`design.md` gives Claude Code the rules. MCP gives it something harder: the actual HTML and CSS of the frame in Stitch.**

What you get is **the source**. It is not a description of the design.

#### How to connect it

1. Search the Google Stitch docs for "Google Stitch MCP setup".
2. Find the install command for your platform.
3. In Stitch, open Settings, then API, and create a key.
4. Paste the install command and the key into the Claude Code terminal.
5. Start a new session. Stitch shows up as connected.

#### How you use it

Give Claude Code a prompt like this.

```
Use the Stitch MCP to update the dashboard screen so it matches the desktop frame in Google Stitch.
```

Claude Code lists your Stitch projects, finds the right frame, fetches the source, and rebuilds the interface to match.

**The whole pass usually takes minutes, not a day.**

#### A catch

Stitch sometimes designs a feature your app does not have yet. Recent activity, for example, or a drawer for notifications.

The fix is to be specific. Tell Claude Code what to include and what to skip. Name the features that actually exist in the repository. Otherwise you spend time deleting things that should not be there.

### Step 4: build the rest of the product

Stay in the same Claude Code session, and finish the integrations there.

#### Sign-in, with Supabase

Connect Supabase. Generate the tokens and hand them to Claude Code. User accounts, the login flow, and security by role get set up. The session stays after a refresh.

#### Payments, with Stripe

Create the products and the prices in the Stripe dashboard. Give Claude Code the public key and the secret key. It finds the product IDs, builds checkout, and wires that to the users. **Test in the sandbox first.** The test card is 4242 4242 4242 4242.

#### Mail, with Resend

Connect Resend. Password reset, a welcome message, and notifications get set up. Claude Code builds the edge functions and hooks them to sign-in.

#### Shipping, with GitHub and Vercel

Push to GitHub. Deploy to Vercel. One click does it. Every later change shows up on the live site.

**The advantage that matters is that Claude Code walks you through each integration.** You do not need to already understand Stripe webhooks. You do not need the details of the Supabase security model. Say what you want. It asks for the exact credentials.

## Limits the author marked

The author is clear about what is still rough.

1. **Fonts.** After you take a design out of Stitch, you sometimes still tweak them by hand.
2. **Color.** The tones do not always land exactly.
3. **Complex layouts.** MCP reads HTML and CSS. If Stitch generated something dense, Claude may read it differently.
4. **Tokens.** A long session costs more. Keep the prompts focused.

**None of that undoes the shift.** Work that used to cost thousands of dollars and weeks can now be finished by one person in an afternoon. The workflow is not perfect. It is already better than what came before. Google is also shipping updates to Stitch quickly, and the gap is closing.

## This became the new default

### What it used to be

A funded team had designers, a brand guide, a system in Figma, and someone paid to keep it consistent. An independent developer, or a small team, never had those.

### What 2026 looks like

If you are building a product with AI in 2026, and you are still paying a designer thousands of dollars for work at the level of an MVP, or you are shipping something that looks like AI slop because you do not know how to fix the design, this workflow is here now. The author says it works, and that it has been tested.

## What to take from it

### 1. A design system is no longer only for a large company

A system that only a large company could afford is now something an independent developer can have. A full set of type. A consistent set of colors. Rules and patterns for components. Generated, and written down, on its own.

### 2. `design.md` is the invention

The screens that get generated are the smaller part. One file owns the whole language. That is a single source of truth. Every prompt cites the same rules, so the context stays. As the product grows, the file can change with it.

That is the largest pain in building with AI. **Consistency.**

### 3. The workflow matters more than the tool

The piece keeps saying the same thing. If the app looks like AI slop, that is not the model's fault. It is a **workflow** problem. The right workflow lets one person do the job a whole team used to do.

### 4. The costs next to each other

| Item | Old way | This workflow |
|------|---------|---------------|
| Designer | $3,000–$10,000 | $0 |
| Time | weeks | 1 hour |
| Implementation | extra cost | included |
| Consistency | a dedicated person | automated |

### 5. How the stack fits together

A modern stack driven by AI looks like this. Design in Google Stitch 2.0. Build in Claude Code. Sign-in with Supabase. Pay with Stripe. Mail with Resend. Deploy with GitHub and Vercel.

All of it can happen in one session. Claude Code walks the path.

## A list you can run

- [ ] Generate a design system in Google Stitch 2.0
- [ ] Learn to write a design prompt that stays focused
- [ ] Put a `design.md` workflow into a real project
- [ ] Test the Stitch MCP together with Claude Code
- [ ] Walk the stack of Supabase, Stripe, and Resend

---

*Source: [X/Twitter — @PrajwalTomar_](https://x.com/i/status/2037104246647382058)*

## Related posts

- [[stitch-design-md-infrastructure|Why Stitch's DESIGN.md matters: from image tool to design infrastructure]]
- [[ai-ui-design-workflow|Why AI-generated UI isn't shippable — and the combo that works]]
- [[design-without-designing|Design Without Designing: how engineers ship high-quality design with AI]]
