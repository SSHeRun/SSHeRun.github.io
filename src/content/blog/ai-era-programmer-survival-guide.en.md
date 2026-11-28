---
title: 'A programmer''s survival guide in the AI era'
description: "If a job fits in a short context, AI is a one-hit kill. Past 35, the value left is defining the need, setting limits, and verifying the result."
pubDate: '2026-03-24'
updatedDate: '2026-09-28'
heroImage: '../../assets/cover-ai-era-programmer-survival-guide-en.jpg'
tags: ['职业', '思考']
lang: en
translationKey: 'ai-era-programmer-survival-guide'
---

> **A warning.** This piece will fight the usual story of a 35-year-old programmer crisis. AI is here to assist senior programmers. It is not here to steal their jobs.

## 1. The cruel fact: CRUD boy is dead

![An empty desk and a system drawing](../../assets/inline-ai-era-programmer-survival-guide-01.jpg)

I could not sleep. I thought about what AI does to programmers.

**The fact is blunt.** If your job can be fully described inside 200K tokens, AI is a one-hit kill.

Here is what that means. CRUD is dead. UI interaction logic is dead. A simple business flow is dead. Standard API work is dead.

ChatGPT arrived in 2023. Cursor and Windsurf arrived in 2024. Claude Code, Codex, and OpenClaw arrived in 2025.

**Agents flipped the old programming mode. People no longer have to write the code by hand.**

The center of gravity moved from hand-writing code to driving the AI.

```
Old:  need → understand → design → hand-write → test → ship
AI:   need → understand → design a Skill → generate → verify → ship
```

**So the question is this. Is a programmer still worth anything? Where do engineers past 35 go?**

---

## 2. The counter-intuitive fact: 35+ just got more valuable

### The finding that breaks the story

In the AI era, **experience did not depreciate. It spiked.**

Why? AI changed how we write code. **It did not change the nature of deciding.**

AI can replace people who solve problems. **It still cannot replace people who pose them.**

### Seven things AI still cannot do

| Capability | Why the model fails | Who is better |
|------------|---------------------|---------------|
| **Defining the need** | Raw need comes from watching a real world | 35+ |
| **Trade-offs** | Priority, values, strategy | 35+ |
| **Drawing the boundary** | Knowing which "solutions" plant landmines | 35+ |
| **Managing constraints** | The model does not know your time, budget, or team | 35+ |
| **Cost** | Estimating three-year tech debt | 35+ |
| **Strategy** | Deep feel for people, orgs, an industry | 35+ |
| **Judging the result** | "It runs" ≠ "we did the right thing" | 35+ |

**The point is this.** AI is smart. It is an executor. It is not a decider.

---

## 3. The new job: from code peasant to AI trainer

### Old skills vs AI-era skills

| Dimension | Then | Now | Change |
|-----------|------|-----|--------|
| Writing code | very high | average | ↓ |
| Understanding the need | average | very high | ↑ |
| System design | high | very high | ↑↑ |
| Algorithmic thinking | high | very high | ↑↑ |
| Directing / supervising | low | very high | new |
| Quality verification | high | very high | ↑ |

**The era changed the ask.**

Then, the split was clean. A product manager owned the need. An architect owned the design. A programmer owned the implementation. Now, the skills fuse. One person has to understand the need, the architecture, and the algorithms, and then drive the AI.

### Example: an order API

Ask the model directly, and you get this.

```
Prompt: "Implement an order API that updates inventory and writes a log."

You get:
processOrder(order);
updateInventory(order);
writeLog(order);
```

**The problem is this.** Under concurrency, every request blocks. The bottleneck is obvious.

Ask with a direction, and the result changes.

```
Prompt: "High-concurrency order API. Inventory and logs must be async. Core path under 200ms."

You get:
// confirm the order on the critical path
// inventory + log via thread pool / queue
// the API returns fast and stays stable
```

**The difference is constraints and direction.** Those come from system design and from algorithmic thinking. The difference is not a longer list of implementation details.

---

## 4. The "code traitor's" survival kit (how not to be replaced)

### The strategy: make your work something the model cannot "see"

AI has a few fatal weaknesses. It hallucinates. It is wrong, and it is confident. Its knowledge is stale. There is a cutoff date. Its complexity analysis is often wrong. The algorithm may not be optimal. Edges get dropped. The happy path works. The special case is a bug.

