---
title: 'Is Skydive a gimmick? The 99 replies are arguing about full-duplex and GUI control'
description: 'The OP called Skydive a gimmick because Plus gets 1 hour a week and Pro gets 25. The 99 replies split two ways: full-duplex plus looking at the screen and driving the mouse is the next form, or it should use APIs/MCP. The one shared worry is token burn.'
pubDate: '2026-12-22'
heroImage: '../../assets/cover-skydive-full-duplex-gui-agent-en.jpg'
tags: ['Agent', 'LLM', '工具']
lang: en
translationKey: 'skydive-full-duplex-gui-agent'
---

Source: V2EX [1266158](https://www.v2ex.com/t/1266158) (OpenAI node, posted 2026-12-21 09:14, 99 replies).

The OP had two reasons: Plus gets 1 hour of trial time a week, and Pro only 25 hours. (Reply #94 adds: it is not every Pro — the $500 tier's weekly quota all spent on Skydive buys 25 hours; the $100 tier probably 5.) From that he concluded Skydive is a gimmick.

The 99 replies almost all reject that. The real argument is about two things: **full-duplex** and **driving the GUI directly**.

## Full-duplex is the actual breakthrough

![Is Skydive a gimmick? Full-duplex and GUI control — overview](../../assets/inline-skydive-full-duplex-gui-agent-01.jpg)

"Talk, look and act at the same time": the model takes in the screen and audio while it answers and calls tools. Old models had to finish listening before answering; latency was the hard limit.

- #77: full-duplex directly fixes the model's worst weakness, latency; it can go straight onto robots.
- #78: in a few years you won't look at non-full-duplex models.
- #87: it understands video streams and audio streams; the core point is realtime. With realtime, it does not matter whether humans are allowed to use it.
- #89: in embodied AI the body and the brain (mouth) are two different things—the one that can fight cannot talk, the one that can talk cannot fight. Skydive is sewing them together.
- #6: watching the video and outputting operations at the same time solves real-time control; the hand can catch the thing the moment it drops.

## Why drive the GUI instead of waiting for MCP

The counter-argument is clear too: #5, #49, #60, #81, #91 say the GUI is designed for humans, making an agent adapt to it is inefficient; where MCP exists use MCP, and where it doesn't the model can just produce the artifact directly ("Doubao phone's grave grass is several metres high" #9).

Supporters reply with reality: #16, #40, #83 — most long-tail software, internal systems and desktop tools will never provide MCP; the GUI is the only way past the ecosystem wall. #83: old in-house tools finally don't have to be clicked by hand—a death blow to desktop ops.

The deeper point (#40, #63): everything humans built is standardised around humans; you cannot require all software to emit text formats, so the model has to look at the screen like a person. The mouse is just one of the AI's "hands"; once the path works, swapping in a wheel, arm or gripper is easy.

## People are actually using it for work

- #18 #25: playing Golden Spatula for them—three ranked games, all first place (a team match fourth; the "gambler" comp died early).
- #99: making slides—AI slides usually cannot use my template; Skydive just works in the template I have open.
- #79: finding files, clicking around Citavi, adding citations.
- #97: adjusting voice-over in Audacity, previously dragged by hand.
- #50: model in CAD/Blender without learning them, edit video without learning PR/DaVinci.

The audience is not programmers: #29, #61, #75 mention ordinary users, bosses, older people, people with disabilities. Someone puts it harder (#71): Skydive is obviously accessibility.

## The one shared worry: token burn

![Is Skydive a gimmick? Full-duplex and GUI control — detail](../../assets/inline-skydive-full-duplex-gui-agent-02.jpg)

- #64: apart from burning tokens too fast, I think it is great.
- #90: a normal demand uses under 10% of my quota; an afternoon of it playing games burned 15% in half an hour.
- #56: it is not useless, ordinary people just cannot afford it yet.
- #72: there is already an open-source Skydive-like project driven by a local Qwen4 35B, cost nearly zero.
- #53: cost will keep falling and accuracy will keep rising.

That is also why the quota is 1 hour / 25 hours a week now: the product is not holding back, the vision stream plus real-time output burns compute by the hour.

## A bigger question

#86 goes furthest: a software ecosystem built over a decade gets dismantled—nobody watches ads, nobody pays subscriptions, the big vendors' interests are badly hurt. How do model, OS and software vendors play it out? #21 already happened: trying to read WeChat chat history, WeChat moved fast to block it. #32: "great news for gray industries." #39: the domestic ecosystem is too closed; Doubao Phone died of it.

## Take

This path does not require software changes; it uses every UI humans have already built—the same logic as OpenClaw plugging agents into existing chat channels. Once verified, every model vendor follows.

Where MCP exists, MCP is indeed more efficient; but most long-tail software, internal systems and desktop tools will never offer MCP, and for them GUI control is the only answer. So it is not a gimmick; it is a candidate for the next default form—at the cost of tokens.

Watch two signals: how fast the quota/price drops, and whether local open-source models can drive this path to near-zero cost.

## Related posts

- [[dual-entry-human-agent-design|Two product entrances: design for humans and agents]]
- [[agent-product-design-playbook|Product Design with Coding Agents: HTML Specs, Design Systems, Subtraction]]
- [[ai-native-saas-after-agent-hype|After the Agent Hype: Traditional SaaS Is Dead; AI-Native Keeps the Seat]]
