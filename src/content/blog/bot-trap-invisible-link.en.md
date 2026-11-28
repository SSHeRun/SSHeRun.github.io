---
title: 'Invisible links that catch bots: Eden’s blunt banhammer, adapted for a static blog'
description: 'Terence Eden cut crawler traffic over 80% with a hidden-link IP ban; on GitHub Pages, I adapted it into a /ref/check/ sensor tracked in PostHog.'
pubDate: '2026-11-13'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-bot-trap-invisible-link-en.jpg'
tags: ['工程', '工具']
lang: en
translationKey: 'bot-trap-invisible-link'
---

> Source: [Blunt Banhammer Blocks Basic Bots Ballistically](https://shkspr.mobi/blog/2026/11/blunt-banhammer-blocks-basic-bots-ballistically/) (Terence Eden, Nov 2026)

Hobby site OpenBenches.org burned through 2.5TB of bandwidth in a single month—not because it went viral, but because AI crawlers were chewing through its images. Terence Eden responded with a blunt tool he calls **B⁶**: no UA (User-Agent) heuristics, no geo filters, and no warnings. Touch the trap, and you get banned.

## The original five steps

![robots Disallow + hidden link + IP ban](../../assets/inline-bot-trap-invisible-link-01-en.jpg)

His blocking loop runs in five steps:

1. Create a `/honeypot/` directory containing PHP that rewrites `.htaccess`.
2. Add `Disallow: /honeypot/` to `robots.txt` so polite crawlers stay away.
3. Place a link on **every page** that humans can neither see nor tab into, using zero-width joiner (ZWJ) text combined with `display:none`.
4. Whenever a request hits the honeypot, append that IP address to the ban block in `.htaccess`.
5. Serve HTTP 402 to any banned IP from then on.

Polite bots read `robots.txt` and steer clear, humans almost never stumble onto the link, and greedy link-following crawlers walk straight in. Within one week, Eden banned 400+ IPs and dropped daily transfer from around 216GB down to roughly 25GB—**a cut of over 80%**.

He is upfront about the tradeoffs too: useful crawlers that ignore `robots.txt` become collateral damage; bots rotating IPs trigger repeated writes; an oversized `.htaccess` ban list can add parse overhead; and smarter bots may ignore `display:none` links or paths literally named honeypot. It is blunt, and it works.

## Why I can't copy the ban layer

This blog runs on **GitHub Pages**: pure static files, with no PHP runtime and no origin `.htaccess` file to ban IPs.

So the goal shifts to something more realistic first: **measure how many crawlers blindly follow a hidden internal link**, and only then decide whether it is worth putting real blocking on a CDN (content delivery network) or edge Worker.

## What shipped here

Adapting Eden's banhammer into a static-site sensor looks like this side by side:

![Sitewide footer trap → /ref/check/](../../assets/inline-bot-trap-invisible-link-02-en.jpg)

| Eden | This site |
|---|---|
| `/honeypot/` + PHP ban writer | `/ref/check/` static page (not named honeypot) |
| `.htaccess` IP ban | **No ban** — measure only |
| Touch → die | PostHog: `bot_trap_hit` + `$pageview` on that path (JS + 1×1 pixel) |
| No ops report | Feishu blog daily gains a “Bot trap” section |

The setup comes down to four pieces:

- `robots.txt` disallows `/ref/check/`.
- Every `Footer` includes a hidden link: `<a aria-hidden href="/ref/check/">‍</a>` (zero-width text with `display:none`).
- The landing page sets `noindex` and prints a friendly note reassuring any stray human visitor that they are not banned.
- The daily report script queries 7-day trap hits and distinct actors; even when counts are all zero, the card still reports the trap as "armed."

### Chart: who steps in

Put those pieces together and incoming traffic splits like this:

```mermaid
flowchart LR
  Page[Any page HTML] --> Hidden[Hidden internal link /ref/check/]
  Robots[robots.txt Disallow] -.polite skip.-> Skip[No hit]
  Hidden --> Bot[Link-following crawler]
  Bot --> Hit[Landing page]
  Hit --> PH[PostHog bot_trap_hit / pageview]
  PH --> Daily[Feishu blog daily]
```

## How to read the number

Before interpreting any count, it helps to be clear about what the sensor can and cannot see.

![Trap line in the daily card](../../assets/inline-bot-trap-invisible-link-03-en.jpg)

- **Caught:** crawlers that parse HTML, follow `<a href>` links, and load enough of the destination page to fire the tracking pixel or analytics script.
- **Missed:** extractors that grab main body text, skip hidden links, or ignore images and JavaScript altogether—they may still burn bandwidth without ever appearing in the trap count.
- **Humans:** vanishingly unlikely to click it, and anyone who lands there simply reads a harmless note rather than hitting a 402.

That makes "N trap hits" in the daily report a **lower bound**: it shows how many ill-behaved crawlers openly cross a Disallow boundary, not total bot traffic and certainly not the bot share of your readers.

## Reading a week of data

After a full week of numbers, you can interpret the pattern using this table:

| What you see | Likely explanation | Next step |
|---|---|---|
| Always 0 | Nobody follows blindly, or visitors are extractors that skip JS and pixels | 0 does not mean no bots; GitHub Pages has no access logs, so that part is invisible anyway |
| A few visitors hit it repeatedly | Classic link-following crawlers | Note their UA and source patterns as samples for future ban rules |
| A sudden spike one day | A burst of crawling | Compare with traffic for the same period to see if it is one source |
| Hits look like normal browsers | Possibly prefetch extensions or security scanners | Don't assume malice yet; watch whether it persists |

The measurement phase has a single goal: **collect enough evidence before deciding whether blocking is worth the upkeep.**

## If you really want to block: three paths for a static site

If the data later justifies real enforcement, a static site has three main options:

| Option | Prerequisite | Cost |
|---|---|---|
| Cloudflare proxy + a WAF rule that blocks visitors of the trap path | Custom domain with DNS on Cloudflare | Free plan limits custom rules; rotating IPs need ongoing upkeep |
| An edge Worker records trapped IPs in a KV blocklist and rejects them | Same, plus some code | You must handle false-positive appeals and list expiry |
| Move to a host that runs server code and copy the original approach | Migrate the site | Highest cost, and it abandons the pure-static setup |

Here WAF refers to a web application firewall and KV refers to a key-value store. Because this site still sits on the default `github.io` domain, every blocking option starts with switching to a custom domain. That is why I am only measuring for now—if the data proves it is worth the trouble, the custom domain and edge blocking come next.

## Takeaway

What makes Eden's approach clean is **incentive compatibility**: polite crawlers remain untouched, greedy ones self-select into the trap, and human readers feel nothing.

Static hosts cannot copy the origin ban layer, yet they can copy the **sensor layer**—turn an invisible link into a probe first, then decide how hard to swing. If you also host a static site on GitHub Pages or object storage, try planting a disallowed hidden link for a week before committing to edge bans. Counts from this site will start appearing in the next blog daily report.

## Related posts

- [[china-ml-research-volume-reddit|100 papers as an undergrad? Reddit on China ML volume]]
- [[geo-vs-seo-same-or-separate|Is GEO really separate from SEO?]]
- [[ai-era-clarity-matters|The scarcest skill in the AI era: saying things clearly]]
