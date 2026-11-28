---
title: 'Why AI suddenly got good at math: humans prune with taste, AI prunes with verifiers'
description: "AI is solving open math problems this year. Humans prune with taste, models prune with a verifier, and a failed try becomes the next hint."
pubDate: '2026-10-24'
heroImage: '../../assets/cover-ai-getting-good-at-math-en.jpg'
tags: ['LLM', 'Agent']
lang: en
translationKey: 'ai-getting-good-at-math'
---

> Source: [AI Is Getting Good at Math. Here's Why.](https://latent.space/p/ai-is-getting-good-at-math/) by Ankit Maloo, Latent Space, October 23, 2026. Also drawing on OpenAI's [unit distance announcement](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) and the companion paper by outside mathematicians, [Remarks on the disproof of the unit distance conjecture](https://arxiv.org/abs/2605.20695) (with commentary from Gowers, Tsimerman, Alon and others).

AI's record in math this year is a little startling. As the essay tells it, in May an internal OpenAI model found a counterexample to the unit distance conjecture that Erdős posed in 1946. The problem had been open for 80 years, and almost everyone believed it was true. OpenAI then published a proof of the Cycle Double Cover problem, CDC. By July it had solved ten more open problems. In September there was a proof related to Navier–Stokes. On the Anthropic side, there was a formalization of Fermat's Last Theorem, and an improvement of bounds related to the Riemann hypothesis.

The question the author cares about is practical. **Can we predict which problem these models will solve next?** If AI solves problems in a different way from people, pinning down the difference tells us where to point it.

I read the essay twice. I think the framework reaches well beyond math. It is useful for anyone who puts an agent to work every day. The first half below covers the essay. The second half is my own take.

## The essay

### How hard is a problem: the hints it needs, and the work between them

A plain model goes like this. Solving anything takes a sequence of hints, which are the key insights. Between the hints sits a lot of work.

> Insight → effort → insight → effort → solution

An expert needs fewer hints than a beginner, because the expert brings more background. Tim Gowers, a Fields medalist, used a similar idea when he commented on the unit distance disproof. **The difficulty of a proof is the shortest sequence of hints that would let an expert reconstruct it.** The hints he wrote for unit distance were just three. Look for a counterexample. Take the best known construction and generalize it. Try number fields of increasing degree, but work with prime ideals of bounded norm.

He also offered a half-serious formula. Difficulty is about \(2^k + t\). \(k\) is the number of hints. \(t\) is the work of developing those hints. The jab in the essay is fair. This is the sort of formula that looks rigorous until you try to put a number into it. The point still stands. **Difficulty grows exponentially with the number of insights a problem needs.**

What a hint is worth depends on two things.

How unlikely it looked before, and how obvious it looks after. Look for a counterexample is the classic case. It is obvious in hindsight. Almost no expert considered it beforehand.

Its place in the sequence matters too. Hints are ordered. The third becomes usable only after the work on the first two has gone far enough. That is why brute force fails. Listing a thousand techniques and trying every combination does not work. There are more combinations than atoms in the universe.

### Humans search breadth-first. AI searches depth-first

![Humans search breadth-first, AI depth-first](../../assets/inline-ai-getting-good-at-math-01-en.jpg)

Human mathematicians search breadth-first. They generate many directions, probe each one shallowly, drop most of them, and commit to a few. The reason is practical. Developing an idea takes months, so you need a reason to believe it will pay off before you bet on it. By the essay's estimate, at three months an idea, a researcher gets perhaps twenty serious bets in the most productive decade of a career.

AI does the opposite. It searches depth-first. Give it a hint, and it pushes all the way to something that looks like a proof. Whether that proof is correct is a separate question. Run ten agents in parallel, and you get ten attempts carried to the end. Left alone, that yields a lot of beautiful false proofs.

That sounds wasteful, until you add an automated verifier that picks out the finished trajectories that are correct. With a verifier, spending enormous compute on an uncertain idea becomes rational. Within minutes you know whether a path works.

Then comes the key flip. **If you can find out in five minutes whether a hint works, how good does the hint need to be?** For a human the bar is high, because a test costs months. For a model the bar nearly vanishes. An ordinary idea, an unlikely idea, and a half-formed idea are all worth a try.

There is one cost. **A verifier only judges an argument that has been finished. It cannot tell you whether an idea still on the way has a future.**

### A failed attempt is the next round's hint

The model does not need a clear direction before it starts. Pretraining already gives it a prior about the history of the problem, and about earlier attempts. More importantly, **every failure can go back in as a negative hint.** The system keeps accumulating which paths have been walked, and why they do not work.

![The solving harness: failed attempts become the next round's hints](../../assets/inline-ai-getting-good-at-math-02-en.jpg)

From the prompt OpenAI used on the CDC problem, the author reverse-engineers a harness with three roles.

The drafter writes the prompt for the solver. The content comes from the model's prior, from the errors of the previous round, and from paths that already went nowhere. The solver produces one candidate proof, or many. It can open many sub-agents in parallel. The verifier checks whether the argument holds, and whether it really proves the conclusion that was asked for.

The sentences in that CDC prompt are telling.

For this task, **first assume that a complete affirmative proof exists.** That stops the model from giving up early just because this is a famous open problem.

There is a long list of substitutes that do not count. A proof for a special class of graphs, a bounded-length variant, a reduction to another conjecture that is still unproved, a check only up to some graph size. None of those count.

Common failure modes are promoted to standing checks. Every candidate has to be checked for covering exactly twice, for a repeated edge pretending to be a cycle, for parallel edges, for a disconnected graph, and for circular reasoning.

There is also a line aimed at laziness the model has learned. **Do not return just because the current method failed, or because a sub-agent reports a gap at the level of a theorem.**

The author says that every line here is a failed path written up as an instruction.

### Unit distance, again: what was missing was staying power, not skill

Read the three hints from Gowers through the harness.

The first, look for a counterexample, is the hardest. Both the mathematical community and the model's pretraining prior say the conjecture is true. The author guesses that the drafter turned toward a counterexample only after the solver failed at a proof, again and again. Each failure made a counterexample a little less absurd.

The second, generalize a known construction, is a standard move. The amount of work is enormous. And what gets generalized is a counterexample that almost nobody was looking for.

The third, number fields of increasing degree, is a standard tool once the first two have built the space for it.

The most interesting part is the story of Jacob Tsimerman. He is a number theorist. He recently joined OpenAI. He had tried to construct this counterexample before. He had even considered increasing the degree. Then he stopped. His own words were these.

> A very scary dynamic, hard to think through the analytic regimes and retain guiding intuition, consumes much time and frequently doesn't work out.

What stopped him was not a lack of ability. It was the normal reaction of a sane person who has walked in a swamp for weeks and still cannot see the other side. Psychology studied this decades ago. Metcalfe and Wiebe asked a solver, every fifteen seconds, how far they felt from the answer. On an ordinary problem, the reported progress climbed steadily. On a problem that needs an insight, the feeling stayed flat until the answer suddenly arrived. **An insight problem has no gradient. You do not know how close you are.**

So for an expert the question is double. Does anyone walk into this branch at all? After they walk in, can they stay long enough for ordinary skill to finish the work? The cost of staying is working memory, morale, and a career. For AI, this is exactly a large advantage. Tsimerman also said this.

> It's not just that they can try all known methods, but they can play for longer and in more treacherous waters than mathematicians without getting overwhelmed.

Gowers adds a detail in the companion paper. The first time he heard the news, he thought the model had proved the conjecture. He spent the whole evening adjusting his view of the world. The next day he learned it was a disproof, and he felt relieved. A counterexample can be imagined as a computer trying many things and, at some moment, happening to hit one. A proof often needs a large idea that is new.

### This year's models added three capabilities

The author thinks this year's models stacked three capabilities.

Chaining primitives. A thing built at step 1 can be used at step \(n\) of a long task. This lowers \(t\).

Self-verification. Inside a trajectory, the model can catch a step that was written wrong. It cannot catch a step that is grammatically valid but leads nowhere. OpenAI trained mathematical verification on real examples at a large scale. This makes pruning cheaper.

Orchestration. Direct the sub-agents. Use memory to steer the direction. Rule out the wrong paths. Coordinate several agents. Negative hints accumulate this way.

### Which problem falls first: look at the branching

![Which problems fall to AI first: branching and insight count](../../assets/inline-ai-getting-good-at-math-03-en.jpg)

The formula from Gowers leaves one thing out. Exploring the tree of hints itself takes time. If each step has \(b\) plausible choices, and the problem needs \(k\) hints, that is \(b^k\) paths. People use taste and judgment to press the effective \(b\) very small. Most branches are dropped by default. AI has to walk nearly every plausible branch. It just walks them fast.

That yields a prediction. **The smaller \(b^k\) times the cost of compute, the sooner AI takes the problem.**

This explains why cybersecurity looked complicated and still fell first. Exploit chains already have precedent. The model only has to fill the slots. The branching at the intermediate steps is about 1 to 2.

It also explains why look for a counterexample is so strong. It presses both the solution space and \(b\) smaller at once. There is already a community organizing agents to look for counterexamples to every open problem.

There is one more implication. **AI is especially good at finishing.** The conceptual leap has already been made by someone. What remains is tedious, complicated calculation. The Navier–Stokes proof follows the route of Córdoba and Martínez-Zoroa to the end. It runs 166 pages. It used 10,000 agents, 300 billion tokens, and 88 hours.

The author also says something blunt. Labs will pick problems with a narrow solution space, in order to show off their models. Gowers thinks that if humans still hold an advantage anywhere, it is on problems whose search tree is both deep and wide, where even a computer cannot search without rigorous pruning.

### A split: how much a failure tells you depends on the belief behind it

Humans pick a method carefully, then spend months on it. A failed path is valuable precisely because someone believed in it enough to spend those months. When an expert clearly refuses a path, that refusal itself carries judgment.

An AI answer comes from walking every plausible path to the end. Failure is cheap. Most of it is naive. **The information in a failure is proportional to the belief behind it.** And we rarely get to see an AI failure, let alone understand why it failed.

So the author thinks humans and AI complement each other. **Humans are good at reducing the number of branches. Models are good at shortening the time it takes to prune one branch.** An expert can have a model run an idea from end to end before deciding whether to invest three months. A problem that needs many insights, a problem where \(k\) is large, is hard for both sides.

He closes by quoting Terence Tao. Solving a problem is a proxy for a deeper purpose of mathematics. That purpose is to develop our understanding. A result is an event for the community. It gets people explaining a new idea, and connecting it to an old one. **Publishing only the final answer mistakes the destination for the journey.**

### A side question: could AI think of general relativity?

Someone has proposed a test. Train a model on data from before 1901, and see whether it can arrive at general relativity. The author's view is that if people aim at this target on purpose, it will be quick. The number of hints it needs is small. The first is to treat gravity as geometry. That one move presses the solution space narrow. The mathematics after that is extremely hard, and it is exactly what models are good at. The model would first try gravity as a force, a field in flat space, and a tweak to the inverse-square law. Each of those collides with a fact already known in 1901. The most famous is the precession of the perihelion of Mercury. Each failure makes geometry a little more likely.

## My take

### 1. A verifier is the boundary of what AI can do

What moved me most in this essay is that it offers a mechanism for which fields AI matures in first.

A few days ago, when I wrote about OpenAI's essay on the eternal complement, I borrowed its split between depth and width. Math and software, fields where reasoning can travel far, get rewritten first. Drugs and chips, fields that need a large amount of empirical testing, move much more slowly. My explanation then was that a software test is a cheap simulation. This essay says that point through. **Depth-first search by AI pays off only where there is a cheap verifier.** Math has a formal check and a review by experts. Code has tests. Cybersecurity has the question of whether an exploit actually runs. Where there is no verifier, AI only produces a beautiful false proof.

There is also a coincidence. When I wrote about OpenAI's text watermark, I noted that mathematical text is the hardest to watermark. Almost every step of a derivation has only one correct way to write it. **One correct answer per step both defeats the watermark and makes verification cheap.**

In daily work, this blog post was written end to end by an agent. I am willing to let go of it because, before publishing, `verify:blog` checks the cover, the images, and the links. If the build does not pass, it does not go up. **If you want AI to do real work in your field, build the verifier first.** Tests, checklists, simulators, and acceptance criteria that can run on their own. The cheaper the verifier, the wilder you can let AI run.

### 2. The failure list is the most valuable asset of a harness

![The same structure shows up in my own agent workspace](../../assets/inline-ai-getting-good-at-math-04-en.jpg)

When I saw that CDC prompt, my first reaction was that this is the `AGENTS.md` in my workspace.

My agent workspace is full of pits I have already stepped in. Debugging the information radar must add `--dry-run`, or that day's items get marked as read. An OpenClaw upgrade cannot simply run `openclaw update`. Stop the gateway first, then install, then migrate. A few days ago the Reddit highlights were not pushed for several days in a row. The cause was that the anonymous quota allows only one request per minute. After the fix, that also went into the notes. Each line is a failure written into a standing instruction. It is the same thing as the substitutes that do not count, and the standing checks, in the CDC prompt.

I have written before about the Skills feedback loop at Warp. It is the same idea. The agent revises the Skill file according to human feedback, rather than counting on the model to get smarter by itself.

The difference is the speed of the return flow. In a math lab, the failure of every round automatically enters the prompt for the next round. My return flow still depends on a person and an agent filling it in after something breaks. It is one beat slower. The next thing worth doing is to let the agent draft a negative hint on its own after it fails. I only review it.

### 3. Where a person sits: from digging to changing the question

The first hint on unit distance, look for a counterexample, changes the question itself. It is not a matter of digging harder. Gowers said plainly that it never occurred to him to try to disprove it. A footnote in the essay is worth sitting with. **Taste comes from a prior. A prior can be wrong.**

The taste I used to understand is the filter function in the essay Taste at Speed. Build five prototypes. Kill four. The 80% rejection rate is the point. This essay filled in the other half. When a trial is almost free, taste is not only cutting branches. It also includes deliberately sending AI to try a direction you think is impossible. A cold direction used to be a bet of three months. Of course you did not try it. Now it only takes minutes. Not trying it is the waste.

So the ability that makes a person more valuable shifts away from digging one path to the bottom. It shifts toward asking the question in another way, and toward deciding which priors deserve to be challenged.

### 4. The result may arrive, and the understanding may not

Tao's line, mistaking the destination for the journey, reminded me of two Reddit threads I analyzed a few days ago. One was a game-studio owner with 30 years of development experience. People who write code with AI do not learn, he said, because understanding code depends on writing it, and now nobody writes it. The other was an AskReddit thread about which jobs will disappear. The highly voted worry was this. If the junior roles are gone, who takes over after the senior people retire?

Mathematics faces another version of the same problem. AI walks every path to the end and returns a correct answer. But the knowledge of why the paths that looked promising do not work is exactly what the next generation of mathematicians needs in order to grow. If those failed trajectories are not published, what we get is a series of isolated results, rather than a deeper understanding of the field.

One thing I think a lab can do is what that CDC prompt already does. **Publish the failed attempts together with the reasons.** The same applies to an ordinary person. After AI solves a problem, spend at least a little time looking at which paths it tried and which it gave up. That is the only part that can still stay in your own head.

### 5. Do not ignore the compute bill, or the bias in what gets shown

This way of working is expensive. The Navier–Stokes proof used 10,000 agents, 300 billion tokens, and 88 hours. Letting an agent walk every path to the end means real money in your own project. A few days ago, when I wrote about Cloudflare x402, I wrote that an agent spending money needs a cap on a single payment and a budget for the task. This is a larger version of the same problem.

The problems that get shown have been picked. The essay itself admits that labs pick problems with a narrow solution space in order to demonstrate. When you see that AI has solved another hard problem, ask one question first. Does this problem have many branches? Is it a finishing job?

The framework is an explanation after the fact. How many hints were needed is something you know only after the problem is solved. It is fit for judging a direction. It is not fit for a precise prediction.

The proof itself still needs time to be tested. The unit-distance counterexample has already been checked by outside mathematicians, and a companion paper has been written. The 166-page Navier–Stokes proof, by the essay author's own account, was only skimmed.

## How to use this

To judge whether a task is fit to hand to AI, ask three questions first. Is there a cheap verifier? How many branches does each step have? How many counterintuitive insights does it need? If all three answers are friendly to AI, let it run.

When you build a harness, follow these three roles. The drafter accumulates the failure list. The solver tries in parallel. The verifier judges right and wrong. The most valuable part is the failure list. Let it grow on its own.

On your own ability, practice changing the way a question is asked. Be willing to challenge a prior that everyone treats as given. At the same time, keep a part of the work that you derive and write yourself. Understanding only grows there.

## Related posts

- [[openai-eternal-complement|The eternal complement: genius machines, boring work]]
- [[openai-text-watermark-math-editing|OpenAI now watermarks text: math barely takes it, edits erase it]]
- [[warp-self-improving-agents|What Self-Improving Agents Actually Improve: Warp vs OpenAI]]
- [[taste-at-speed-pm-skill|Taste at Speed: when building is cheap, PM skill changes]]
- [[accidental-blackboard-agents|An Accidental Blackboard: Agents Coordinating via the Repo]]
- [[cloudflare-x402-agent-spending|Agents are starting to pay their own way: Cloudflare x402, and who holds the wallet]]
