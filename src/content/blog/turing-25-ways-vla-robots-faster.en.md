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

Those three are not the same thing. On VLALagBench, adding **100 ms** of delay to certain moving-target tasks nearly cuts success in half. Other tasks were less sensitive. Asynchronous execution recovers some of that drop, though it can also generate more inference requests.

The 25 methods split into four groups by where the main saving shows up. Several change more than one part of the pipeline, so each is filed under its primary gain:

```mermaid
flowchart TD
  A["The arm is waiting"] --> B{"Where is the time going?"}
  B -->|"A single model call"| C["Inside the model · 6 methods<br/>less vision, reused caches, a smaller backbone"]
  B -->|"Pauses between action chunks"| D["While moving · 8 methods<br/>overlap inference with motion, predict where the arm will be"]
  B -->|"Actions still generated one by one"| E["Action generation · 6 methods<br/>fewer steps, parallel decoding, release what is needed now"]
  B -->|"Network round trips or a server queue"| F["Robot and server · 5 methods<br/>fill gaps locally, schedule by deadline"]
```

## A. Inside the model (1–6)

The first group trims compute inside the model itself. APS-VLA learns which visual tokens to keep without changing the VLA backbone. Across five physical tasks on two dual-arm platforms, average policy inference fell from around 137 ms to 93 ms (137.25 ms to 93.25 ms exactly), with 61% success versus 60%. The extra predictor that learns which tokens help forecast the next view is removed at deployment. ActPrune uses the previous action chunk to prune image patches. On LIBERO, at 25% token retention, OpenVLA-OFT ran 1.61× faster; π0.5 reached only 1.03× despite a 38% FLOP cut, because its flow-based action head still has work to do. EfficientVLA prunes layers, tokens, and caches together: on CogACT in SIMPLER, the authors measured 1.93× on an NVIDIA A40, with average success down 0.6 percentage points. **VLA-Cache** reuses visual KV (key-value) caches across frames without retraining, up to roughly 1.7× faster CUDA inference, while control frequency rose only 15%—those are different clocks. QuantVLA is a memory result: in its π0.5 W4A8 configuration, the language backbone and action transformer dropped from 4.27 GB to 1.28 GB, with attention projections kept in floating point. Whether that also saves time depends on the kernels and hardware. SmolVLA starts from a small backbone of about 450M parameters and 64 tokens per image.

## B. While moving (7–14): overlap beats another 10% FLOP

Even fast single calls stall out if the arm pauses between action chunks. RTC overlaps the next inference call with ongoing execution while freezing the committed prefix. In the authors' physical π0.5 experiments, the model call itself went from 76 ms to 97 ms before network overhead, and the robot still made faster task progress because it did not stop for every new chunk. TT-RTC bakes committed actions into training, so inference no longer needs the original guidance step. On a remote H100 with π0.6, mean end-to-end latency was 108 ms versus 135 ms for inference-time RTC, with similar task success and duration. The delay range used in training matters a lot when you move the method to another setup.

DASH decouples the slow backbone and fast action head onto separate clocks. In latency-aware RoboTwin simulation it held 20 Hz across 0.8B to 8B backbones, while the synchronous version fell from 9.7 Hz to 4.1 Hz over the same range. PTS moves faster along the same path and keeps the normal pace during gripper movements. With the same one-step decoder, it raised completed-task throughput by 28% for π0.5 and 38% for SmolVLA versus normal-speed asynchronous execution. VLASH trains with a time offset for where the arm will be when inference returns. On an H100 both setups took 23.2 ms per call; with a 500 ms action chunk, the authors calculated a worst-case reaction delay of 46.4 ms for VLASH versus 546.4 ms for synchronous execution. A2C2 adds a small correction head that reads fresh observations while a slower base policy supplies the plan. On simulated LIBERO Spatial, with a 40-step executed horizon and a 10-step injected delay, success rose from 64.4% to 84.2% versus asynchronous execution.

Two methods in this group are easy to miss. SR-VLA starts the next VLA call before the next camera frame arrives, predicts what the camera and sensors will see, then keeps the chunk or selectively updates the attention cache once the real inputs land. In simulated LIBERO, π0.5's average wait per query fell from 128 ms to 48 ms—the wait left after overlapping work, not the duration of the whole call. RAVEL keeps future actions at different stages of denoising, so releasing the next action takes one more step rather than a full restart. In a synchronous simulation where the simulator pauses during inference, median time from observation to the first available π0.5 action fell from 272.86 ms to 93.45 ms on one RTX 4090. That measures when an action becomes available, not physical reaction time.

## C. Action generation (15–20)

![Cloud–edge split and scheduling](../../assets/inline-turing-25-ways-vla-robots-faster-02.jpg)