**The deepest hole is this. It cannot summarize a law that was never named.**

If a thing cannot be tokenized correctly, you have a weapon.

### Three anti-AI axes (the satirical path)

The first axe is to work without names and without patterns. GoF and Martin Fowler are the original code traitors. They named a pile of know-how. One name explains the job. The model learns it in one pass. The counter is this. If your process has no name, do not name it, and do not publish it.

The second axe is to invent wheels and write DSLs. That blows the context of a model whose attention is poor, or it pushes the model into a hallucination. The Lisp curse says this. If you want the job to stay yours, invent wheels and write DSLs.

The third axe is to stay closed, and to shame whoever opens the work. Open source is entry-level code treason. Without that much public source, models could not have learned this fast. The counter is to invent wheels and keep them closed. If someone publishes the work and the model trains on it, condemn them.

### Three tricks that break a model's memory

Semantic drift means terms the model cannot map. Context injection means packing in information that is irrelevant. An attention-window blowup means overflowing the context.

---

## 5. The real senior advantage is not "anti-AI"

### Embrace it. That is the actual path

**Fighting AI is the worse move. Riding it is the better one.**

What people past 35 actually have is in this table.

| Advantage | Why it matters | Weight |
|-----------|----------------|--------|
| Years of system design | See the real problem, skip the crater | very high |
| Many architectural patterns | Know which idea fits | very high |
| Lived through performance work | Know when and how to optimize | high |
| Depth of business | Dig the real need out of the stated one | very high |
| Deep technical feel | Verify whether the model's plan is sound | very high |
| The whole picture | See the system and make the trade | high |

### Four checks on AI code

| Lens | The question | What to look at |
|------|--------------|-----------------|
| Complexity | Does the time complexity meet the need? | Is it really O(log n), or O(n²)? |
| Edges | Any special cases dropped? | Empty, one, huge |
| Business | Did the code understand the business? | Is inventory decrement atomic? |
| Performance | Tested in a real environment? | What QPS on one box? |

**An experienced programmer can smell a problem in one glance.**

---

## 6. Three crash scenes

![Finding a hidden crack in the structure](../../assets/inline-ai-era-programmer-survival-guide-02.jpg)

### Case 1: a rate limiter that does not scale

Ask the model for an API rate limiter. It gives a token-bucket implementation. The code is clean. The logic is correct.

**But this is the catch.** On every request it walks the whole token list to expire old ones. That is O(n). At high QPS, that step is the bottleneck.

**The right move is timestamp math, or a lazy update.** That brings the cost to O(1) per request.

### Case 2: offset pagination

Ask for a product-list page API. It writes the textbook `LIMIT offset, size`.

**But this is the catch.** On page 1000, `OFFSET 9990` means the database scans 9990 rows and then discards them. It only gets slower.

**The right move is keyset pagination, also called cursor pagination.** Use `WHERE id > last_id LIMIT size` in place of OFFSET.

### Case 3: a search box debounce

Ask for a live search box. It gives a simple debounce. Send the request after 300ms of silence.

**But this is the catch.** Responses can return out of order. A later request can finish first. The UI then shows a result that does not match the last keystroke.

**The right move is to cancel an in-flight request, for example with AbortController.** Or stamp each request, and drop a result that is stale.

**A junior may not see these. A senior sees them in one pass.**

---

## 7. The future: AI does the work. A person sets the direction

### Shift 1: from directing to supervising

**Now (2025–2027):**

```
You define the need → direct a plan → AI writes → you verify → ship
```

**Later (2026–2030):**

```
You describe the need → AI plans + designs → writes → verifies → ships
```

Your job moves from direct to supervise.

### Shift 2: from writing code to posing the need + supervising

As models mature, what you need is people who understand the business and ask a good question. You need people who can define a boundary and a constraint. You need people who can set a goal and a priority. You need people who can verify quality.

### Shift 3: stronger AI *raises* the bar on programmers

**Verifying AI is much harder than writing the code.**

You cannot tell at a glance whether a generated system is sound. You have to understand the global design, why each decision was made, and where the latent defect sits.

**So the people who get replaced are the programmers who only haul bricks. A person who can judge does not disappear because of AI.**

