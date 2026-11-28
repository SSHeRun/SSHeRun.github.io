---
title: 'Why "virtual company" multi-agent setups usually fail'
description: "Naming agents PM, architect, developer, and QA looks like a company, yet kills information at every handoff. Real multi-agent value is parallel search."
pubDate: '2026-04-15'
heroImage: '../../assets/cover-forceful-systems-fly-off-multi-agent-illusion-en.jpg'
tags: ['Agent', '工程']
lang: en
translationKey: 'forceful-systems-fly-off-multi-agent-illusion'
---

I recently read a sharp, long essay. The title is a mouthful, yet its core claim fits in one sentence:

> **The most common multi-agent failure is not a weak model—it is a system designed wrong from the start.**

Many teams begin with a familiar lineup:

- a PM (product manager) agent owns requirements
- an architect agent owns the technical plan
- a Dev agent handles implementation
- a QA (quality assurance) agent runs tests

Then they pass documents, conclusions, and tickets down the line like corporate departments. The setup is intoxicating because it is easy to explain, easy to demo, and easy to slide into an executive deck: look, we already have an "AI team." That appeal is also the trap. **Looking like an organization is not the same as being an efficient problem-solving system.**

I like to sum up the usual ending in four Chinese characters—力大砖飞—*so much force the bricks fly off*:

## Force the system hard enough and it flies apart

Stack more agents, carve finer roles, and map out an even fuller process, and you rarely get more stability. Instead you get distortion, drift, and loss of control—not from a shortage of compute, but from building a system heavy with *organizational hallucination*.

---

![Information flying apart at the handoff](../../assets/inline-forceful-systems-fly-off-multi-agent-illusion-01.jpg)

## 1. Why "virtual company" multi-agent is so easy to misread

The design matches human intuition. Real companies work this way: product writes the requirements, architects draw boundaries, engineering implements, QA signs off, and the process moves layer by layer. So when teams build a multi-agent setup, it feels natural to ask:

> If this collaboration works for a company, why wouldn't it work for agents?

It sounds airtight until you spot the category error:

> **A human bottleneck is not a model bottleneck.**

Humans divide labor because attention is finite, knowledge has edges, context switching is expensive, and large groups need interfaces to coordinate. An LLM (large language model) works under different constraints. The same model can write a spec, write code, write tests, summarize, and review. Its struggle was never "unclear job boundaries." What actually limits it is:

- whether its reasoning is deep enough
- whether its information is complete
- whether its context stays continuous
- whether intermediate state gets dropped

**What a model actually fears is information loss, not overlapping roles.** And a virtual-company multi-agent setup excels at manufacturing information loss.

---

## 2. The fatal problem: information dies in the handoff

This is the single most valuable observation in the original piece. In a relay running from PM to architect to Dev to QA, agents rarely pass full reasoning—they pass compressed conclusions:

- the PM agent hands a requirements summary to the architect
- the architect re-interprets that summary and writes a technical plan
- the Dev agent re-interprets the plan and writes an implementation
- the QA agent validates from the implementation alone

Every hop looks sensible on its own, yet each hop strips away four things: original intent gets compressed, implicit assumptions are omitted, the reasoning path is cut short, and background context drops out. You end up with a strange outcome:

> **Every baton, taken alone, is defensible. The whole thing has quietly left the original goal.**

It is locally correct and globally wrong. Teams assume the pipeline is healthy because every node "has output" and every step "looks normal," while the system has already begun to drift. It rarely explodes all at once; it distorts slowly.

That is why *bricks flying off* fits so well. You think you are strengthening the system, when in fact you are adding rotational inertia—until complexity climbs and the whole thing slings apart.

---

## 3. What the labs actually do is not a role relay

The original essay's strongest move is not its critique, but its contrast with production systems at Anthropic, OpenAI, and Google. The takeaway is straightforward:

> **Production agent systems at the major labs are almost never a role pipeline.**

### Anthropic: a lead brain, external state, and parallel exploration

Anthropic's pattern centers on context engineering, `progress.txt`, git history, and an orchestrator–worker layout. Instead of passing a baton from role to role, the system revolves around a single lead:

- one lead agent holds the full goal
- sub-agents explore different directions in parallel
- all findings return to the lead for synthesis
- key progress is written to an explicit state file so the next session can pick up cleanly

The shape looks like this:

> **One brain sends probes to cast a net, then pulls the information back into the same brain to judge.**

### OpenAI: specs, runbooks, and compaction

OpenAI takes an equally direct path: freeze the goal in a spec so the task cannot drift, record the working trail in a runbook, rely on compaction (summarizing older turns) to keep long jobs continuous, and use skills as stable operating norms.

The core ingredient here is **continuity**, not division of labor.

> **A long task survives not because of role-play, but because the goal is frozen, state is externalized, and the thread stays continuous.**

### Google: huge context and persistent spec files

Even with enormous context windows, Google does not gamble on "the model will remember everything." Their workflow still anchors project intent in persistent spec and plan files, pointing to a practical reality:

> **No matter how large the window, critical state should still live outside the model.**

Across all three labs, the implementations differ slightly while the underlying principles match: keep the main intent continuous, externalize critical state, and treat sub-calls as parallel supplements rather than a role relay.

---

## 4. Multi-agent value is parallel search, not division of labor

This is the line worth keeping. Many teams assume multi-agent pays off by splitting chores—one agent thinks, one builds, one checks, and one verifies. The reality looks different:

> **Most of the value of multi-agent is a larger search surface, not a finer org chart.**

Multi-agent is a poor fit for work that must pass deep context down a long chain, and a strong fit for work that can fan out across several directions at once. Think of tasks like:

