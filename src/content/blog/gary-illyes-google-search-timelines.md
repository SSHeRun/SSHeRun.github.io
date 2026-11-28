---
title: 'Gary Illyes 放出的 Google 爬取 / 索引 / 呈现时钟：怎么读、别怎么读'
description: '拆解 Gary Illyes 公布的 Google 爬取、索引与呈现时效表：三条时钟串联叠加，且只是经验对照而非 SLA，附排查流程与复查节奏。'
pubDate: '2026-11-15'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-gary-illyes-google-search-timelines.jpg'
tags: ['工具', '教程', '工程']
lang: zh
---

「改完标题第二天怎么还不更新？」遇到这类工单，多半不是 Google「坏了」，而是把**三条不同的时钟**当成了一条，还忽略了它们会**串联叠加**。

[Barry Schwartz 在 Search Engine Roundtable](https://www.seroundtable.com/google-crawling-indexing-serving-data-42225.html)（2026-10-05）整理了欧洲 **Google Search Central Live Deep Dive** 上 Gary Illyes 放出的内部对照数据。每个环节都列出了典型耗时（Typical）与最慢情况（Slowest）；现场还提过最快耗时（fastest），但公开报道以这两列为主。We Are Roast 的 John Campbell 称这是当日亮点，Neil McCarthy 也做了转发。

Gary 事后还专门向 Barry 补了一句关键前提：**这是一次现场练习（exercise），用来测试观众能否对幻灯片里抽出的内部数字产生共鸣**，并不是对外承诺的服务等级协议（SLA）。

![Gary Illyes 爬取/索引/呈现时效对照图](../../assets/inline-gary-illyes-google-search-timelines-01.jpg)

## 1. 先吃进两条前提，再看表

看具体数字之前，先把这两条边界放在前面：

| Caveat | 含义 | 对你意味着什么 |
|---|---|---|
| 进程挂钩 | 未 crawl 就不能 index；上游延迟堆到下游 | 「端到端 ~1.5h」不等于「提交后 1.5h 上首页」 |
| 非 SLA | 内部分析 + 场子体感校准 | Typical 是量级，Slowest 常含质量/冲突否决 |

实际排障时，先确定问题落在哪一层，再去对照对应的行：

| 层 | 现象 | 优先查 |
|---|---|---|
| Crawling | 长期「已发现-尚未编入索引」/ 抓取掉崖 | robots、容量、服务器错误、sitemap |
| Indexing | 抓到了但不收录，或 canonical 乱跳 | 质量、重复、渲染、结构化数据 |
| Serving | 已收录但标题/摘要/配图仍旧 | 摘要缓存、手动操作、核心/垃圾更新 |

## 2. Crawling：发现可以快，回访往往慢

先看最上游的抓取层（Crawling）。

![爬虫在站点门廊间发现与回访](../../assets/inline-gary-illyes-google-search-timelines-02.jpg)

| Process | Typical | Slowest |
|---|---|---|
| Discovery (new URL) | ~20 hours | Weeks to never |
| Refresh (known URL) | ~30 days | Weeks to never |
| Sitemap processing | ~24 hours | Up to 14 days, or never (quality) |
| robots.txt update | ~24 hours | 25 hours |
| Crawl capacity update | 4 hours to 1–2 weeks | 1–3 weeks (in recovery) |
| Crawl demand update | ~20 hours | Weeks to months |

实操时重点记两条：

1. **新 URL 约 20 小时**只是被发现的时钟，和什么时候出排名是两码事。
2. 只要服务器一抖，**抓取容量（crawl capacity）可能在几秒内就被主动压低**；但恢复回来却要走「容量更新」这一行的节奏，耗时从几小时到数周不等。

另外，已知 URL 的典型刷新周期大约是 **30 天**，这直接解释了绝大多数「文案明明改了，搜索结果页（SERP）怎么纹丝不动」的误判。

## 3. Indexing：端到端可以很快，冲突会拖成月

页面被抓回来之后，才会进入索引层（Indexing）。

![文档流入索引库、部分卡在队列雾里](../../assets/inline-gary-illyes-google-search-timelines-03.jpg)

| Process | Typical | Slowest |
|---|---|---|
| Rendering | Seconds to render, hours in queue | Days to weeks |
| Meta annotations | 45–90 minutes | 1–4 days |
| Link annotations | Minutes to 1–3 weeks | Months |
| Indexing (end to end) | ~1.5 hours | Months or never (quality) |
| Removal | 1–3 weeks | Months |
| Canonicalisation change | 1–3 weeks | Months (conflicting signals) |
| Site move | 1–3 months | 6 months to 1 year+ |
| Structured data updates | Hours to 1–2 weeks | Weeks or never (quality) |
| Images | Hours to days | Weeks to months |
| Videos | Hours to days | Weeks to months (deep analysis) |

读这张表时要注意四个细节：

- **端到端约 1.5 小时**，指的是关键路径一路顺畅时的量级。
- **规范链接（canonical）调整和页面移除**通常按周计，一旦站内信号互相打架，就会被拖到按月计。
- **整站迁移（site move）**的典型耗时是 1–3 个月，小站有时几周就能稳住，最终落在哪一档取决于站点规模和信号冲突程度。
- 图片和视频各走各的独立时钟，其中视频涉及深度分析，速度会更慢。

## 4. Serving：站长移除很快，核心更新很慢

就算索引库已经更新，用户在搜索结果里看到的呈现层（Serving）还有自己的节奏。

![搜索结果卡片上标题摘要配图不同速刷新](../../assets/inline-gary-illyes-google-search-timelines-04.jpg)

| Process | Typical | Slowest |
|---|---|---|
| Removal in Search Console (owner) | ~2 hours | 24 hours |
| Snippet update | 1–2 days | Several weeks to months |
| Title update | 1–2 days | Several weeks to months |
| Text result image update | 1–2 weeks | Several weeks to months |
| Manual action removal | 1–2 weeks | 4–6 weeks, or much longer (dormant sites) |
| Core update change | 3–6 months to recover | 6 months to 1 year (next core update) |
| Spam update change | 1–2 weeks (continuous) | Months (batch refreshes) |

有三条补充容易混淆：

- **核心更新（Core update）**本身的发布滚动大约需要 **2–4 周**，但站点感受到流量恢复往往要等 **3–6 个月**。
- **垃圾内容更新（Spam update）**的滚动大约在 **1–2 天**，在持续扫描机制下，典型情况 1–2 周内就能看到变化。
- Search Console（SC）里的站长手动移除（约 2 小时生效），和「改完标题后等摘要刷新」（从几天到几个月不等），根本属于两类不同的请求。

## 5. 误读对照表

把日常最常见的五种误判放到一起，对照着看更直观：

| 误读 | 更稳的读法 |
|---|---|
| 端到端 ~1.5h → 明天就有排名 | 还要叠发现/回爬、质量、呈现缓存 |
| 改了文案还不更新 = Google 坏了 | 已知页刷新 ~30d；呈现层另有时钟 |
| 搬家一个周末迁完 | Site move 月级起；冲突可到一年+ |
| 核心更新下周必反弹 | 恢复感常按季度；慢则等下次核心更新 |
| sitemap 提交了就一定进 | Slowest 含 `never (quality)` |

留意一下，**质量否决**反复出现在 sitemap、索引和结构化数据的最慢一列里。遇到这种情况，干等不会产生复利，真正要改的是可抓取性、页面唯一性和内容信号。

## 6. 收到「怎么还没更新」工单，按这张图排

明确了三层时钟之后，真正收到工单时可以按下面的分支排查：

```mermaid
graph TD
  Q["页面改了，搜索结果没变"] --> A{"Search Console 网址检查：已编入索引？"}
  A -->|"否，尚未抓取"| C["Crawling 层：robots、服务器错误、sitemap、内链"]
  A -->|"否，已抓取未编入"| I["Indexing 层：质量、重复、canonical"]
  A -->|"是"| B{"上次抓取晚于你的修改？"}
  B -->|"否"| R["等回访：已知页 Typical 约 30 天，可请求重新抓取"]
  B -->|"是"| S["Serving 层：标题摘要 1–2 天到数周"]
```

最常见的情况其实落在右下角那两格：页面早就收录了，只是 Google 还没回来抓新版本，或者已经抓了，但呈现层的缓存还没刷新。这两种都不算故障，先确认自己落在哪一格，再决定是继续等还是深入查。

另外，「请求编入索引」只能推一下抓取这一段，管不了后面的质量判断和呈现缓存，别指望点一下就能把三条时钟一起拨快。

## 7. 按改动类型定复查节奏

最后，把上面的所有表格换算成团队可直接执行的复查节奏——什么时候该回来看一眼，超过多久才需要升级排查：

| 改动类型 | 第一次复查 | 超过多久该升级排查 |
|---|---|---|
| 新发文章 | 约 1 天，看是否被发现 | 两周仍未发现：查 sitemap 与内链 |
| 改标题 / 描述 | 2–3 天 | 数周仍旧：查是否被 Google 改写，或页面未被回爬 |
| 改 canonical / 合并页面 | 1–3 周 | 数月仍乱跳：查信号是否互相冲突 |
| 整站迁移 | 1–3 个月 | 半年仍不稳：逐条核对重定向与旧 URL 信号 |
| 核心更新后流量下滑 | 3–6 个月看恢复 | 等下一次核心更新，期间改内容而不是改技术 |

这张表最大的用处是**管理预期**：把对应的复查时间直接写进工单，就能挡掉一大半「是不是 Google 坏了」的催问。

## 相关文章

- [[geo-vs-seo-same-or-separate|GEO 和 SEO 是一回事吗？]]
- [[chatgpt-cite-bing-pageone-overlap|ChatGPT 引用里只有约 25% 在 Bing 首页]]
- [[bot-trap-invisible-link|隐形链接陷阱：爬虫与真实用户看到的不是同一页]]
