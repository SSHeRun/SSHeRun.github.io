---
title: 'Lenny: First Principles for Great PMs in the AI Era | Sherif Mansour'
description: 'Sherif Mansour draws on 17 years at Atlassian to explain AI-era PM first principles: PMs own decision velocity, and steering beats raw throughput.'
pubDate: '2026-11-27'
heroImage: '../../assets/cover-lenny-pm-first-principles-ai-era-en.jpg'
tags: ['产品', '职业', 'Agent']
lang: en
translationKey: 'lenny-pm-first-principles-ai-era'
---

Source: [First principles: What it takes to be a great product manager in the AI era](https://www.lennysnewsletter.com/p/first-principles-what-it-takes-to) (Lenny's Podcast · Sherif Mansour) · [YouTube](https://www.youtube.com/watch?v=hRtmV1mCBSE)

Sherif Mansour spent seventeen years at Atlassian. He started as Confluence's first product manager and later led company-wide product craft—covering roughly 450 PMs—along with AI product strategy. This episode skips the usual "should PMs ship code?" clichés and lays out a set of **counter-narratives grounded in real organizational context**.

## Job #1: build a shared brain

![Three PM discovery styles](../../assets/inline-lenny-pm-first-principles-ai-era-01.jpg)

In mid-to-large organizations, the bulk of a PM's job is filling in context across customers, the product and market, and the business itself. He keeps pushing back on a common misconception: **PMs don't own every decision; they own decision-making velocity.**

His current title is Head of AI and Product Craft at Atlassian, and he was the company's first Distinguished PM. He tells PMs their job is to stay away from the Jira backlog, which always gets a double take: you work at Atlassian and you can't say that? What he means is that a PM is always filling gaps across three kinds of context: the customer, the product and market, and the business they operate in. His own habit is to almost never run a customer interview without an engineer in the room.

If you believe one Jira card matters more than another, that means you hold context others don't have. Rather than guarding the backlog and becoming a bottleneck, bring engineers into customer interviews, market scans, and vision sessions so the aha moment happens in the room. In 2010, customers were marking meeting notes with red and green stars, and an engineer who lived that moment invented in-document checkboxes. That came from a shared brain, not from a PM writing a PRD and tossing it over the wall.

At scale, trust breaks down, the shared brain fractures, and an "us versus them" mindset creeps in. Closing those gaps *is* the work.

The checkbox story is more specific than it first sounds. This was before emoji existed, and the data showed customers dropping little icons into Confluence pages, which by itself suggested "ship more icons." One customer call explained it: red stars marked things not done, green stars marked things done, and several customers had each built their own version of the system. After the call, an engineer asked why they didn't just put a checkbox in the page. In 2010, nobody had put tasks inside a web document editor. Asked what the hardest thing he has done at Atlassian is, Sherif says scaling product teams: any organization past twenty or thirty people runs into these fractures.

## Artist, Scientist, and GM

Building a shared brain raises a personal question: what kind of PM are you? Sherif points to Joff Redfern's Craft Triangle, which divides PMs into three archetypes. Scientists lean toward hypotheses and A/B testing; GMs (General Managers) lean toward TAM (total addressable market) and P&L; artists lean toward vision and user experience, often sketching a solution first and working backward to the problem.

Atlassian uses the triangle in both hiring and calibration. One interview question does most of the sorting—"what's your favorite product, and what would you do to make it better?":

| Type | How they tend to answer |
|---|---|
| GM | There is a new business opportunity, the TAM is this big, and here is how I would measure it |
| Scientist | Start with a hypothesis, then test a few variants |
| Artist | Paint the experience they want first, then work back to the problem; usually pulled there by intuition and their own usage |

That is why he pushes back on adding another PM to a team. The question is which kind of PM is needed.

Few people excel on all three sides. Early-stage work calls for generalists, while scale gives you room to specialize. Suffering in a PM role is often **archetype mismatch**—move to work that fits your strengths and your energy comes back.

Sherif describes himself as a strong artist who intentionally pairs with a complementary partner and names his weaknesses out loud. His advice is to use your early career for discovery, then sprint hard toward your strengths and rely on the team to cover the rest, instead of everyone pretending to be Steve Jobs.

## Why PM roles are growing in the AI era

Against that backdrop, AI is reshaping hiring in a surprising way. Lenny's hiring data shows that PM has the most open roles right now, while engineering is cooling, design is flat, and user research looks bleak—the exact opposite of the "AI deletes PMs" narrative. How bleak is user research? Lenny counts 108 open user-research roles at tech companies worldwide.

Atlassian ran its own experiment by removing PM and design titles on a few teams so everyone worked as an AI Builder. The first few weeks felt faster than ever. About a month later, everyone drifted back to traditional craft lanes. **Throughput wasn't the bottleneck; direction was.** When AI roughly doubles engineering throughput, teams need more steering, not less. His motto sums it up: **Direct the ship, don't row it.**

The line comes from an internal post he wrote to Atlassian's PM team in June, and it includes a set of ratios. Atlassian has roughly 450 PMs. The PM-to-engineer ratio was already high: close to 1:15 on most product teams and 1:20 on most platform teams. With AI, PMs say those ratios feel like 1:30 or even 1:40. If AI turns 1,000 engineers into the throughput of 2,000, does the team need more code, or a clearer answer to what to build and why? In that setting, a PM writing code is not addressing the real problem.

```mermaid
xychart-beta
  title "Engineers per PM"
  x-axis ["Product teams, actual", "Platform teams, actual", "Felt after AI, low", "Felt after AI, high"]
  y-axis "Engineers" 0 --> 45
  bar [15, 20, 30, 40]
```

In that post he cites Amol Avasare, Anthropic's head of growth: in an organization that already has high engineering throughput, the best use of a PM's time is directing, not building.

```mermaid
flowchart TD
  A["AI lets every role do a bit more"] --> B{"What kind of organization?"}
  B -->|"Startup, or a small autonomous team inside a large company"| C["Roles merge into one AI Builder<br/>one person defines, designs, and builds"]
  B -->|"Mid or large org: hundreds of engineers, heavy dependencies"| D["Circles get bigger and pick up each other's color<br/>roles do not merge"]
  D --> E["The bottleneck sits left and right of the code<br/>spend the extra reach helping the whole team steer"]
```

He treats engineering as a separate conversation. When he joined in 2009 he was Confluence's only PM, with an engineering team of about 15 to 20. What carried the product then was a group of product engineers: people who cared about the why as well as the how, sought out customers, triaged feedback, and advocated for specific problems. He calls product engineers the original AI Builders. They are rare—maybe one per squad—and their primary job is still writing code.

He compares this to the Balsamiq era of wireframing tools: everyone being able to draw a mock-up never meant everyone could design a solution. AI amplifies both strengths and weaknesses. Each role's circle is getting bigger so everyone can cover more ground, but the circles aren't merging into a single role. On the show he puts it more sharply: PMs are some of the worst solution designers in the world, because access to a tool does not make you an expert in the domain it opens.

## Why hire more juniors

If AI expands what each person can do, why still hire juniors? For incumbents, the hardest skill is unlearning old habits. He uses his 12-year-old son as the example: the boy went from a visual coding language straight to vibe coding, skipped syntax entirely, and treats that as normal. He will dismiss a model—"this Gemini wasn't that good"—over something that would have taken someone four days before. Juniors try more tools and run more experiments, though they also produce more slop. Seniors are good at spotting slop and refining model output, a muscle they built by reviewing junior work.

That means quality concerns argue for **pairing**, not a hiring freeze. In Atlassian's context, they hire more at both ends and less in the middle. Steal the principle of complementarity, not the exact shape of their pyramid.

Three hiring signals are trending up: artist and experience-focused PMs, people who bring in a fresh working culture, and AI-native hires who never had to unlearn the old stack.

## New PM managers' #1 miss

When PMs move into management, the most common mistake is going hands-off too fast and calling it good leadership. Great managers still join product reviews, explore options alongside the team, and help finish outcomes. Giving people space does not mean zooming all the way out. Teams love seeing managers lead by example, he says, and that matters more in the AI era.

On helping people grow, his experience is to give someone an opportunity just above their current level, at the right time, and to pick one that plays to their strengths on purpose.

He also argues that dual IC (individual contributor) and manager tracks should celebrate seasonal switches back and forth.

## Steal this

1. Ask whether the team lacks throughput or direction; large organizations default to a direction bottleneck.
2. Point AI at your shared brain and decision velocity before debating whether PMs should commit production code.
3. Locate yourself on the Craft Triangle and check whether your current project is an archetype mismatch.
4. Think in terms of pairing juniors with seniors, not treating AI as a replacement for juniors.
5. Starting solution-first can work as discovery—treat Rovo Chat and Rovo Agents as a canvas, then pave the cow path once users show you what sticks.
6. You are a product of opportunities someone else gave you; ask who you are creating one for.

The fifth one has a backstory. About three and a half years ago, the team debated whether Rovo Chat should include a general chat and let people create their own agents. The case against it was that a general canvas is worse than shipping the feature people want—a Summarize button on Confluence pages, for instance. What they found is that a canvas is often the fastest way to discover the main problems. On Confluence whiteboards, customers use Rovo Chat to group sticky notes into themes. Chat is a poor visual interface for that, but the usage exposed the need, which could then be productized. That is paving the cow path. He applies the same idea to product strategy: start from the assets and solutions you already have, then answer where you play and how you win.

![Junior–senior pairing](../../assets/inline-lenny-pm-first-principles-ai-era-02.jpg)

## Related posts

- [[lenny-openclaw-executives-1pct|How I AI: OpenClaw for executives]]
- [[openai-intentful-dots-soft-story|OpenAI Intentful × dots soft story]]
- [[worse-together-multi-agent|When multi-agent makes things worse]]
- [[v2ex-ai-side-income|Side income with AI]]
