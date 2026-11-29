---
title: 'How I AI：OpenClaw 高管版——自动化每个 1% 烦恼'
description: 'Innovaccer CTO 在家用 Mac Mini 跑 OpenClaw 助手 Jarvis，自动化审批、订餐、语音催办与家居，并拆解保险栓与成本账。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-lenny-openclaw-executives-1pct.jpg'
tags: ['Agent', '创业', '产品']
lang: zh
translationKey: 'lenny-openclaw-executives-1pct'
---

来源：[OpenClaw for executives: Automate every 1% annoyance](https://www.lennysnewsletter.com/p/openclaw-for-executives-automate)（Lenny's Newsletter / How I AI · Claire Vo × Ankit Maheshwari）· [YouTube](https://www.youtube.com/watch?v=DuYVOYsoJcw)

2026 年末，How I AI 又把镜头对准了 OpenClaw。这期嘉宾并非折腾玩具的极客，而是 Innovaccer 的 CTO Ankit Maheshwari。他在旧金山家里的 Mac Mini 上跑着一个叫 Jarvis 的助手，起点是消掉自己这个「审批瓶颈」，后来一路扩展到订餐、打电话催促 Slack 不回消息的人、和餐厅谈判，甚至控制空调和电梯。

## 为什么还在用 OpenClaw

![审批与高管细节控](../../assets/inline-lenny-openclaw-executives-1pct-01.jpg)

Ankit 给出的理由很直接：**控制权**。他需要一套能托管密码和私钥、真正替自己去点按钮执行的系统，而不想面对云端产品一遍遍回绝「我没有权限」。他的主交互入口放在 WhatsApp，算力机器就是摆在旧金山家里的那台 Mac Mini。

建这套系统时，他刻意没走当时很多博客推荐的路：用 Codex 或 Claude Code 去搭、去遥控 OpenClaw。Claire 说她自己曾经让 Codex 去跑 OpenClaw，乱得不行。他的做法更简单，主界面就是 OpenClaw 的 operator（操作员界面）和普通的 TUI（终端界面）。

整件事的起点，是团队抱怨他卡流程，简历全堆在他这一关。于是他交给 Jarvis 的第一份工作，就是每四小时跑一次 cron（定时任务）扫描待审批事项，汇总候选人的履历路径和他人反馈，还能顺手追问 GitHub 记录与过往经历。紧接着是差旅审批：差旅工具 Navan 很少发邮件提醒，同事只能在 Slack 里反复催批，他干脆也交给了 Agent。Claire 在访谈里一语点破，这类 Agent 其实是在**合法化高管的细节控**——招了谁、为什么招、钱花在哪，管理层本来就该看得清清楚楚。

## Soul、子代理，以及人设串台

场景一多，单一助手很快就撑不住了。在主 `soul.md`（角色设定）之外，他又按场景拆出多个 soul：点餐时表现得像健康教练，处理邮件时负责分流（必须马上回、大多是知会可以等、稍后再提醒），此外还有专门的 CTO 摘要（digest）。主 soul 负责把事情路由到对应的人设，而不是让一个全局 Agent 同时扮演所有角色。

```mermaid
flowchart TD
  W["WhatsApp"] --> M["主 soul：路由、保险栓"]
  M --> F["点餐：健康教练人设"]
  M --> E["邮件：马上回 / 可以等 / 稍后提醒"]
  M --> D["CTO 摘要"]
  M --> V["语音子代理"]
  V --> B["Bland：给不回 Slack 的人打电话"]
  M --> R["浏览器会话：审批、订位"]
  M --> H["家居：判断到家时间，开空调、叫电梯"]
```

语音能力一开始直接塞在主脑里，结果餐厅订位、催促同事和外呼沟通几种人设互相打架，幻觉非常严重。后来他把语音拆成**独立的语音子代理**——早期用 ElevenLabs 搭配 Twilio，现在多用 Bland——稳定性立刻好了很多。

整体架构上他刻意保持克制，尽量少用 Codex 去「遥控」OpenClaw。WhatsApp 对话、定时任务和浏览器会话的权限彼此隔离，只有确认安全边界到位、自己觉得放心时，才开放密码和登录态。

## 生活侧：订餐、谈判、家居

工作流跑顺之后，Jarvis 顺理成章接管了他的日常琐事。旧金山办公室的 DoorDash Meal Manager 每天 10:00 截单。他老是错过，是因为早上都在开会，中饭就没了。Jarvis 记住的不只是素食，还有他什么时候想吃印度菜、什么时候想吃得健康一点。它会在 9:30 发消息确认；如果没收到回复，就直接自动下单。有一次点印度菜只点了咖喱、忘了配饼，被他骂了一顿。挨过这一次之后，它自己去查了：有些套餐本身就带饼，那种情况就不再另点一份。

订餐厅时，浏览器会话负责在线订位，语音子代理甚至被要求去学谈判话术，比如拿十周年纪念日为理由争取更好的座位。智能家居则是通过逆向协议打通的：系统结合 WhatsApp 和 Android Auto 判断他的到家时间，提前打开空调，连电梯也能预先叫好。Ankit 把自己的原则总结成一句话：**只要带来哪怕 1% 的烦躁，就把它自动化。**

## 飞行中测出的保险栓

![智能家居与微烦自动化](../../assets/inline-lenny-openclaw-executives-1pct-02.jpg)

权限放开得越彻底，边界测试就越关键。有一次他在飞行或睡觉途中联系不上，团队的差旅申请眼看要过期，Jarvis **直接自动批准**了，并在事后汇报：「已经按你平时的标准核对过，在预算范围内，且属于关键客户行程。」

差旅申请面临过期风险，适合配一套超时自动执行机制；但招聘这类不可逆决策，就必须明确写进 **never-do（绝不自动执行）** 清单。他自己的分法就两句：有些事可以做，有些事永远不要做。如果没有这些保险栓，把密码和浏览器会话交给 Agent 只会变成隐患。

```mermaid
flowchart TD
  A["人联系不上，事项快过期"] --> B{"这件事可逆吗？"}
  B -->|"差旅：在预算内，而且是关键客户行程"| C["按平时的标准自动批准，事后汇报"]
  B -->|"招聘这类不可逆决定"| D["写进 never-do，绝不自动执行"]
```

## 成本：前沿模型与本地 Flash 的分工

这套系统跑下来并不便宜。Jarvis 的主路径消耗 Anthropic 模型，开销大约在 **每月 500–600 美元**。访谈里他说另一台 Mac Mini 上跑的是 GLM 5.2 Flash；节目介绍写的则是拿 GLM 5.3 Flash 做压力测试（约 230k 上下文窗口）。本地模型用来做摘要、生成每日 digest、定时扫邮件，或者触发 Bland 拨打电话都够用，因为打电话本身不是它的主任务，它只是去叫 Bland。但只要涉及**截屏读浏览器页面、再决定下一步点击什么**，Flash 就会崩掉。

在企业侧，他同样押注开源模型，原因很现实：医疗场景里，不可能给每一位患者都长期挂上最贵的前沿模型。至于他平时怎么给 Jarvis 提反馈？语气偏刻薄，像训新人一样直接说「这事我说过五遍了」。

## 可以带走的清单

1. **先消瓶颈，再扩场景。** 从最卡人的审批切入，再顺着延伸到订餐、语音外呼和家居控制。
2. **子代理按人设和工具切分。** 别让同一个大脑同时扮演所有角色。
3. **确认机制搭配超时自执行。** 既保留人在回路里的把关，也避免人没看消息就耽误事或饿肚子。
4. **把 never-do 规则写死。** 能自动批差旅，绝不等于能自动批招聘。
5. **贵模型只留给难活。** 复杂的浏览器操作交给强模型，摘要和常规整理扔给本地模型。
6. **维护一份 1% 烦恼清单。** 日常里的微小摩擦，本身就是最好的自动化待办（backlog）。

这不是「OpenClaw 又火了」的鸡汤，而是一张**高管个人操作系统**的真实样板：信任边界、成本分层和场景扩散路径都交代得很清楚。如果你也在养自己的 Jarvis，不妨顺手对照一下自己的保险栓和账单。

## 相关文章

- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots：软文为什么好用]]
- [[ai-agents-in-daily-life-real-demand|日常里的 Agent 真实需求]]
- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[v2ex-ai-side-income|有多少人靠 AI 赚到工作以外的钱]]
