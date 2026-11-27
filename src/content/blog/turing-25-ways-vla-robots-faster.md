---
title: 'TuringPost：25 种让 VLA 机器人更快的方法'
description: '延迟丢在模型内、动作生成、块间等待、跨设备四段。更快推理≠更快反应≠更短任务；按瓶颈选 RTC、缓存、OFT、边缘拆分。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-turing-25-ways-vla-robots-faster.jpg'
tags: ['Agent', '工程', '产品']
lang: zh
translationKey: 'turing-25-ways-vla-robots-faster'
---

来源：[25 Ways to Make VLA Robots Faster](https://www.turingpost.com/p/ways-to-make-vla-robots-faster)（Turing Post · Alyona Vert. · 2026-11-22）

手臂伸到一半，目标挪了——等下一包动作回来时，当初那帧相机已经过期。VLA 慢，不全是「模型算得慢」；很多时候是机器人在**等**模型。TuringPost 把 25 种加速法按丢时间的位置归了四类。

## 先分清三种「快」

![动态抓取与过期观测](../../assets/inline-turing-25-ways-vla-robots-faster-01.jpg)

- **更快推理**：单次模型调用更短  
- **更快反应**：新鲜观测更早改变运动  
- **更短任务**：单位时间完成更多任务（路径更快、少停顿）

三者不是一回事。VLALagBench 显示：有的动态目标任务加 **100 ms** 延迟，成功率近乎腰斩；异步执行能救一部分，也可能带来更多推理请求。

## A. 模型内部（1–6）：少做视觉与重复功

APS-VLA 学该留哪些视觉 token（约 137→93 ms，成功率几乎持平）。ActPrune 用上一动作块决定编码哪些 patch——OpenVLA-OFT 可到 1.61×，π0.5 却几乎不涨（流式动作头仍吃算力）。EfficientVLA 剪层+token+缓存约 1.93×。**VLA-Cache** 跨帧复用视觉 KV，免训，CUDA 最高约 1.7×。QuantVLA 主打显存；SmolVLA 直接上小骨干（~450M、每图 64 token）。

## B. 还在动时（7–14）：重叠执行比再砍 FLOP 更值钱

RTC：下一块推理与当前执行重叠，固定已承诺前缀——模型调用本身甚至可变慢，任务仍更快，因为少停。TT-RTC 把承诺动作写进训练，推理更省。DASH 让慢骨干与快动作头分时钟，大骨干下仍可约 20 Hz。PTS 沿同路径走更快。VLASH 按「推理结束时手臂会在哪」训练时间偏移；A2C2 用小校正头吃最新观测。

## C. 生成动作（15–20）：少步、并行、先出「现在就要」的

![云边拆分与调度](../../assets/inline-turing-25-ways-vla-robots-faster-02.jpg)

Zora 用相似轨迹检索草稿；VSpark 做推测解码。OpenVLA-OFT 并行出连续动作块，吞吐可到约 26× 量级。SnapFlow 把多步 flow 蒸馏成一步——比「硬砍成 1 步」更保成功率。FlashVLA 流式缓冲，实机 ≥30 Hz。提醒：FAST 训练快 ≠ 推理快；部分 flow VLA 本来就能单步采样，**先试简单基线再上蒸馏**。

## D. 机 ↔ 云（21–25）：少往返、会调度

ULAP 本地小模型填缝，远程调用可少 70%+。Robion 给共享 GPU 做跨阶段重叠与截止优先。Handover 本地优先、失败再上云——短任务省请求，Long 套件成功率可能大掉。CloudEdgeVLA 本地控制 + 略旧的云端语义特征；ComVLA 按带宽选送视觉 token。

## 可拿走的顺序

1. **定位四段瓶颈**（模型内 / 生成 / 块间 / 网络）  
2. **先上免训或编排**：缓存、异步 RTC、单步 flow 基线  
3. **再上蒸馏、检索、边缘拆分**  
4. **一起报三数**：观测→用到该观测的动作时延、总任务时间、成功率（远端加网络尾延迟）

编排重叠往往比再砍 10% FLOP 更值钱——和软件 Agent 里「别让用户干等」是同一类问题。

## 相关文章

- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[lenny-openclaw-executives-1pct|How I AI：OpenClaw 高管版]]
- [[ai-agents-in-daily-life-real-demand|日常里的 Agent 真实需求]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots 软文]]
