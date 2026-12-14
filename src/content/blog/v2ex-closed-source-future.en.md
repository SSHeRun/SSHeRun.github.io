---
title: 'Does Closed-Source Software Still Have a Future?'
description: '101 replies, 55 people. Drop the author and 7 people who never answered, and 47 each cast one vote. 12 say the client is done. 15 move the moat out of the code.'
pubDate: '2026-12-14'
heroImage: '../../assets/cover-v2ex-closed-source-future-en.jpg'
tags: ['思考', '创业']
lang: en
translationKey: 'v2ex-closed-source-future'
---

Source: [Does closed-source software still have a future?](https://www.v2ex.com/t/1261179) (night5inger, Programmer node, 101 replies, 55 people. Posted 2026-12-01 10:50, last reply 12-02 19:45, all times CST)

He downloaded OpenIdea. It felt close to IntelliJ IDEA, plugins included. He thought a replacement was a matter of time, then folded that into a method: spend tokens, let the model write, let the community test and file issues, copy what you still lack, and catch a closed product quickly. Closed software has no volunteer test crew. So he asked whether it still has a future.

The second half asks something else. If you open the code, are you just feeding the models? Licenses do not stop training. He called human work the low-hanging fruit, and open source a grave programmers dig for themselves.

Most of the thread answered the first question.

## 47 people, one vote each

![The maintained machine, copies by the door](../../assets/inline-v2ex-closed-source-future-01.jpg)

The author wrote 27 of the 101 replies. Those stay out of the crowd count. Of the other 54 people, 7 never took the question: three reviewed OpenIdea as a product, one waited for a clone of a photo editor, one told him to just use Light Craft, one dropped a link to an open-source todo app, and one asked what Tauri is good for.

That leaves 47. Each person keeps the sentence they leaned on hardest.

| Main line | People |
|-----------|--------|
| The moat sits outside the software | 15 |
| The client and the tool category cannot hold | 12 |
| Closed source still stands | 10 |
| Open versus closed is the wrong question | 6 |
| Worry about the people, not the license | 3 |
| A new build every day, and he will not run it | 1 |

15 + 12 + 10 + 6 + 3 + 1 = 47. The largest bucket is 15, under a third. The people who bury the client are 12.

```mermaid
xychart-beta
  title "47 people, one line each"
  x-axis ["Moat outside", "Client fails", "Closed holds", "Wrong question", "Worry about people", "Will not update"]
  y-axis "People" 0 --> 16
  bar [15, 12, 10, 6, 3, 1]
```

## 15 people moved the moat

The software can stay. What they will pay for has left the source tree.

| Where they put it | People | Who |
|-------------------|--------|-----|
| Workflow, ecosystem, upkeep, knowing the next version | 4 | zxjxzj9, quxiaojuncuiyue, mooyo, arac |
| Cloud, models, subscriptions | 4 | Zarhani, codehz, Kirkcong, ntedshen |
| Brand, service, marketing | 3 | aitobox, wsseo, la2la |
| Platform and network effects | 3 | summerLast, uni, saySilence |
| Patents, power, and cloud, said in one breath | 1 | sn0wdr1am |

zxjxzj9 used Office. Governments, companies, and universities run a workflow through it, so it stays. PowerPoint often sits outside that workflow, and replacements are easier to accept. Blender can model. Film and game delivery still leans on Maya and 3ds Max plugins and formats. He named 3ds Max biped.

quxiaojuncuiyue said a decompile cannot refill an ecological niche, the years of polish, or the maturity. A clone is a new product. Distribution, the installed base, and next year's roadmap do not come with the feature list. He also thinks the thread overrates the crowd: the open projects that last are tied to their upstream and downstream, and to a few people who can see ahead.

arac kept it short. You know what Photoshop looks like today. Adobe knows what it looks like next. History, judgment, and commercial customers are what a vibe-clone crowd does not have.

![The client cracks. The server stays in the back](../../assets/inline-v2ex-closed-source-future-02.jpg)

The cloud-and-model four walked the local installer out of the room. Zarhani wants to sell cloud services and cloud AI. codehz said: go clone Claude. Kirkcong added that the Claude app is the cheap part. The servers and the trained model are the expensive part. Using a model to crack a model is distillation. ntedshen looked at the invoice: software is a subscription, so you are buying a private token allotment. Adobe already looks like Firefly. Strip the AI features and the rest of the changelog is nearly empty.

aitobox called code a liability. More code, more debt, unless it turns into a service someone pays for. He put operating systems, Office, compilers, and databases in the same pile: a mountain of code is a weak moat. What remains is brand, service, and staying with the user for a long time. He thinks small companies have the better decade, because the big piles of code are depreciating. A flagship product has to be hard to leave. AI writing tools and video generators have no switching cost, and no sharp reason to pick one. His old example is Red Hat: a very similar open-source market, a commercial layer on top, an acquisition at the end. He still thinks the play is worth studying.

summerLast added the qualifier that matters. He was talking about local, single-machine software. A product with network effects does not lose people over one feature. They move when the cost is low and when the things tied to it move too. uni asked whether Honor of Kings is open or closed, and how much it makes in a year.

saySilence turned the arrow around. He thinks open source is the side with no future, because a company can clone it. Closed source keeps a platform. Third-party clients for Bilibili and NetEase Cloud Music can copy the app. They cannot copy the network. An individual developer, in his account, is labor. Closing the source and polishing the interaction still leaves you easy to copy, because a person has no scarce resource and no platform. Someone ships 20% of the features, charges less or nothing, and the users go.

sn0wdr1am refused the "any day now." Oracle, CAD, Photoshop, Matlab: are those about to fall too? He compared an open photo editor to a car built by hand, with the industrial car still on the road. When Adobe tightened up on pirated copies, short-video feeds filled with complaints, which means production work was still on the original. His ending: the question does not mean much. WeChat is closed. WeChat has a future. The threshold dropped on both sides. What keeps an advantage is patents, power, cloud, and an ecosystem.

## 12 people say the client cannot hold

![A sign is harder to copy than a feature](../../assets/inline-v2ex-closed-source-future-03.jpg)

The evidence splits into three groups of four.

Some watched a crack, or did one. jackOff pointed at GTA, taken apart in a relay by players, and at old games written in assembly. Extracting the asset library is where human reversing stalls. The moat he has left is an algorithm that stays on a server, and after that, the law. GavinZZ spent half an hour with an agent, unwrapped a QQ Music encrypted file, and dropped it into his own player. He does not pass it on. The law, he said, reaches the crack people can see and redistribute. moooooooo cracked paid extras in an indie app. The extras were already in the client. heftyMan fit it in one line: reversing is this strong, so what is closed source for.

Four people have already switched or rebuilt. HTravel disliked his input method, pointed a model at the open-source Rime, and had macOS, Windows, Android, and iOS in about three days. He does not care how the existing front ends are written. He looks at the behavior once, confirms a spec, and lets the model implement it. Source is hard to merge, so he opens it when a bug will not yield. The question he actually asked was whether open source has a future. chengkai1853 said the paid apps on his Mac are already open-source replacements. Model maintenance makes him less afraid of an abandoned repo. If he dislikes something, he clones it and changes it. tool2dx has a full phone screen of APKs a model wrote. They are enough for him. yuyachen wrote one sentence: through AI, people already have software freedom.

tool2dx also said the other half, and the vote sits on the second half. Building from a wish will not beat a classic closed product that already found a path customers stay on. What scares him is the copy: a good closed product still cannot stop a one-to-one clone. Selling that clone is, to him, the shortcut, and he thinks it is a poor one.

The last four are short verdicts. eagleoflqj: a pure client has no future; anything that needs a server and private data can hold for a while. noErr: an existing program is an existing design document, and the copying disgusts him. feather12315: tools have no future; algorithms and software are cheap; compute and data remain. V2Try: then single-player games are finished too.

eagleoflqj is the line that matters if you ship a desktop app. Features that live in the installer are already being opened. Accounts, private data, and the server were not buried with them.

## 10 people say closed source still stands

findex and guanhui07 answered with one word: yes. wupher also said yes. His yes points at spear and shield: Anthropic and OpenAI have not fallen. That is a model company, not an IDE.

Two people will pay for upkeep. dimlau is afraid of open source. Models will leave a lot of repos that are dead and still listed, and judging which one to trust got more expensive. Someone with a job to do, who does not want to build it, lands on a closed product with a team that keeps it. He would rather pay for another person's focus. gitlight maintained a narrow tool for two months. It ate his evenings and paid poorly, so he stopped. His conclusion flips the other way: a closed product that is still maintained has more of a market. Treat the work as a service. Users care about the experience.

sir283 brought his own books. Qingfeng, while open, had tens of thousands of downloads and zero income, and someone copied it and accused him of copying them. He closed it and charged. Income showed up. The accusation stopped. A second project, an Android emulator for old Bubble, Java, and Symbian games, was going to be sold on Xianyu. The demo video was reported. People demanded the source and harassed the shop. He opened it. Tips: zero. A copy appeared on Bilibili and charged money. Compatibility fixes he had published, which nobody else had published, were taken into a private sales channel. His line: open source, done by one person, is high risk and low return. iv8d was shorter. Love does not keep the lights on.

darkengine named the room. Every example in the original post lives inside the programmer circle. He has not seen a woman vibe-code a beauty app because the paid one costs money. He has not seen a dentist vibe-code a booking app for the same reason. So commercial software still has a path. The author replied that a dentist would not use an open-source booking system either. darkengine took that as the point: then closed, commercial software still has a way through.

archxm looked at operating systems. Windows, macOS, and iOS are still closed. Open-source desktops have lost on interface for years, and he does not believe a model-drawn interface is usable. Pending was blunter: Linux is free, so go make it as pleasant and as common as a Mac or Windows.

## Six people say the question is aimed wrong

dcatfly asked what "future" means. Users do not pick a license. They pick a problem solved, and a price. AI lowered the cost of making software and did not take it to zero. Prices move. The old result does not flip just because everyone has a model: Linux did not beat Windows on personal computers before this, either. A community that tests and files issues is a cost the users pay. A closed product can collect issues too.

zyxcompany used two lines. The pain is still there. Programmers are the ones who care about the license. People doing the work care whether the job gets done.

junie365 watches V2EX recommend vibe-coded open projects every day, mostly copies of something that already exists. A todo app is easy to clone. TickTick did not die from that. Notes apps did not either. He thinks programmers stop at "I built it." Building it is one step. People work with other people, so they use the tool the rest of the group will use.

iOCZS and VeteranCat reversed the cause. A closed product did not win because it was closed. It won, and closed happened to be the shape. VeteranCat added that business, read with a programmer's habits, does not yield much.

testsb rewrote the title: asking whether closed source has a future is asking whether software development has a future. Later he said both sides survive, and both will struggle to rebuild the old height, because a copy is cheap.

## The author drew the boundary nine times

![A new build every day, and he will not update](../../assets/inline-v2ex-closed-source-future-04.jpg)

Four other people sit outside those buckets. ugpu said software has a future and code does not, and most programmers do not. He means interface, interaction, and whether the thing is actually useful. Voren said the worry is whether programmers have a future, and that burning tokens for fun is just fun. liuidetmks said the industry is basically at the end of the road. dabbit is the one vote about versions: models file the issues, models open the pull requests, a release lands every day, there is no project management and not enough testing, and he stays on a stable build.

Of the author's 27 replies, 18 keep the original claim. Closed products on the tool side get pressed by a community. Small software no longer has an open/closed difference. Interface and interaction can be copied. A narrow market is safe for a while because a community never forms.

Nine replies are the exceptions he drew himself.

OpenIdea cannot replace heavy daily use. Light use is fine. He linked v0.1.56. A small vertical market does not grow a community. In a business market, code is not an order; the industry has to come along. After darkengine's dentist, he agreed a dentist would not adopt an open booking system either. Where competition is thin, the iteration method does not change the result. Brand, support, and service are not things a bare repository does. If a company supplies them, the contest has moved up to the whole product. WeChat can afford a team. Once the subject is the team, the brand, and the channel, open versus closed goes empty.

The hard line for an independent maker is in that same stretch. WeChat can keep an edge with a professional team. The products put out by independents and small teams on V2EX, he said, sink.

He also split the audience. Most people use what the people around them use. The ones who leave a closed product over details are the ones who care about the product. A closed product with no distribution and no brand gets replaced. Office is still here. LibreOffice already covers a lot, and Office has lost users like him. It has not lost the offices that run on it.

The people who actually opened OpenIdea do not carry the headline. MonkeyJon said it uses less memory, and did not say he works in it. CodeCodeStudy uses it to read code. It opens fast and still uses a lot of memory. WebKit said the idle footprint is smaller, then the compile and the toolchains come up and the memory matches IDEA, with more stutter, and with no real advantage. Those three are outside the 47. The witness in the title never stood up in the thread.

## Three things worth keeping

First, the thread did not bury closed software. Twelve of the 47 buried the pure client and the tool category. Fifteen put the valuable part in workflow, cloud, brand, or a platform. Ten still see buyers for maintenance, and they still see open source losing on interface and on income. Six think the user is not choosing a license at all.

Second, the boundary got written down. eagleoflqj and summerLast: local, single-machine, no network effect, that is the exposed side. Servers, private data, the cost of moving, and the people and files tied to the product are still there. jackOff put the law last. It reaches redistribution. It does not reach one person opening their own client at home. GavinZZ and moooooooo already did that.

Third, one-person open source was not offered as a living. sir283's two projects had the downloads, zero tips, and the code walking off to be sold. aitobox put the hope in brand and in staying with users, and he thinks a small company is lighter than a big company's code pile. Neither of them said: publish the repo and the community will finish the business. The author, in reply 74, put independents and small teams in the group that sinks.

The floor numbers behind the 47 are in the note from the day the thread was counted. The table can be checked reply by reply.

## Related posts

- [[selling-software-still-a-business-ai-vibe|Is selling software still a business?]]
- [[software-not-valuable-ai-era|Is software worthless in the AI era?]]
- [[v2ex-ai-not-equal|AI did not make programmers equal]]