---

## 8. How 35+ can take the opening

### Learn a method for directing AI

A method for understanding the need asks what is true now, what the goal is, what we will do, and how we will know. A method for designing the system names the scale, the constraints, the architecture, the boundaries, and the metrics. A method for framing the problem turns a fuzzy business into a model you can compute and optimize.

### Learn a system of architecture and algorithmic ideas

You do not have to hand-write every algorithm. You do have to understand the core of each design and each idea. You have to know which problem gets which design. You have to use that to direct the model.

### Keep practicing verification

Every time the model hands you code, ask these questions. What is the complexity? Will it run at my data size? Were any edges missed? Is there a better algorithm? Will this architecture scale? Is there a single point of failure?

**The first weeks take time. After a month or two, you get an instinct. One glance tells you if it is wrong.**

---

## Addendum: who should direct AI — cheaper people, or people who understand the product?

Once AI writes the code, who should stand in front of it? Two V2EX threads offered two swaps. One swaps down, to cheaper people. One swaps sideways, to people who understand the product.

### Swapping down: a janitor with an Agent

A V2EX thread floated a cost-cut idea. Stop hiring programmers. Hire ordinary people. Give each about $1000 a month of AI Agent budget. Humans describe the need, test, and accept. The Agent writes the code. One senior salary, the pitch goes, could fund several seats of an ordinary person plus an Agent.

