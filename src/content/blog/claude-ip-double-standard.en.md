---
title: 'Claude’s Double Standard: Ingest Copyright to Train, Guard Studio IP on Output'
description: 'After Anthropic barred Claude from copying existing games, top Reddit takes skipped compliance and asked whose IP earns a system prompt.'
pubDate: '2026-11-07'
heroImage: '../../assets/cover-claude-ip-double-standard-en.jpg'
tags: ['LLM', '产品']
lang: en
translationKey: 'claude-ip-double-standard'
---

Anthropic added a short rule to Claude. You may build original games, games in a genre, and games from the user’s own designs. You may **not** recreate a specific existing title, even if you rename it or call it original.

The official line is tidy: using Claude to infringe intellectual property violates the usage policy. The community’s translation is uglier. **So you care about intellectual property now, and only selectively.**

Thread: [r/technology](https://www.reddit.com/r/technology/comments/1xl7omq/anthropic_adds_new_claude_rule_banning/) (~5.5k upvotes)

## What the double standard looks like

![Claude 的双标：训练时吞版权，输出时护大厂游戏 — overview](../../assets/inline-claude-ip-double-standard-01.jpg)

The top comments rhyme:

1. **On the training side,** copyrighted text is vacuumed up at a planetary scale, then access is sold.
2. **On the output side,** “make a game like X” is blocked by a fence in the system prompt.
3. **The trigger** is when Sony’s or Disney’s bottom line is in play. That is when it becomes a “problem.”

“They can steal my art, but corporate products must be protected” is not a legal brief. It is a verdict on the asymmetry. Small creators feed the model. Platform IP gets hard-coded into behavior.

## How principled is the ban?

Two observations make “we respect copyright” sound like public relations.

**It is easy to bypass.** Ask another model for a game design document of the original, then feed that to Claude. Or say “blocks fall, lines clear, totally my idea.” The rule catches lazy prompts, not intent.

**It hits legitimate requests.** Later coverage said that naming a game just to describe its mechanics was flagged. Anthropic then loosened the rule toward similar mechanics, and toward “I’ll build something original in that genre instead” when the request was an outright copy. Round one looked like an emergency brake. Round two looked like a product patch. A clear principle should not need a public revision after the backlash.

Others noted the tax of a closed model: new rules can appear at any time. Even prompts about defensive security get smothered by the same monitoring mood. Games are just the railing that happened to show.

## The real issue is not “should games be cloned”

![Claude 的双标：训练时吞版权，输出时护大厂游戏 — detail](../../assets/inline-claude-ip-double-standard-02.jpg)

Indie games reverse-engineered overnight, and sometimes held hostage, are a real harm. Blocking a one-click clone of GTA is coherent risk management.

Stop the story at “Anthropic protects creators,” though, and you miss the map of power:

- **Whose IP** gets a hard constraint at the level of the system prompt.
- **Whose IP** stays a footnote in fights over training data.
- **Who** lives in “steal first, apologize later, and only to those who can sue.” That is the flavor of the original comments.

The stronger the closed assistant, the more the rule list resembles a new EULA. It is not a constitution. It is an operations manual written for investors and for litigation, not for your sense of fairness.

## Three takeaways

1. **Read it as a product signal.** Policy moves serve intellectual property that can sue, and abuse that can go viral, before they serve any universal ethics of copyright.
2. **Read it as an engineering dependency.** Wiring a critical workflow to one closed model means accepting that two new sentences can shrink what you can do overnight.
3. **Read it as a creator’s strategy.** Distribution, community, and the law still beat hoping the company that trained on your work will treat you like Disney at inference time.

Claude can refuse to remake Tetris. What is worth watching is which names that “respect IP” speech actually protects, in the training log and in the system prompt.

## Related posts

- [[anthropic-skills-lessons|Anthropic: lessons from building Claude Code Skills]]
- [[openai-text-watermark-math-editing|OpenAI text watermarks: hard math, easy to erase]]
- [[spot-ai-writing-in-chinese|How to spot AI writing in Chinese]]