- researching ten competitors at once
- exploring five implementation paths at once
- running three adversarial critiques against one plan
- mapping the current state and dependencies of several modules in parallel

These tasks share the same shape: subproblems stay mostly independent, no long relay is needed, and everything only needs to converge into one judgment at the end. So the better architecture is not:

```text
PM agent → architect agent → Dev agent → QA agent
```

It looks like this instead:

```text
Lead agent
  ├─ sub-agent A: search plan 1
  ├─ sub-agent B: search plan 2
  ├─ sub-agent C: find counterexamples
  └─ sub-agent D: verify
        ↓
    all results return to the lead to converge
```

It is a parallel net, not a relay race.

---

![A lead brain converging parallel work](../../assets/inline-forceful-systems-fly-off-multi-agent-illusion-02.jpg)

## 5. The best identity for a verifier agent: the naysayer, not the next baton

The essay adds one more practical reminder. When you bring in a second or third agent, resist making every one of them "continue the work." A stronger move is assigning part of the pool to play **naysayer**—dedicated to hunting holes, edge cases, logical conflicts, and implicit assumptions.

Their job is opposition, not carrying the baton forward. When every agent inherits the previous agent's direction and keeps pushing, upstream errors compound. When dedicated agents push back from the opposite angle, the system grows steadier.

> **A verifier agent should be a naysayer, not the next station on the line.**

---

## 6. A more reliable multi-agent baseline

Distilled into operating principles, the essay comes down to five rules.

### 1. Judge the information-dependence of the task before you count agents

Before asking how many agents you need, ask whether the work requires continuous reasoning, whether its subproblems are tightly coupled, and whether it can split into independent search branches.

### 2. Prefer one agent and strong context engineering for continuous reasoning

Complex designs, long implementation plans, cross-module architecture calls, and deeply interdependent bugs all break quickly when context fractures. A single agent backed by strong context engineering handles them more cleanly.

### 3. Reach for multiple agents when the work is parallel exploration

Multi-competitor research, multi-plan search, multi-angle risk scans, and generating parallel drafts all benefit directly from fanning out.

### 4. Keep an explicit state layer

At minimum, maintain four external anchors: a spec to freeze the goal, a progress log to track the trail, a runbook to capture operating procedures, and git history alongside the filesystem as objective ground truth.

### 5. Let the lead agent hold the final, complete goal

Every stream of information should flow back to a single lead that understands the whole intent, instead of being handed off from one isolated role to the next.

---

## 7. Why this matters now

Over the next stretch, plenty of teams will walk straight into the "multi-agent org hallucination." The reason is simple: the diagram looks impressive, the concept sells well, and the box-and-arrow chart resembles an "advanced system."

Yet a real problem-solving system does not win by imitating a company org chart. It wins by preserving information, preventing intent drift, keeping state traceable, making verification adversarial, and converging cleanly. Without those five properties, adding more agents only piles on complexity.

That is why *bricks flying off* works so well as a warning label—it punctures the illusion in one phrase:

> **More agents, finer roles, and a more company-like org chart do not automatically produce a stronger system.**

Often, they produce the opposite.

---

## Close

The next time I see a neat row of "AI PM, AI architect, AI Dev, AI QA" on an architecture diagram, my first reaction will not be "advanced." I will ask four questions:

1. Are these agents passing full reasoning, or compressed conclusions?
2. Who holds the final complete goal?
3. Is state explicitly externalized?
4. Are sub-agents searching in parallel, or relaying on a line?

If those questions have no clear answer, the system is likely just **looking busy while quietly drifting.** And once complexity keeps rising, it starts to **force so hard the bricks fly off.**

## Diagrams

### Figure 1: the wrong architecture versus the right one

```mermaid
flowchart LR
  subgraph Wrong["Wrong: virtual-company relay"]
    A[PM agent] --> B[Architect agent]
    B --> C[Dev agent]
    C --> D[QA agent]
    D --> E[Output]
  end

  subgraph Right["Right: lead brain + parallel search + converge"]
    O["Lead agent\nholds the full goal"]
    S[("spec / progress / runbook / git")]
    O --> W1["Sub-agent A\nexplore a plan"]
    O --> W2["Sub-agent B\nparallel research"]
    O --> W3["Sub-agent C\nadversarial check"]
    W1 --> O
    W2 --> O
    W3 --> O
    O <--> S
    O --> R[Converged output]
  end
```

### Figure 2: how information dies in the handoff

```mermaid
flowchart LR
  I[Full intent] --> J[Requirements summary]
  J --> K[Technical conclusion]
  K --> L[Implementation conclusion]
  L --> M[Test conclusion]
  M --> N[Final output]

  I -.reasoning still complete.-> I
  J -.compression starts.-> J
  K -.implicit assumptions drop.-> K
  L -.context keeps decaying.-> L
  M -.locally correct, globally drifted.-> M
```

### Figure 3: a more reliable multi-agent baseline

```mermaid
flowchart TB
  O["Lead agent\nfull goal / final judgment"]
  S[("Shared state\nspec / progress / runbook / git")]

  O --> R1[Research sub-agent]
  O --> R2[Plan sub-agent]
  O --> R3[Verify sub-agent]
  O --> R4[Naysayer sub-agent]

  R1 --> O
  R2 --> O
  R3 --> O
  R4 --> O

  O <--> S
```

## References

- Original: <https://x.com/i/status/2043898494818410731>
- Related: Anthropic context engineering, OpenAI Codex long-horizon tasks, Google context-driven development

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[ai-multi-advisor-decision-system|Put Drucker, Munger, and Jobs into an AI decision system]]
- [[wideseek-ai-cp|Wide + Deep: why a 4B model can punch up]]
- [[gstack-yc-ceo-factory|gstack: the Claude Code factory YC's CEO uses]]
