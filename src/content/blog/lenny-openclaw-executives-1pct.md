---
title: 'How I AI：OpenClaw 高管版——自动化每个 1% 烦恼'
description: 'Innovaccer CTO Ankit 把 Jarvis 跑在家里 Mac Mini：审批瓶颈→订餐→语音催办→智能家居；soul 子代理与飞行中保险栓；Anthropic 月费对上本地 GLM。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-lenny-openclaw-executives-1pct.jpg'
tags: ['Agent', '创业', '产品']
lang: zh
translationKey: 'lenny-openclaw-executives-1pct'
---

来源：[OpenClaw for executives: Automate every 1% annoyance](https://www.lennysnewsletter.com/p/openclaw-for-executives-automate)（Lenny's Newsletter / How I AI · Claire Vo × Ankit Maheshwari）· [YouTube](https://www.youtube.com/watch?v=DuYVOYsoJcw)

2026 年末，How I AI 又把镜头对准 OpenClaw。嘉宾不是玩具玩家，而是 Innovaccer CTO：家里一台 Mac Mini 跑着叫 Jarvis 的助手——从消掉自己这个「审批瓶颈」开始，一路吃到订餐、打电话催 Slack 不回的人、餐厅谈判、空调和电梯。

## 为何还在用 OpenClaw

![审批与高管细节控](../../assets/inline-lenny-openclaw-executives-1pct-01.jpg)

Ankit 的理由很硬：**控制权**。他要的是能拿密码、私钥，真正去点按钮的系统，而不是云产品一遍遍「我没权限」。主界面走 WhatsApp；工作机在旧金山家里的 Mac Mini。

起点是团队抱怨他卡流程：简历堆在他这一关。他给 Jarvis 的第一份工——每四小时 cron 扫待批，汇总履历路径与他人反馈，还能追问 GitHub 与经历。接着是差旅：Navan 不怎么发邮件提醒，同事只能 Slack 催批，于是差旅审批也交给 agent。Claire 点破：这类 agent 其实是在**合法化高管的细节控**——谁招、为什么招、钱花在哪，本来就该看得见。

## Soul、子代理，以及人设串台

主 soul.md 之外，他拆出多个 soul：点餐侧像健康教练、邮件分流（该回 / 可等 / 稍后提醒）、CTO digest。语音一开始塞进主脑，结果餐厅订位、催同事、外呼人设互相抢——幻觉严重。拆成**独立语音子代理**（早期 ElevenLabs + Twilio，现多用 Bland）后稳定很多。

架构选择刻意简单：少用 Codex「遥控」OpenClaw；WhatsApp 对话、cron、浏览器会话分权限，舒服才给密码/开会话。

## 生活侧：订餐、谈判、家居

SF 办公室 DoorDash Meal Manager 每天 10:00 截止。Jarvis 学他的素食偏好，9:30 先确认；不回就自订。印餐忘记配饼会被「训」一次，下次连「这道菜自带饼」都会查。

浏览器负责订位；语音侧甚至被要求学谈判话术——比如用十周年要好桌。智能家居是逆向协议：根据 WhatsApp + Android Auto 判断到家时间预开空调；电梯也能预叫。口号就一句：**只要 1% 烦，就自动化。**

## 飞行中测出的保险栓

![智能家居与微烦自动化](../../assets/inline-lenny-openclaw-executives-1pct-02.jpg)

他在飞行或睡觉联系不上时，团队差旅申请快过期——agent **自动批准**，并回报「按你平时标准查过、在预算内、客户关键行程」。差旅可以有超时自执行；招聘等场景则要写进 **never-do**。没有保险丝，密码与会话权限就是风险。

## 成本：Opus 级 vs 本地 Flash

Jarvis 主路径烧 Anthropic，大约 **每月 500–600 美元**。另一台 Mini 跑 GLM 5.2/5.3 Flash（约 230k 上下文）：摘要、digest、定时扫邮件、触发 Bland 打电话都还行；**需要截图读浏览器再决定下一步时就崩**。企业侧他也押开源模型——医疗场景不可能给每个患者都上前沿模型。

对 Jarvis 的反馈？偏刻薄，像训新人：「这事我说过五遍了。」

## 可拿走的清单

1. **先消瓶颈，再扩场景**——审批 → 订餐 → 语音 → 家居。
2. **子代理按人设/工具切**——别让一个大脑演所有角色。
3. **确认 + 超时自执行**——人在环与「别饿死」并存。
4. **never-do 写死**——能批差旅 ≠ 能批招聘。
5. **贵模型只干难活**——浏览器留给强模型，摘要扔本地。
6. **1% 烦恼清单**——微烦就是 backlog。

这不是「OpenClaw 又火了」的鸡汤，而是一张**高管个人操作系统**样板：信任边界、成本分层、场景多米诺写得很清楚。若你也在养自家 Jarvis，值得对照自己的保险丝与账单。

## 相关文章

- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots：软文为什么好用]]
- [[ai-agents-in-daily-life-real-demand|日常里的 Agent 真实需求]]
- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[v2ex-ai-side-income|有多少人靠 AI 赚到工作以外的钱]]
