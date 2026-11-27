---
title: '让编程 Agent 用浏览器验证工作：有浏览器 ≠ 会验证'
description: 'Playwright 反馈环：明确预期、真交互断言、查 console/网络、失败再改。完工标准是有证据的行为正确，不是代码改完。'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-jcg-coding-agents-browser-verify.jpg'
tags: ['Agent', '工程', '工具']
lang: zh
translationKey: 'jcg-coding-agents-browser-verify'
---

来源：[How to Make Coding Agents Verify Their Work in a Browser](https://www.javacodegeeks.com/how-to-make-coding-agents-verify-their-work-in-a-browser.html)（Java Code Geeks · Yatin B. · 2026-11-26）

编程 Agent 越来越会改代码，也越来越会「宣布完成」。缺的往往不是浏览器权限，而是**可重复的验证责任**。

## 只有浏览器为什么不够

![登录页与真实用户路径](../../assets/inline-jcg-coding-agents-browser-verify-01.jpg)

能打开页面、填表、点按钮，不等于功能对。登录跳转了，认证是否成功？Save 弹出成功 toast，数据是否落库？页面看起来正常，console 是否已有 JS 异常、网络是否 4xx/5xx、是否在吃缓存？

文章拆成三刀：

1. **交互 ≠ 正确**——要有显式验收标准（状态码、刷新后数据仍在等）。  
2. **肉眼漏隐藏错误**——查 console、失败请求、异常导航、异步失败。  
3. **需要可重复清单**——结账流逐步断言，禁止「随便点点就完工」。

## 工作流：实现 ↔ 验证反馈环

理解预期 → 改代码 → 起本地服务 → 自动化打开 → 逐步验证 → 查失败 → 修再测。验证不是收尾仪式，而是贯穿全过程的反馈。

## Playwright 最小示范

![实现-测试-修复循环](../../assets/inline-jcg-coding-agents-browser-verify-02.jpg)

配置里用 `webServer` 拉起 `npm run dev`；测试监听 `pageerror`，走登录 → 断言 dashboard URL/标题 → `browserErrors` 必须为空。失败时保留 `trace` 与截图，给 Agent 下一轮证据。

更关键的是**项目级 DoD**：起应用、跑相关 Playwright、查错误与网络、失败则修再跑；环境依赖不足要报限制，禁止假装验证成功。

边界也要写清：只测相关变更；区分应用缺陷与环境失败；用测试账号，勿碰生产会话。

## 可拿走

1. 把「浏览器证据 + 测试绿」写进 AGENTS/SKILL，而不是口头提醒。  
2. 断言优先于「截图看起来对」。  
3. failure artifacts 喂下一轮，形成闭环。  
4. 防「为了绿乱改无关代码」。

原则很短：**改代码 ≠ 完工；要有运行中应用的证据。**

## 相关文章

- [[hf-training-swarms-part1|HF：训多 Agent 学会沟通]]
- [[worse-together-multi-agent|多 Agent 越帮越忙]]
- [[lenny-openclaw-executives-1pct|OpenClaw 高管版]]
- [[tns-openclaw-year-one-vincent-koc|OpenClaw 一周年访谈]]
