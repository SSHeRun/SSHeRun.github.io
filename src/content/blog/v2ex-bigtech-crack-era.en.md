---
title: 'Big Tech Enters a Crack Era'
description: '108 replies, 97 people. Twenty say willingness is now enough. Eighteen say it already hit them. The holes were old. The attacks got cheap. If you can, adapt an open model and test your own product.'
pubDate: '2026-12-10'
heroImage: '../../assets/cover-v2ex-bigtech-crack-era-en.jpg'
tags: ['LLM', '工程', '开源']
lang: en
translationKey: 'v2ex-bigtech-crack-era'
---

Source: [Big tech enters a crack era](https://www.v2ex.com/t/1263180) (Sorrel, 108 replies, 98 people)

The original poster says the large companies he knows are under attack. The methods he names run from XSS to SQL injection. Parts of Tencent, Dewu, and SF Express, he says, stopped feature work and moved people onto fixes. He says some of them already lost money and have started internal blame. His own team gets a security email every morning, patches, and emergency-ships.

The company names, the losses, and the stop-work claim are all "as far as I know." No reply brings a notice, a ticket, or a number that matches. What can be counted is the thread.

His only later reply agrees with one person: yes, use AI to fix it. This is AI against AI. Drop him from the vote. Ninety-seven people remain.

## Two sentences already hold a majority

![Scan light across a server room, as if every public service were laid open](../../assets/inline-v2ex-bigtech-crack-era-01.jpg)

One person, one vote. Count the sentence they leaned on hardest.

| Main line | People |
|-----------|--------|
| The bar collapsed. Willingness is enough | 20 |
| It already hit me | 18 |
| This is old debt coming due | 13 |
| Talking about security jobs | 12 |
| Jokes, questions, echoes | 15 |
| Open models or closed models | 4 |
| Offense and defense are both AI | 4 |
| Buy a shield, or pull systems off the public internet | 4 |
| Call the police, argue about leaks, or a game-client aside | 7 |

Twenty plus eighteen is thirty-eight. That is already past half. Most of the rest are not denying the attacks. They are arguing whose debt it is, whether security jobs got better, and who should hold the models.

```mermaid
xychart-beta
  title "97 people, one vote each"
  x-axis ["Bar fell", "Hit me", "Old debt", "Jobs", "Asides", "Open vs closed", "AI vs AI", "Shield first", "Other"]
  y-axis "People" 0 --> 24
  bar [20, 18, 13, 12, 15, 4, 4, 4, 7]
```

The first 82 replies were still stamped "1 day ago" when this was read. The last 26 landed inside 24 hours. The late thread adds police reports, WAFs, the claim that defense got even weaker, and a side argument about whether Tencent data has leaked. The bar, and the debt, were already said in the first half.

## Willingness is enough

fovecifer puts the change in one line. People who wanted to do harm used to lack the skill. Now the wish is enough.

nightwitch adds the labor market. The people who could find bugs were hired. The unskilled could not find much. Anyone who can drive an agent can now point it at a site. He compares that to everyone holding a gun.

lemoncoconut answers the line "a successful attack just proves the bug should have been fixed." One mosquito is not the same as thousands at once.

JasonYip remembers the old script kiddie, who had three tricks. Now it is a model plus a tool, taking turns. Maboroshii adds the motive. The cost is low, and many of them are not even trying to get paid. They are playing.

icyalala refuses to fold the thread into "you deserved it, your code was trash." Linux and nginx are maintained by people who do take security seriously. High-severity bugs are still being found, then fired like a shotgun. ShinichiYao and cnevil state the asymmetry: AI is easier to use for damage than for defense. wnpllrzodiac says the same thing about client hardening. Against compute, the hardening does not hold.

The people who name a model point at open weights, a model they host, or a jailbroken build. Nobody says the three big closed labs are doing this work. That is exactly what 1145148964 asked. Why can't those three be used?

| Who | What they named |
|-----|-----------------|
| x86 | ARTEX with an ordinary ds-4.1-flash. Privilege escalation, he says, used a cracked build |
| znedyrk | DeepSeek plus an open security scanner |
| JasonYip | A model plus something in the ARTEX class |
| cco | A jailbroken model around the size of that Qwen. His own site gets hit every few days |
| Avedge | A model he hosts. He says game cracking uses the same path |
| connor123 | His guess: most of it is domestic open models |
| JoeDH | dsh took apart his own product's protections. ds4.1, pointed at two competitors, thought it had cracked the paywall and had not |
| HFX3389 | Foreign models refuse cracking, reversing, and attacks |

The names stop here. The thread does not include a procedure, and this post will not add one.

## The holes were already there

paranoid945 describes the previous era. Shipping speed beat everything else. If it worked, it shipped. Before AI, attacks cost too much and paid too little, so the debt could sit.

rb6221 calls it AI-generated sludge coming due. yusf and KING754 move the subject back to people. The sludge was written by hand. KING754 was in an old project the Friday before: weak passwords, missing checks, endpoints left open, permissions that appear and disappear. He also reports a sighting. The machines that flooded a CDN, last year and this time, included a lot of Jiangsu addresses. That is what he saw. It is not a census.

jimrok and isnullstring use the same ordering. Business, market, and user counts came first. Rehtt compresses it to a sarcastic thanks for agile development. oed says nobody cares about security until it is at their throat.

shenzhenhk's line is: if the attack worked, the bug was real and should be fixed. creepersssss makes the same line harder. Bad work should be repaired. Do not wait for the state to remove attackers from the physical world.

Keep both. "Old debt" explains why aging products are bursting. "Thousands of mosquitoes," and bugs in software that is not sludge, explain why clean code gets hit once scanning is cheap.

## Eighteen people say it already hit them

![Patching at night, after the scan has already come inside](../../assets/inline-v2ex-bigtech-crack-era-02.jpg)

Ten people describe a company, a cloud account, or a site.

| Who | What they report |
|-----|------------------|
| connor123 | Attack logs every day since September. A simulated exercise that night, production the next day |
| LoNeZ | A company's config store was taken, then the git repo |
| FrankAdler | Someone was on the internal network and went through production. Permissions are being pulled in |
| Pbe2RsrnVcPrF | They got into EKS. Tokens, keys, and config went with them |
| egfegdfr | A formal notice the week before last. Several CAC notices this year |
| lefer | Isolation held. Only fake data from a test environment was pulled. The lead then rebuilt the modules |
| cco | His own site is hit every few days |
| SURA907 | A small shop, hit since the middle of last year |
| huyudong1991 | An AI crew stayed on a small project for days. Fix one bug, another appears overnight |
| darkengine | Two foreign subscriptions emailed him that week, admitted an attack, and told him to rotate passwords and keys |

Five people describe a client or a shipped program. jko123 is patching his own software. seven123's video player was hardened more than once and cracked again within days. JoeDH says a model opened his paywall and did not open two competitors'. ntedshen saw a game decompiled as soon as it launched, with mods everywhere. HQKM's project was taken to Southeast Asia and run as a private server.

Two people report marketing calls. That is not proof of a breach. kvchiu's number was only registered with large products. euronx's data SIM was quiet for two or three years, then busy for a few weeks. He remembers using it for Meituan and Ele.me. The timing matches. The cause is not shown.

One person was not breached. He was buried in a report. yaaaaaak says a customer's engineers ran an AI scan, did not read it, and sent over a huge document demanding fixes. He calls it a gorilla with a machine gun.

Of the eighteen, lefer is the one who states a loss ceiling. What held was isolation, not a claim that the code was beautiful.

nc says Tencent at least has not had a database dumped, and links a paper about WhatsApp phone numbers being scraped. tealerK and GalaxyVIP answer on the spot with QQ-to-phone social-engineering dumps. I have not checked the paper, and I have not checked how far those dumps go. Those three are an argument, not a finding. Vesc adds a game aside: a DNF client was simulated, the official response shut the project down, and only the level-110 version was still updating.

```mermaid
xychart-beta
  title "Where the 18 say it hit"
  x-axis ["Company or cloud", "Client software", "Personal number", "Customer report"]
  y-axis "People" 0 --> 12
  bar [10, 5, 2, 1]
```

## Four people honestly think security jobs just got good

baizheng says a new purge started in September, banks and rich tech companies get hit first, and the jobs stay hot through the first half of next year. dwhh says a shortage means hiring, and attackers should adopt AI. debusycat says it is good for employment. Daybyedream says security pay went up.

Only the start of that calendar matches anyone else. connor123 also says the logs run from September. Nobody demonstrates the end date.

Three people are sarcastic about "at least there is work." levelworm laughs that the workload means no layoffs, then says the people who used AI to kill other jobs will be laid off and go do it again from outside. someonesnone says how nice that they have jobs, and elsewhere reduces the industry to who paid for the better shield, who paid for the better spear, and who has a hidden model. strobber16 asks if it is too late to switch into security, with a sarcasm mark.

Five people say the jobs did not get better. patrickyoung: blame sink, low pay, too much work, and management that does not care. DUNAI edits baizheng in place: hot is wrong, it is grind. looking0truth: the security profession is already dead, and the thing you can sell on this wave is a WAF. haoyunyinglai: the country still does not take it seriously. erwin985211: too late to switch, it is AI attacking and AI defending. In an interview he asked whether their meetings were AI talking to AI. Both sides laughed.

hoky is outside this dozen. His advice is short. Buy a WAF to get through the week, then fix it slowly.

## Who holds the model

![A model running locally, so the spear and the shield can be the same machine](../../assets/inline-v2ex-bigtech-crack-era-03.jpg)

This argument is small and dense. Four people's main vote lands here. Add the people who named a model, and about thirteen are on the same question.

GyroZeppeli13 wrote five replies, and the position moves. He starts by calling open weights a boomerang for the people who shouted down labs that refused to release large models. He then says stop calling the victims guilty: almost nobody cared about code quality or security. He later grants the other side their point and pushes it to "everyone should have the nuke, or you cannot rest." He adds that scary news changes nothing until it reaches your face, and that the offense-defense gap will spill into geopolitics and biology.

aogu555 is the line worth keeping. Open weights at least let practitioners test and fix on their own, and a new balance follows. Closed weights do not mean the bugs are gone. A few people scanning in private with a closed model, and not telling you, is worse. Betting the balance on their morals makes the boomerang larger.

unused changes the metaphor. A nuke is offensive and hard to stop. AI does both. Everyone holding a knife and a shield is safer than a knife held by a few. He leaves a door open: if defense becomes much harder than offense, the current architecture has to be rebuilt from the bottom.

Cu635 straightens the history. Breaches were common before open models. Closed models get used as attack tools too. The hand-written sludge was fed into training data.

I stand with aogu555 and unused.

Network security and software security are about to matter a great deal. The danger and the opening are the same event. Once attacks are cheap, foreign closed models refusing the work does not make the attacks stop. The paths named in the thread are domestic open weights, self-hosting, and jailbroken builds. A defense that waits for security headcount, or for a closed lab's morals, is waiting in an empty window.

If you have the means and the skill, adapt an open model locally. Keep the use on your own product. Scan your own endpoints. Pull apart your own hardening. See what a paywall still stops. Then fix it. Point the spear at yourself first. That is how the shield gets built.

Individuals and small teams will not be handed the channel that gives cyber models only to vetted defenders. An open model you can change is that channel.

People who sell client software already have examples in the thread. A player's hardening lasted days. A product was carried off and run as a private server. A paywall fell to a model, and someone says a competitor's did not. Judgments that live only in the client will not hold. Accounts, payments, and checks on the server still do. JoeDH testing competitors is his report. I have not verified it, and it is not something to copy. Running the same test against your own product is the part worth taking.

## What you can actually take from the thread

![An old system pulled back off the public internet](../../assets/inline-v2ex-bigtech-crack-era-04.jpg)

| Move | Who | What it buys |
|------|-----|----------------|
| Isolation, so a pull stops at fake data | lefer | A ceiling on the loss |
| Old systems onto the internal network, over a VPN | xdzhang | Holes that will not be fixed in time |
| A WAF now, patches after | hoky | The weeks you are being hit |
| Do not comfort a small team with big-company review | Oktfolio | Small shops are full of holes |
| Test yourself with a model you control | aogu555, JoeDH | People who can adapt a model |
| A police report does not replace the patch | creepersssss | Three people want arrests instead |

Those three are watzds, sn0wdr1am, and hpu0708. Using a bug is still a crime. Find the person instead of patching forever. If this many companies are being hit, why has nobody filed a report.

creepersssss does not say the crime is fake. He is talking about order. Fix your own hole. Arrests are the other hand. They do not close the endpoint you have to ship tonight.

findex widens it. Hardware vendors, software vendors, and service companies are all being tested, and this is the start. Read Oktfolio next to huyudong1991. Large companies have review and stop a lot. A small project does not survive a crew that stays on it.

Four more people put their main vote on "both sides are AI." hazardous says let the models fight. BenCoper says customers only ask how to stop AI, and human-versus-bot is over. moon2a says the pace feels like a game. MoeDisk says it is AI versus AI. BenCoper also has a field report: a customer who had not been broken all year watched a sister company get breached, install the product, and see a crack on Telegram inside 24 hours. The original poster agrees with this side.

## How the rest were filed

Fifteen people never entered the judgments above. 1145148964 asked which model. hui128 linked an Alibaba prompt-phishing thread. endsville called that link a stretch. HumbleMoses echoed the mosquito line. BanShe said everyone is in the same place. lzlsl and liuidetmks told jokes. woodfizky and air93610 wrote cyberpunk. uni wrote about "clearing out the old." darklost guessed whether V2EX itself had been hit. mir490005 said he would like to run a private server too. bigbenniu asked for security stocks. onemorechance asked if security was alive again. imicksoft said people used to fight to enter big tech, and big tech is now using AI on everyone else.

The thread hui128 cited is [1261106](https://www.v2ex.com/t/1261106). It is not checked here.

The other eighty-two people are the rows above. Seven people posted more than once: connor123, KING754, levelworm, someonesnone, GyroZeppeli13, BenCoper, and DUNAI. Extra replies were not extra votes. They are in the sections.

## Do not treat these as established

Tencent, Dewu, or SF Express stopping work, losing money, or punishing staff. A purge that lasts through next summer. Jiangsu addresses being special. Marketing calls meaning a big-company breach. The WhatsApp paper, and how far any QQ dump actually goes. A science-fiction timeline from 2030 to 2070.

All of those sentences appear in the thread. None of them is yet a fact you can decide on.

## Related posts

- [[openai-daybreak-gpt-56-cyber-defense|The defense window is narrowing]]
- [[selling-software-still-a-business-ai-vibe|Selling software is still a business]]
- [[self-host-mail-server-local-llm-antispam|A local model as your own line of defense]]