The third bottleneck sits inside action decoding. Zora looks up what happened next in similar past trajectories instead of training a second draft model. The software-only path reached up to 3.4× in NVIDIA Thor tests; the 7.6× figure includes a proposed hardware accelerator evaluated only in simulation. VSpark lets a draft model suggest several action tokens for the main model to check together, and offers predictions from rejected branches again under a corrected prefix. Across four autoregressive VLAs on LIBERO, average decoding speedups ranged from 1.28× to 2.10× versus token-by-token decoding. UAD releases the early part of a chunk after fewer denoising steps and keeps refining the tail while the robot starts moving. With SmolVLA in LIBERO-Plus, average action-availability latency fell from 21.6 ms to 11.4 ms, and average success rose from 35.3% to 36.5%.

OpenVLA originally spells out actions one token at a time. OFT fine-tunes it to predict a continuous chunk in one forward pass. In the single-image LIBERO comparison, parallel decoding plus continuous L1 regression raised action-generation throughput 26× and cut latency from 239.6 ms to 72.9 ms. With an added wrist camera and proprioception, the final configuration reached 71.4 actions per second at 112 ms. One call now produces several actions, so the gain per action is much larger than the gain per call. SnapFlow distills multi-step flow into one step. On LIBERO, the one-step π0.5 scored 98.75% versus 97.75% for its ten-step teacher, at about 3.3× lower batch-one model latency. Simply running the original π0.5 with one denoising step already gave 3.4×, but success fell to 96.75%; SnapFlow brought it back to 98.75% at roughly the same speed. Ten action-head evaluations becoming one does not make image processing ten times faster. FlashVLA sustained at least 30 Hz on a single GPU in a real-world deployment, and that figure excludes the time to fill the buffer.

Two cautions apply here. FAST fits an action chunk into fewer tokens, but its headline 5× was a training result, and π0-FAST still runs slower at inference than flow-matching π0. The authors of When One Step Is Enough also found that some well-trained flow VLAs already handle one-step sampling fairly well—**test the simple baseline before reaching for distillation**.

## D. Between robot and server (21–25)

Once inference moves off the robot, round trips and shared-GPU contention take over. A remote GPU can run the model faster and still make the robot wait longer.

ULAP fills the gaps with a small local model that predicts complete action chunks from fresh camera frames, robot state, and recent actions, without hidden states from the remote model. On a physical SO-101 glue-stick task it cut remote calls per successful episode by 70–72%, with no observed drop in success. That figure counts calls, not wall-clock task time. Robion overlaps the vision-language stage of one batch with the action stage of another and prioritizes requests closest to their deadlines. In a serving experiment, four GPUs served up to 64 simulated robots across eight models while meeting 98% of request deadlines. That measures serving capacity.

Handover gives a small on-robot policy the first shot and lets a failure predictor escalate the episode to a larger server model. On three simulated LIBERO suites, SmolVLA with a π0.5 handover made 49–77% fewer server requests than server-only control, with success 2–4 percentage points lower. LIBERO-Long was much less forgiving: handover reached 63.6% versus 93.2% for server-only control, and cut server requests by only 34%. The 49–77% reduction applies to the other three suites.

CloudEdgeVLA splits one policy across devices. The local action head uses a fresh image plus the latest semantic features it has received from the cloud, even if those features are a little old. In a small physical test with a Franka arm and one second of added round-trip delay, it put a toy bear into a box in 7 of 10 trials where the box moved mid-reach; VLASH got 0 of 10 in that setup. The takeaway is about that division of work, not a guarantee that stale features always suffice. ComVLA runs vision locally, then selects which visual tokens to send based on the communication budget. At 32 tokens it reached 95.4% average success on LIBERO, compared with 96.9% for the 512-token OpenVLA-OFT model. Inside ComVLA, cutting the token budget reduced transmission and FLOPs, but compute latency stayed around 42–43 ms, still about 22% below the full baseline's 54.8 ms. These figures exclude network transmission time.

## Steal this order

Putting these methods into practice works best in four steps:

1. **Locate the four buckets**—measure whether time is lost inside the model, during action generation, in inter-chunk gaps, or across network hops.
2. **Start with training-free or orchestration wins**, such as cache reuse, async RTC, and a one-step flow baseline.
3. **Layer on heavier changes next**, including distillation, trajectory retrieval, or edge-cloud splitting.
4. **Report three numbers together**: latency from an observation to the action that uses it, total task time, and success rate. For a remote setup, include the network conditions and the slow requests, not just the average. Note the hardware, the action-chunk length, and the execution mode.

VLA-Triage looks at the other end: where inference time goes across seven VLAs and four GPU families. It is useful when deciding whether pruning, quantization, compilation, or CUDA graphs will help on the hardware you actually use. A technique that helps on its own may add little once another optimization is already in place.

Overlapping execution cleanly often pays off more than shaving another slice of FLOPs (floating-point operations)—the same principle behind keeping software agents from leaving users waiting.

## Related posts

- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[lenny-openclaw-executives-1pct|How I AI: OpenClaw for executives]]
- [[ai-agents-in-daily-life-real-demand|Real Agent demand in daily life]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
