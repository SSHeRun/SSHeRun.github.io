---
title: 'TuringPost: 25 Ways to Make VLA Robots Faster'
description: '25 ways to speed up VLA robots across four bottlenecks: model internals, action generation, chunk gaps, and device hops. Match each fix to the bottleneck.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-turing-25-ways-vla-robots-faster-en.jpg'
tags: ['Agent', '工程', '产品']
lang: en
translationKey: 'turing-25-ways-vla-robots-faster'
---

Source: [25 Ways to Make VLA Robots Faster](https://www.turingpost.com/p/ways-to-make-vla-robots-faster) (Turing Post · Alyona Vert. · 2026-11-22)

Mid-reach, the target shifts—and by the time the next action chunk comes back, the camera frame it was computed from is already stale. When a VLA (vision-language-action) robot feels sluggish, the model itself is only part of the story; often the robot is simply **waiting** on the model. TuringPost groups 25 acceleration methods into four buckets based on where time actually disappears.

## Three kinds of “fast”

![Dynamic grasp and stale observations](../../assets/inline-turing-25-ways-vla-robots-faster-01.jpg)

Before optimizing anything, separate three metrics that are easy to conflate:

- **Faster inference** means each individual model call finishes sooner.
- **Faster reaction** means fresh observations change the robot’s motion earlier.
- **Shorter tasks** mean completing more work per unit time through faster paths and fewer pauses.

Those three are not the same thing. On VLALagBench, adding **100 ms** of delay to certain moving-target tasks nearly cuts success in half. Asynchronous execution recovers some of that drop, though it can also generate more inference requests.

## A. Inside the model (1–6)

The first group trims compute inside the model itself. APS-VLA learns which visual tokens to keep, dropping latency from around 137 ms to 93 ms while holding success roughly flat. ActPrune uses the previous action chunk to prune image patches, reaching up to 1.61× on OpenVLA-OFT while barely moving π0.5 because its streaming action head still dominates compute. EfficientVLA prunes layers, tokens, and caches together for roughly 1.93×. **VLA-Cache** reuses visual KV (key-value) caches across frames without retraining, reaching up to roughly 1.7× on CUDA. QuantVLA focuses mainly on shrinking memory, whereas SmolVLA starts from a small backbone of about 450M parameters and 64 tokens per image.

## B. While moving (7–14): overlap beats another 10% FLOP

Even fast single calls stall out if the arm pauses between action chunks. RTC overlaps the next inference call with ongoing execution while freezing the committed prefix—even if the model call itself slows down slightly, the task finishes faster because the arm stops less. TT-RTC bakes committed actions directly into training to save compute at inference. DASH decouples the slow backbone and fast action head onto separate clocks, keeping control around 20 Hz across backbone sizes. PTS moves faster along the same trajectory, VLASH trains with time offsets for where the arm will be when inference returns, and A2C2 adds a small correction head that reads fresh observations.

## C. Action generation (15–20)

![Cloud–edge split and scheduling](../../assets/inline-turing-25-ways-vla-robots-faster-02.jpg)

The third bottleneck sits inside action decoding. Zora retrieves similar trajectories as drafts, while VSpark applies speculative decoding. OpenVLA-OFT predicts continuous action chunks in parallel for roughly 26× throughput. SnapFlow distills multi-step flow down to a single step, holding success better than naively sampling once. FlashVLA streams buffered chunks at ≥30 Hz on real hardware. Two cautions apply here: FAST’s training speed does not automatically translate into faster inference, and some flow VLAs already tolerate single-step sampling—**test the simple baseline before reaching for distillation**.

## D. Between robot and server (21–25)

Once inference moves off the robot, round trips and shared-GPU contention take over. ULAP fills gaps with a local predictor, cutting remote calls by 70%+. Robion overlaps vision-language and action stages across requests on shared GPUs and prioritizes near-deadline work. Handover tries local execution first and escalates to the cloud on failure, cutting requests sharply on short suites while risking steep success drops on Long suites. CloudEdgeVLA keeps control local while feeding slightly stale cloud semantics, and ComVLA adapts to bandwidth by sending a selected subset of visual tokens.

## Steal this order

Putting these methods into practice works best in four steps:

1. **Locate the four buckets**—measure whether time is lost inside the model, during action generation, in inter-chunk gaps, or across network hops.
2. **Start with training-free or orchestration wins**, such as cache reuse, async RTC, and a one-step flow baseline.
3. **Layer on heavier changes next**, including distillation, trajectory retrieval, or edge-cloud splitting.
4. **Report three numbers together**: latency from an observation to the action that uses it, total task time, and success rate—plus network tail latency whenever inference runs remotely.

Overlapping execution cleanly often pays off more than shaving another slice of FLOPs (floating-point operations)—the same principle behind keeping software agents from leaving users waiting.

## Related posts

- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[lenny-openclaw-executives-1pct|How I AI: OpenClaw for executives]]
- [[ai-agents-in-daily-life-real-demand|Real Agent demand in daily life]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
