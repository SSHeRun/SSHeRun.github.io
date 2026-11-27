---
title: 'TuringPost: 25 Ways to Make VLA Robots Faster'
description: 'Latency hides in the model, action generation, gaps between chunks, and device hops. Faster inference ≠ faster reaction ≠ shorter tasks—pick RTC, cache, OFT, or edge split by bottleneck.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-turing-25-ways-vla-robots-faster-en.jpg'
tags: ['Agent', '工程', '产品']
lang: en
translationKey: 'turing-25-ways-vla-robots-faster'
---

Source: [25 Ways to Make VLA Robots Faster](https://www.turingpost.com/p/ways-to-make-vla-robots-faster) (Turing Post · Alyona Vert. · 2026-11-22)

Mid-reach, the target moves—and the camera frame your next action chunk was built on is already stale. VLA slowness is not only “the model is slow”; often the robot is **waiting** on the model. TuringPost buckets 25 speedups by where time disappears.

## Three kinds of “fast”

![Dynamic grasp and stale observations](../../assets/inline-turing-25-ways-vla-robots-faster-01.jpg)

- **Faster inference** — a shorter model call  
- **Faster reaction** — fresh observations change motion sooner  
- **Shorter tasks** — more completed work per unit time (path speed, fewer stops)

They are not the same. VLALagBench: on some moving-target tasks, **100 ms** of delay nearly halves success. Async recovers some loss—and can mean more inference requests.

## A. Inside the model (1–6)

APS-VLA learns which visual tokens to keep (~137→93 ms, success roughly flat). ActPrune drops patches from the last action chunk—OpenVLA-OFT up to 1.61×, π0.5 barely moves. EfficientVLA prunes layers/tokens/caches (~1.93×). **VLA-Cache** reuses visual KV across frames, no training, up to ~1.7× CUDA. QuantVLA mainly shrinks memory; SmolVLA starts small (~450M, 64 tokens/image).

## B. While moving (7–14): overlap beats another 10% FLOP

RTC overlaps the next prediction with current execution and freezes the committed prefix—the call can get slower while tasks finish faster because the arm stops less. TT-RTC bakes that into training. DASH runs backbone and action head on separate clocks (~20 Hz across sizes). PTS speeds along the same path. VLASH trains for where the arm will be when inference returns; A2C2 corrects with a small head on fresh observations.

## C. Action generation (15–20)

![Cloud–edge split and scheduling](../../assets/inline-turing-25-ways-vla-robots-faster-02.jpg)

Zora retrieves trajectory drafts; VSpark does speculative decoding. OpenVLA-OFT predicts continuous chunks in parallel (~26× throughput class). SnapFlow distills multi-step flow to one step—better success than naively sampling once. FlashVLA streams buffered chunks at ≥30 Hz in the wild. Caveat: FAST’s training win ≠ inference win; some flow VLAs already tolerate one-step sampling—**try the simple baseline before distillation**.

## D. Robot ↔ server (21–25)

ULAP fills gaps with a local predictor (−70%+ remote calls). Robion overlaps VL/action stages across requests and prioritizes near-deadline work. Handover tries local first—great request cuts on short suites, painful success drops on Long. CloudEdgeVLA keeps control local with slightly stale cloud semantics; ComVLA ships a bandwidth-limited token subset.

## Steal this order

1. **Locate the four buckets** (model / generate / inter-chunk / network)  
2. **Start with no-train or orchestration**: cache, async RTC, one-step flow  
3. **Then** distill, retrieve, edge-split  
4. **Report three numbers together**: observation→action-that-uses-it, task time, success (plus network tails when remote)

Overlapping execution often beats shaving FLOPs—the same lesson as software agents that shouldn’t leave the user waiting.

## Related posts

- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[lenny-openclaw-executives-1pct|How I AI: OpenClaw for executives]]
- [[ai-agents-in-daily-life-real-demand|Real Agent demand in daily life]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
