---
title: 'How much AI-written code should you review? Go by risk'
description: 'Of 94 replies, fewer than one in ten review AI diffs carefully, yet they got the most likes. Review by risk, and check six things every time.'
pubDate: '2026-10-14'
heroImage: '../../assets/cover-ai-code-review-ratio-en.jpg'
tags: ['工程', 'LLM', '效率']
lang: en
translationKey: 'ai-code-review-ratio'
---

> Source discussion: [When AI writes your code, do you check what it changed every time?](https://www.v2ex.com/t/1247211) (V2EX, 96 replies)

A user on V2EX asked a question many developers face every day. After AI changes your code, do you read the diff line by line, or try the feature and commit if it works?

A few lines is fine. A change across a dozen files is exhausting to read. Skip it entirely, and you worry it quietly changed something it should not have.

Underneath, this is a question of proportion. **How much AI-written code should you actually review?**

## The comments: fewer than one in ten review carefully

![How the 94 replies break down](../../assets/inline-ai-code-review-ratio-01-en.jpg)

Leaving out the original poster's 2 replies, the 94 others split by what people mainly do.

25 barely look. They just test, or they check the result. #86 describes a common arc. At first he watched closely. Then he glanced occasionally. Now he does not look at the code at all. He only does acceptance.

21 skim. They look at which files changed, whether the structure is right, and whether the plan drifted.

13 go by risk. Production, company code, and core logic get reviewed. Toy projects and front-end code do not.

9 have AI review AI, or they cross-check with several models.

Another 9 cannot read it, so they do not look. #21 put it most painfully. If you can read it, you can choose not to. If you cannot, you have no choice.

Only 8 review carefully.

Yet the most-liked reply in the thread is #3, with 15 likes, and it came from that small group.

> Of course I review it. Do not rush to ship. Pour a cup of tea and read it slowly. Some people say they never look, and there is no need to compete. **I review because if there is a problem, I would spot it. They do not, because if there is a problem, they would not.**

## Whether you review is really three questions

The disagreement in the thread breaks into three different issues.

**First, can you keep up?** #85 says that if you review properly, one day's generated code would take a week to read. Since AI arrived, the time allotted for tasks has been squeezed hard.

That is not an excuse. SmartBear ran a [code review study](https://smartbear.com/learn/code-review/best-practices-for-peer-code-review/) on a Cisco team. It covered 2,500 reviews and 3.2 million lines. The finding was this. **The ability to find defects drops sharply once a review goes past 200 to 400 lines. Going faster than about 500 lines an hour misses a significant share of defects.** An AI diff that touches a dozen files and over a thousand lines is already beyond what a person reviews well.

**Second, can you understand it?** #21 says that if you cannot read it, you cannot review it. #3 and #82 turn that around. #82 said that if you do not read it now, you will not be able to read it later. #53 said that without reading, you soon forget what the project even looks like. #55 said the business changes fast, and if you do not read the code you will not know how to change it next time. **Not reading makes you less and less able to read.**

**Third, who is responsible when it breaks?** #8 says they do not review their reports' code, because the report takes the blame. When AI-written code breaks, can you tell your manager the AI wrote it? #9 replied sharply. If your reports' mistakes have nothing to do with you, why not optimize you away? #27 reviews anything going to production, because if it breaks, pay gets docked.

## The data: AI means more code, not automatically safer code

Two sets of numbers are worth reading together.

Google's [DORA 2024 report](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report) surveyed 39,000 professionals. Each 25% increase in AI adoption was associated with 3.4% better code quality and 3.1% faster code review, but **7.2% lower delivery stability**. The report's explanation is that fundamentals, such as small batches and solid tests, have not become less important because of AI.

Veracode's [2025 GenAI Code Security Report](https://www.veracode.com/blog/genai-code-security-report/) tested more than 100 models. **In 45% of cases, the generated code introduced a vulnerability at the level of the OWASP Top 10.** Defenses against cross-site scripting failed 86% of the time. What belongs next to that number is this. **Newer and larger models were not meaningfully more secure.**

Both sets of data are dated, and models keep improving. They still make one point. A functional test proves the code runs. It does not prove the code is secure, and it does not prove it is stable.

The thread has a real lesson too. #63 said he used to not look, and then changes caused several serious incidents in production. Now he reviews, and he runs a few more rounds of AI review.

## My answer: measure the ratio by risk, not by lines

![Measure the ratio by risk, not by lines](../../assets/inline-ai-code-review-ratio-02-en.jpg)

There is no fixed review ratio. To decide how closely to read a piece of code, ask two questions. **How bad is a mistake, and how easily can you roll it back?**

**High risk** covers payments and money, authentication and permissions, data migrations and deletion, security-sensitive input handling, concurrency, public APIs, and changes to existing core logic. **Read it line by line**, and ideally add a security scan. #84 put it this way. Put in charge of the company's payment service, and try not reviewing.

**Medium risk** covers ordinary features and internal APIs. Check the structure, the approach, and the blast radius. Spot-check the key paths. Make sure tests cover it. That is #37's approach. Leave the detailed logic to tests, but look at which modules changed, how wide the impact is, and whether anything drifted.

**Low risk** covers interface styling, scripts, and internal tools. Look at the file list, run the tests, and check the result. #64 says that for front-end code, click around in the browser. If nothing breaks, it is fine.

**Ignore** covers toy projects, proofs of concept, and throwaway scripts. If it runs, that is enough.

By lines, maybe only 10 to 20 percent gets read closely. By risk, **100% of high-risk code should be read by someone**. That ratio is my own rule of thumb, not research data. It is more realistic than reading everything, and safer than reading nothing.

## Six things to check every time

Whatever the tier, six things are worth checking on every change. They are cheap, and they do not require you to understand the implementation.

1. **Which files changed**, and whether anything sits outside the scope of this task. This alone catches the fear that AI quietly changed something it should not have.
2. **What was deleted.** Removed code often hides more risk than added code.
3. **Whether tests were modified.** #18 admitted that at first he reviewed, then he could not keep up, so he let it make the tests consistent with themselves too. If AI changes the tests so they pass, a passing test proves nothing.
4. **New dependencies.** Every new dependency is an entry point in the supply chain.
5. **Config, secrets, permissions, and continuous integration.** Were any of them touched?
6. **Database migrations, data deletion, and bulk operations.**

## Making a diff reviewable beats grinding through it

![Reviewing an AI change without drowning](../../assets/inline-ai-code-review-ratio-03-en.jpg)

If a person can only review a few hundred lines at a time with any effect, then grinding through a 2,000-line diff is the worse option. Make each review smaller.

Agree on the plan before any code. #71 aligns on the change plan first, then just checks that the result did not drift. #47 only checks whether the requirement was understood, what the plan is, and whether tests cover it. Reviewing a plan is far cheaper than reviewing code.

Stage what you already changed, then let AI edit. #29 stages the previous changes first, so the diff contains only this change.

Small commits, and small pull requests. #28 has AI split the work into fine-grained commits, and keeps each pull request to a few files. Then a scan of the diff is enough to see whether it smells wrong.

Have AI explain what it changed and why. Reading an explanation is faster than reading code. Ask about anything that is unclear. That is #41 and #89.

Let AI do the first pass, and have a person take the high-risk points. #83 has code written by Claude reviewed by GPT or DeepSeek. #80 lets AI review first, and only reads the open issues it raises. Models from different vendors are less likely to share the same mistakes. That is my inference. Someone still has to judge what the AI found, and someone still has to sign off.

## One test

#65 offered a useful test. Efficiency and fully understanding every detail cannot coexist, so #65 confirms just two things.

> 1. I still have control over the project.
> 2. The code as a whole will converge over time.

If both answers are yes, reading a bit more or a bit less is fine. If either one starts to fail, it is time to stop and read more.

## Closing

How much AI-written code should you review? **The file scope and those six items, every time. High-risk code, 100%, line by line. Ordinary features, the structure and the approach. Low-risk code, the result.** Then use small pull requests, an agreed plan, and a cross-review by AI, so there is less to read each time.

The line from #3 is worth reading again. People who do not review are often not confident. They would not spot a problem even if one were there. Reviewing code is not only about finding bugs. It is how you stay able to understand your own project.

## Related posts

- [[what-can-programmers-still-do|What can programmers still do now that AI writes code?]]
- [[judge-dev-ability-in-ai-era|When Everyone Uses AI, How Do You Judge a Developer?]]
- [[github-malware-cracked-software|GitHub has malware too: one download, every account lost]]