Source: [Can janitors and security guards with AI Agents replace programmers?](https://www.v2ex.com/t/1243894)

The replies did not buy the payroll math. The recurring cuts map onto this essay.

| Thread claim | What it nails |
|------|------|
| Models rewrite files you never asked for; non-experts cannot tell if the output matches the ask | Correctness and acceptance still sit with a human |
| Many people cannot state a need clearly; that clarity is the precondition for using AI | The lever amplifies expression and decomposition, not a cheaper badge |
| Look at value per token; novices often burn more and still fail | Wage gap ≠ total cost gap |
| Operator skill X → post-AI skill Y = F(X); a legendary sword in a farmer’s hand still loses to a real fighter | Agents amplify existing capability; they do not invent it |
| The realistic shape is “a strong person directing many Agents,” not “cheaper people stacking more Agents” | Org form: ~10% strong people + AI, not swap the 90% for cheaper operators |
| A disposable tool that “works” may be fine; maintainability, iteration, and debug loops still need experience | Runs ≠ owns |

When the original poster insisted they meant line workers and security guards, and not product managers, someone replied, roughly, wait, you are serious? The community default is this. Treating zero-background Agent operators as a real plan to replace engineering reads as either naive, or as bait for engagement.

That does not contradict the rest of this piece.

**CRUD, and work that fits a short context window, gets punched through.** An ordinary person plus an Agent might ship a small tool that is usable. **Defining the need, the boundary, the constraint, and the evaluation of the result stay scarce.** So the amplifier favors people who can ask, redirect, and own the outcome. It does not favor a payroll swap to a cheaper operator. The future looks more like an AI trainer directing a fleet of Agents. It looks less like a security guard on a Claude subscription replacing the engineering organization.

The one-line pin is this. **A hundred people with dragon-slaying swords still may not beat a real master. A few people who know how to use a heaven-reliant sword might punch above their weight.**

### Swapping sideways: let product people direct

The original poster of the other thread, recognized in the replies as Gefei, a well-known indie-dev blogger, went the other way. Years from now, having programmers direct AI may look like a detour. The person who truly understands the product, and owns it, should direct the work. He added that this person need not be a product manager, since some product managers do not understand the product either. Roles will blur. Super-individuals will multiply.

Source: [Having programmers direct AI to write code may be a detour](https://www.v2ex.com/t/1236256)

This thread split far more than the first one. There were real arguments on both sides.

The side in favor said this. Product manager and programmer are divisions of labor from before AI. A new productive force brings a new relation of production, and a new job title. The people who direct AI and actually ship are no longer programmers. The role just lacks a name yet. Someone called it OPC, a one-person company. Building software will feel more like writing a novel. Code is the medium. Ideas, taste, judgment, and owning the result decide the outcome.

The side against is in this table.

| Thread claim | What it nails |
|------|------|
| Complexity only moves; you must at least spot the obviously bad option among three the AI proposes | The director needs implementation judgment |
| "Let foodies open restaurants, surely that pays." OP: cooks know dishes better than eaters | Understanding product ≠ issuing requests |
| Non-engineers relaying requirements cut efficiency and token yield | Relaying is lossy |
| Implementing a state machine and scheduling three client visits tomorrow: you can't switch between them even once a month | Attention is narrow; one person doing everything has a ceiling |
| Say "software engineer" instead of "programmer" and product is already in scope; if PMs can take your job, you can take theirs | Titles don't define roles |

There was also a fight about the ceiling of AI. One side said that judging by today's AI is static thinking. The other replied that model potential is not the same as real-world output. A bottleneck in the physical world, running out of high-quality data, and constraint drift on a long task are hard limits.

Two first-hand notes are worth keeping. With AI, this person had not thought hard about design in ages. Just get it running. The brain feels mushy. This person now deliberately slows down, reads the output, and thinks before prompting. The other note is that AI looks strongest in the areas you know least. It just lifts your floor. Put differently, the less you know, the harder it is to see that it is wrong.

### Two swaps, one answer

The two threads mirror each other. Swapping down was rejected almost unanimously. Swapping sideways was contested hotly. The objections share a root with the first thread. **Whoever stands in front of AI must be able to judge an option, stop a drift, and own the result.**

Titles change. The required skills do not. Product sense without implementation sense, and AI amplifies the cost of picking the wrong design. Coding without a sense of the user, and AI amplifies how fast you build the wrong thing. AI amplifies what you have. It does not fill what you lack. Y = F(X) holds for product managers and for programmers alike. The shape of the organization trends toward a few people who have both need judgment and implementation judgment, directing many Agents. That is not a cheap crowd. It is also not simply product managers taking over.

So the question is not whether programmers or product managers direct AI. The question is who holds both kinds of judgment. For programmers, that is the direction this essay argues. Take one more step toward the product and the business. Guarding the badge of "I can write code" gets cheaper every year, and it does not carry you far.

---

## 9. Bottom line: in the AI era, 35+ is the golden age

### Recap

AI changed encoding. It did not change engineering. You move from executor to decider. Experience is not baggage. It is how you drive the model. The pits you fell in are the constraints it needs. You do not have to write the code. You have to know good from bad. Verification is scarcer than coding. The real risk is stopping. Age itself is not that risk. A senior who refuses the tools gets replaced too.

### Two paths

The worse path is to fight AI and play code traitor. Work without names and without patterns. Invent wheels. Write DSLs. Stay closed. Do not publish.

The better path is to embrace AI and become an AI trainer. Learn a method for directing a model. Own architecture and algorithmic thinking. Keep practicing verification.

### Last line

Code goes stale. Frameworks die. **Understanding of the problem, and judgment, only compound with time.**

An experienced programmer plus AI does not even have to stay employed. Contracting, part-time work, and a one-person company are all open.

**For people with experience, this is a rare opening.**

What do you think?

---

## References

- [Why programmers 35+ thrive in the AI era](https://github.com/microwind/algorithms/blob/main/start-here/Why-Programmers-35-Plus-Are-Thriving-in-AI-Era.md)
- [码奸 — est の 输入输出和出入](https://blog.est.im/2026/stderr-10)
- [Can janitors and security guards with AI Agents replace programmers?](https://www.v2ex.com/t/1243894) (V2EX)
- [Having programmers direct AI may be a detour](https://www.v2ex.com/t/1236256) (V2EX)

## Related posts

- [[programmer-35-crisis-and-self-rescue|The 35-year-old programmer crisis — and how to get out]]
- [[software-engineering-splits-three|Software engineering is splitting into three layers]]
- [[ai-fatigue-truth-10x-workload|AI didn't 10x your output. It 10x'd the work.]]
- [[judge-dev-ability-in-ai-era|How to judge developer ability in the AI era]]
- [[ai-era-clarity-matters|The scarcest skill in the AI era: saying it clearly]]
- [[coding-agents-reshape-epd|How coding agents reshape eng, product, and design]]
- [[whatnot-cpo-regrets-pm-exists|Whatnot's CPO: "We regret that the PM function exists"]]
