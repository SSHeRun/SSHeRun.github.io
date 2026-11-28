---
title: '隐链捕 Bot：一篇博客教我的钝器，以及我在静态站上的改法'
description: 'Terence Eden 用隐链封 IP 砍掉八成爬虫流量；静态站改用 /ref/check/ 隐链配合 PostHog 计量，先看清有多少爬虫踩坑。'
pubDate: '2026-11-13'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-bot-trap-invisible-link.jpg'
tags: ['工程', '工具']
lang: zh
translationKey: 'bot-trap-invisible-link'
---

> 原文：[Blunt Banhammer Blocks Basic Bots Ballistically](https://shkspr.mobi/blog/2026/11/blunt-banhammer-blocks-basic-bots-ballistically/)（Terence Eden，2026-11）

业余站点 OpenBenches.org 一个月跑掉了 2.5TB 流量。站点并没有突然爆火，真正吃掉带宽的是疯狂抓取图片的 AI 爬虫。作者 Terence Eden 于是做了一件名叫 **B⁶** 的「钝器」：不判断 UA（User-Agent，客户端标识），不按国家地区过滤，也不给警告，谁踩中陷阱就直接封掉。

## 原文方法（五步）

![robots 禁止 + 隐链 + 封 IP](../../assets/inline-bot-trap-invisible-link-01.jpg)

整套拦截链路一共五步：

1. 新建 `/honeypot/` 目录，在里面放一段会自动改写 `.htaccess` 的 PHP 脚本。
2. 在 `robots.txt` 里写明 `Disallow: /honeypot/`，告诉守规矩的爬虫不要进来。
3. 在**每个页面**埋入一条人眼看不见、无障碍阅读树也不会访问到的链接（用零宽字符做链接文本，再配合 `display:none` 隐藏）。
4. 一旦有请求命中这个陷阱目录，就把来源 IP 自动写进 `.htaccess` 的封禁列表。
5. 此后该 IP 再来访问，一律返回 402 状态码。

这套设计的巧妙之处在于自动分流：守规矩的爬虫读过 `robots.txt` 后会主动绕开，真实访客几乎不可能点到隐形链接，而无视规则、逢链必跟的爬虫就会自己送上门。作者运行一周就封了 400+ 个 IP，日流量从大约 216GB 跌到大约 25GB，**直接砍掉了八成以上**。

当然，作者也坦诚列出了边界：如果某个有用的爬虫恰好不守 `robots.txt`，同样会被误伤；不断轮换 IP 的爬虫会触发反复写入；`.htaccess` 里的封禁列表拉得太长可能会带来一定解析开销；稍微聪明一点的爬虫也会主动跳过 `display:none` 的链接或名叫 honeypot 的路径。方法很钝，但确实管用。

## 我为什么不能照抄封禁

本站托管在 **GitHub Pages** 上，属于纯静态站，既没有 PHP 运行环境，也没法在源站改 `.htaccess` 去封 IP。

因此我把目标调成了更务实的一步：**先弄清楚到底有多少爬虫在乱跟隐形链接**，攒够证据之后，再决定要不要上 CDN（内容分发网络）或边缘 Worker 做真正的封禁。

## 本站的改法（已上线）

把原文的「封禁器」改成静态站可用的「传感器」，两边对照如下：

![全站 Footer 隐链指向 /ref/check/](../../assets/inline-bot-trap-invisible-link-02.jpg)

| 原文 | 本站 |
|---|---|
| `/honeypot/` + PHP 写封禁 | `/ref/check/` 静态页（名字不叫 honeypot） |
| `.htaccess` 封 IP | **不封**，只计量 |
| 访问即死 | PostHog：`bot_trap_hit` + 该路径 `$pageview`（JS + 1×1 像素） |
| 无日报 | 博客飞书日报多一节「Bot 隐链陷阱」 |

具体落地包含四个细节：

- 在 `robots.txt` 中加入 `Disallow: /ref/check/`。
- 在全站 `Footer` 里藏入 `<a aria-hidden href="/ref/check/">‍</a>`（内容为零宽字符，并设置 `display:none`）。
- 落地页标记 `noindex`，同时放一段说明文字，告知误入的人类访客不会被封禁。
- 日报脚本查询近 7 天的陷阱命中次数和独立主体数；就算全部为 0，日报里也会照常显示「已布防」。

### 图：谁会踩中

把规则和埋点串起来，请求流向大致如下：

```mermaid
flowchart LR
  Page[任意页面 HTML] --> Hidden[不可见内链 /ref/check/]
  Robots[robots.txt Disallow] -.守规矩跳过.-> Skip[不踩]
  Hidden --> Bot[乱跟链接的爬虫]
  Bot --> Hit[落地页]
  Hit --> PH[PostHog bot_trap_hit / pageview]
  PH --> Daily[飞书博客日报]
```

## 计量口径（别过度解读）

拿到数据之前，先要把口径界定清楚，免得误读数字。

![日报里的陷阱一行](../../assets/inline-bot-trap-invisible-link-03.jpg)

- **能抓住的**：会解析 HTML、顺着 `<a href>` 抓取，并且会加载目标页面（从而触发追踪像素或统计脚本）的爬虫。
- **抓不住的**：只扒正文、不跟隐链，或者完全不加载图片和 JavaScript 的纯抽取器——它们依然可能消耗带宽，只是不会出现在陷阱计数里。
- **人类误点**：理论上极难碰到；就算真的误闯进来，也只会看到一页温和的说明，不会吃到 402。

所以，日报里看到的「踩陷阱 N 次」本质上是一个**下限信号**：它只代表有多少不守规矩的爬虫公然闯进了禁止区，绝不是全站的爬虫总量，更不代表「读者里有多少是机器人」。

## 一周后怎么读数据

等跑满一周，可以对照下面这张表判断下一步动作：

| 看到的情况 | 更可能的解释 | 下一步 |
|---|---|---|
| 一直是 0 | 没人乱跟，或者来的都是不加载 JS / 像素的抽取器 | 0 不等于没有 bot；GitHub Pages 没有访问日志，这一段本来就看不见 |
| 少数主体反复命中 | 典型的乱跟链接爬虫 | 记下 UA 和来源特征，留作以后封禁规则的样本 |
| 某天突然暴涨 | 一轮集中抓取 | 对照同期流量曲线，看是不是同一批来源 |
| 命中来自正常浏览器特征 | 可能是预加载插件或安全扫描工具 | 先别急着当成恶意，观察是否持续 |

计量阶段的目标其实只有一个：**先把证据攒够，再决定值不值得上封禁。**

## 如果真要封：静态站的三条路

如果后续数据证明确实需要动手拦，静态站大致有三条路可选：

| 方案 | 前提 | 代价 |
|---|---|---|
| Cloudflare 代理 + WAF 规则拦截陷阱路径的访问者 | 自定义域名，DNS 托管在 Cloudflare | 免费版自定义规则数量有限；IP 轮换要持续维护 |
| 边缘 Worker 记录命中 IP，存进 KV 黑名单再拦截 | 同上，外加一点代码 | 要处理误封申诉和名单过期 |
| 换到能跑服务端代码的托管，照搬原文做法 | 迁站 | 成本最高，也偏离了纯静态的初衷 |

这里说的 WAF 指的是 Web 应用防火墙，KV 则是键值存储。本站目前还在用 `github.io` 默认域名，无论走上面哪条路，都得先迈出「切换自定义域名」这一步，这也是我现在先只做计量的原因。等数据证明值得投入，再换域名、上边缘封禁也不迟。

## 我怎么看

Eden 这套方案最漂亮的地方在于**激励相容**：守协议的好爬虫不受打扰，乱爬的坏爬虫自己撞枪口，正常读者则全程无感。

纯静态站确实抄不了封禁层，但完全可以抄下**探测层**——先把隐形链接变成一枚传感器，摸清底数再决定要不要上边缘拦截。如果你也在 GitHub Pages 或对象存储上托管静态站，不妨先布一条 `Disallow` 隐链，观察一周数据，再决定这把锤子要抡多重。本站的陷阱计数也会从下一份博客日报开始持续露面。

## 相关文章

- [[china-ml-research-volume-reddit|本科生百篇论文？Reddit 谈中国 ML 产量]]
- [[geo-vs-seo-same-or-separate|GEO 和 SEO 是一回事吗]]
- [[ai-era-clarity-matters|AI 时代最稀缺的能力：把话说清楚]]
