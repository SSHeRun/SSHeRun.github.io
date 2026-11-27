---
title: 'Make Coding Agents Verify in a Browser: Access ≠ Verification'
description: 'A Playwright feedback loop: explicit expectations, real UI assertions, console/network checks, fix and retest. Done means evidenced behavior—not “code changed.”'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-jcg-coding-agents-browser-verify-en.jpg'
tags: ['Agent', '工程', '工具']
lang: en
translationKey: 'jcg-coding-agents-browser-verify'
---

Source: [How to Make Coding Agents Verify Their Work in a Browser](https://www.javacodegeeks.com/how-to-make-coding-agents-verify-their-work-in-a-browser.html) (Java Code Geeks · Yatin B. · 2026-11-26)

Coding agents get better at editing code—and better at declaring victory. What’s missing usually isn’t a browser; it’s a **repeatable verification duty**.

## Why a browser alone falls short

![Login path as a real user journey](../../assets/inline-jcg-coding-agents-browser-verify-01.jpg)

Opening pages and clicking buttons doesn’t prove correctness. Redirect after login ≠ auth success. A Save toast ≠ persistence. A pretty UI can hide console exceptions, failing HTTP calls, or cached data masking a dead backend.

Three cuts from the article:

1. **Interaction ≠ correctness**—need explicit criteria (status codes, data still there after refresh).  
2. **Visuals miss silent failures**—check console, failed requests, odd navigation, async errors.  
3. **Need a repeatable checklist**—assert every checkout step; don’t “click around and ship.”

## Workflow: implement ↔ verify loop

Understand expectations → change code → start the app → open via automation → validate step by step → inspect failures → fix and retest. Verification isn’t a closing ceremony; it’s continuous feedback.

## Minimal Playwright pattern

![Implement–test–fix loop](../../assets/inline-jcg-coding-agents-browser-verify-02.jpg)

Use `webServer` to boot `npm run dev`. Listen for `pageerror`, walk login → assert dashboard URL/heading → require empty `browserErrors`. Keep traces/screenshots on failure as evidence for the next pass.

The harder piece is **project DoD**: start the app, run relevant Playwright, inspect errors/network, fix and rerun; if the environment blocks a check, report the limit—never fake a pass.

Boundaries: scope tests to the change; separate app bugs from env failures; use test accounts; never touch production sessions.

## Steal this

1. Put “browser evidence + green tests” into AGENTS/SKILL, not vibes.  
2. Prefer assertions over “the screenshot looks fine.”  
3. Feed failure artifacts into the next loop.  
4. Stop agents from greenwashing by editing unrelated code.

Short principle: **code changed ≠ done; show evidence on the running app.**

## Related posts

- [[hf-training-swarms-part1|HF: Training Swarms Part 1]]
- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[lenny-openclaw-executives-1pct|OpenClaw for executives]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw year-one interview]]
