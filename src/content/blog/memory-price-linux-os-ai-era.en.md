---
title: 'Will pricier RAM push people to Linux? Where each OS goes with AI'
description: 'Windows used 4 to 6GB more than Linux in one test. Most of 95 replies said that will not lift Linux. Pricier RAM pushes vendors to slim down.'
pubDate: '2026-10-14'
heroImage: '../../assets/cover-memory-price-linux-os-ai-era-en.jpg'
tags: ['Windows', '开源', 'LLM']
lang: en
translationKey: 'memory-price-linux-os-ai-era'
---

> Source discussion: [Will ever-pricier RAM raise Linux adoption?](https://www.v2ex.com/t/1247772) (V2EX, 97 replies)

During a holiday, a user on V2EX dual-booted an old laptop with Windows 10 and Fedora, and compared them. Idle after boot, Windows used 9GB of RAM. Linux used 5GB. During normal work, with WPS Office, 60-plus browser tabs, QQ, WeChat, and a proxy, Windows often sat at 13 to 15GB. Linux peaked at 9GB.

The conclusion seemed obvious. With 16GB, Windows needs an upgrade, and Linux does not. As RAM gets pricier, upgrading later, or not at all, is better. **Will Linux desktop adoption rise as a result?**

There are two layers here. The first is the question in the post. Will rising memory prices push people to Linux? The second is bigger. AI is making memory more expensive, and it also demands more of it. How will operating systems change in that world?

## The comments: mostly no, and many doubt the premise

![Stances across 95 replies](../../assets/inline-memory-price-linux-os-ai-era-01-en.jpg)

Leave out the poster's own two replies, and group the rest by the main stance.

**No, 28 replies.** Two reasons dominate. Ordinary people will not learn a new system to save a few hundred yuan. That is #72 and #87. The software is not there either. #4 puts it well. When an app supports both platforms, the Linux version usually has fewer features. #95 says the first hurdle for an ordinary Linux user is the input method.

**The premise is wrong, 18 replies.** #30 says Windows itself barely eats RAM. Electron wrappers do. #34 says Linux only looks lean because it lacks the matching Windows apps, so less is running. #50 says Windows prefetches more aggressively, and that memory is released when it is needed. The poster later added that "idle" Windows still had five or six browsers, Xunlei, QQ, WeChat, and WPS sitting there. That is #66.

**Yes, or already there, 18 replies.** #7 moved a 2017 ThinkPad X1, with 8GB soldered on the board, to CachyOS. It boots at 1.5GB. #56 has an 8GB Dell. On Windows 11 it was nearly full at boot. On Ubuntu everything ran normally. Several people who play games have already moved.

**Pricier RAM helps other platforms, 10 replies.** #57 says it will only raise the share of Apple computers. #45 says the new Android computers from Google may suit ordinary people better. #78 says rising memory prices hit phones harder.

**AI changes the question, 6 replies.** #1 says that if you do not play games, moving to Linux is very comfortable. When something breaks, an agent fixes it. #83 says people switch to Linux because AI is convenient there, not because RAM is expensive.

The reply with the most likes was #10, from someone who has used Ubuntu for nearly 20 years. The observation is measured. Under 4GB, a small Linux distribution is clearly smoother. At 8GB or 16GB, running bloated software such as WPS, the difference fades. **Linux lowers the bar for running the system. It does not lower the bar for running the software.**

A side note. #65 posted a screenshot of an analysis an AI had written. The conclusion was that rising memory prices contribute, but are not the main driver. #69 joked that asking an AI once now counts as a piece of research.

## The data: RAM kept rising. Linux share did not follow

![RAM kept getting pricier; Linux share didn't follow](../../assets/inline-memory-price-linux-os-ai-era-02-en.jpg)

Memory is definitely getting pricier. A TrendForce report from the end of September says HBM for AI servers keeps crowding out capacity for ordinary DRAM. Supplier inventories have stayed very low. Contract prices for conventional DRAM are expected to rise another 10% to 15%, quarter on quarter, in the fourth quarter. PC makers are cutting configurations and stocking up, because more capacity will shift to servers in 2027, and PC memory could get tighter.

Linux share did not follow. In the Steam hardware survey, Linux, including SteamOS, rose from 2.89% in July 2025 to 5.33% in March 2026, then fell back. September was 3.05%. StatCounter's web-traffic figures briefly showed over 8% around the middle of the year, then were revised back into the range of 4% to 5%. The swings were tied to bot traffic, and should not be read as a turning point.

One more number is worth keeping. The most common RAM size among Steam users is now 32GB, at 42%. For those people, Windows using an extra 4GB is no reason to switch. #25 also says that a Linux user with 32GB does not have memory anxiety. The real obstacle is the development tools from large Chinese technology companies.

So my answer to the poster is **mostly no.** #29 put it most clearly. Pricier RAM only affects people who meet three conditions at once. They are sensitive to price. They can use Linux fluently. They were already wavering between the two systems. That overlap is small.

## What pricey RAM actually pushes is the vendors slimming themselves down

The poster's intuition did not miss. It landed in a different place.

At the end of July this year, Pavan Davuluri, who leads Windows, publicly listed memory optimization for machines with 8GB and above as a priority through the end of the year. The means include a more efficient memory allocator, tuning WinUI 3, and cutting the overhead of Chromium and WebView2 components inside the system. Windows Central reported that rising memory prices, and competition from Apple's MacBook Neo, are the two main drivers.

The MacBook Neo is the entry laptop Apple launched in March this year. It has an A18 Pro chip and 8GB of unified memory. It starts at 599 dollars, and the education price is 499 dollars. An 8GB Mac at that price forces Windows to face the problem of an 8GB machine that already lags at boot.

That matches the judgment in #5. Pricier RAM will not make users switch systems. It will push users to get into the habit of closing background programs, and it will push the vendors to slim the system down themselves.

## AI's memory bind: it wants more, and it makes memory more expensive

Pull the view back, and AI sets operating systems a contradictory problem.

On one side, AI needs more memory. Microsoft's hard floor for a Copilot+ PC is 16GB of RAM, an NPU of 40 TOPS or more, and 256GB of storage. A strong NPU with less than 16GB of memory does not count. Running a large model locally eats even more memory.

On the other side, AI makes memory more expensive. HBM in data centers takes the capacity. Consumer memory can only get more expensive.

Those two forces meet, and each operating system has given a different answer.

## Five systems, five ways of using AI

![Five operating systems, five AI strategies](../../assets/inline-memory-price-linux-os-ai-era-03-en.jpg)

**Windows is moving from a place where software is installed, to a place where agents do the work.** Microsoft's moves this year have been dense. Windows supports MCP natively. That is the standard protocol by which an agent connects to apps and to system tools. An app can register a capability as an agent connector. An agent workspace gives the agent its own account and its own desktop, separate from the user's session. On October 7, Microsoft Execution Containers, MXC, became generally available. An organization can say which files and which networks an agent may touch. GitHub Copilot, OpenAI Codex, OpenClaw, and others already support it. The same day, Microsoft also said that Copilot on a Copilot+ PC will be able to read local context, act on the machine, and call a local model. The weakness is the old one, bloat and arguments about privacy. That is what #30 and #50 argue about in the thread.

**macOS benefits from local AI, and it suffers from pricier RAM.** #46 says unified memory was foresight. The CPU and the GPU share one pool of memory, which suits a local model. The MacBook Neo has also pushed the Mac into the entry market. But Apple's memory upgrades have never been cheap, and the memory is soldered, so you cannot add a stick yourself. When the cost of memory rises, it flows into the price. #51 and #63 are still arguing whether "8GB equals 16GB" is real capability, or an appearance held up by compression and by paging.

**Linux is having its old barrier taken down by AI. The new barrier is still there.** Ordinary people used to fear Linux because they could not fix it when it broke. Now an agent can read logs, change configuration, and install drivers. #86 says that with an AI agent, the Linux desktop really is smoother, and with btrfs snapshots you can roll back if a change breaks things. What #10 pointed out, AI cannot solve. WeChat, input methods, a client's VPN app, which is #85, development tools from large Chinese companies, which is #25, and online games with anti-cheat, which is #48. These will not grow a Linux version just because an agent exists.

**Googlebook OS is Android taking over from ChromeOS.** This is the Android computer from Google that #45 mentioned. Its codename is Aluminium. It launched on October 4. The first five laptops start at 899 dollars. Gemini is built into the mouse cursor, and phone apps can run directly. It stands for another path. Put AI in the cloud, keep the pressure on local memory low, and attract ordinary people through the phone ecosystem. It is not cheap at launch. Enterprise management features will not arrive until the second half of 2027. Existing Chromebooks will still be maintained until 2034.

**HarmonyOS and other domestic systems are pushed by policy and by ecosystem together.** #43 says branches of a state-owned bank in Shandong already require UnionTech UOS. The number of apps on HarmonyOS computers has passed 19,000. Shipments in 2025 were 141,000 units. About 1.4 million are expected in 2026. Xiaoyi is also moving toward an agent PC. Professional software and mainstream development environments are still being filled in. For now it suits light office work, and people already in the Huawei ecosystem.

## The point of competition is moving from software to the agent

![OS competition is moving from apps to agents](../../assets/inline-memory-price-linux-os-ai-era-04-en.jpg)

Put the five paths together, and one trend is shared. **A layer of agents is forming between the user and the operating system.**

People used to choose a system by which software it could run, whether drivers and peripherals were complete, whether games would play, and whether they were already used to it. That was the moat Windows held for decades.

In the AI era, an agent opens apps, changes settings, and fixes errors. Users touch the system less and less directly. #92 says the best operating system is one you do not feel. You only care about the task. #31 says that after AI spread, fewer people tinker with the system, or argue about which programming language is better. #81 gave a more direct example. Family members used the GNOME he installed for several years, and the whole time they thought it was a Windows that had been skinned.

On that basis, the competition moves to four places.

1. **What an agent can do for you.** How much of the system is open to the agent, and whether apps connect.
2. **The boundary of permission, and isolation.** Which files an agent can touch, which networks it can reach, and whether what it did can be traced. Microsoft is furthest ahead here, and it is aiming at companies.
3. **How efficiently a local model uses memory.** In an era when memory keeps getting more expensive, how large a model the same memory can run, and how many things can stay open.
4. **Context across devices.** Whether a phone, a computer, and a tablet can pick up the same work. This is the direction Googlebook and HarmonyOS emphasize.

## My take

1. **Pricier RAM will not create a turning point for the Linux desktop.** The poster's direction is right. Pricier memory is a favorable factor. What it pushes is vendors slimming down, not users migrating.
2. **Linux will grow in a way you do not see.** The machines that run agents, cloud sandboxes, and containers almost all run Linux. Googlebook OS, like Android, sits on the Linux kernel. Ordinary people do not care what the system is called. More of what they use runs on Linux.
3. **Growth of the Linux desktop depends on two things.** How low an agent can push the cost of fixing the system, and when the key software arrives. The first is happening. The second depends on the vendors. AI cannot help with that.
4. **The moat of Windows is moving. It is not disappearing.** It is moving from "the software is all here" to "the agent is most controllable here." As long as company IT accepts that control, Windows is steadier than many people think.
5. **The Mac will keep drawing heavy users of AI. Price is its ceiling.** Unified memory suits a local model. When memory gets more expensive, the price of a Mac rises with it.

## Advice for someone on an old 16GB machine

If, like the poster, you have an older machine with 16GB, this is how to look at it.

If you do not want to tinker, try Windows LTSC. Turn off background programs and startup items you do not need. See #14, #67, and #68.

If you develop software and do not play games with anti-cheat, Linux is workable. Let an agent help you configure it, and keep btrfs snapshots as a fallback. Validate your own workflow in a virtual machine first. See #80.

If you are about to buy a new machine, check whether the memory is soldered on. Buy enough, in one go, for what you will need over the next three years.

If you want to run models locally, use a Mac's unified memory, or a desktop that starts at 32GB.

## Closing

The poster asked about memory and Linux. What the thread actually exposes is that the logic underneath competition between operating systems is changing.

Ordinary people did not use Linux because it was hard, and because the software was incomplete. AI is solving the first problem. It cannot solve the second. At the same time, Windows and macOS are also redefining themselves with AI. Over the next few years, what makes a system good to use may no longer be which software it can run. It may be how much an agent can do for you on it.

## Related posts

- [[openclaw-deployment-guide|OpenClaw deployment guide: five setups]]
- [[self-host-mail-server-local-llm-antispam|Self-hosting email in 2026, with local LLM spam filtering]]
- [[windows-c-drive-cleanup-guide|A complete guide to cleaning a Windows C: drive]]
- [[what-can-programmers-still-do|What can programmers still do now that AI writes code?]]
