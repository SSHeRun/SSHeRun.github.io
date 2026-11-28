---
title: 'Two product entrances: design for humans and agents'
description: 'LibTV keeps one capability core and opens two doors: a canvas for people, and Skills for agents. The agent drafts to 70. A person can finish toward 100.'
pubDate: '2026-03-20'
heroImage: '../../assets/cover-dual-entry-human-agent-design-en.jpg'
tags: ['Agent', 'Skills', '产品']
lang: en
translationKey: 'dual-entry-human-agent-design'
---

I saw a claim yesterday that people who build products should take seriously:

A product in the AI era may need two entrances. One for humans, one for agents.

This is not a fork where you pick one. It is also not "the UI dies and Skills win." Two paths run at once. Each serves its own user. Both drain into the same capability core.

LibTV is the first product I have seen that actually does this.

![Two entrances flowing into one core](../../assets/inline-dual-entry-human-agent-design-01.jpg)

## Two entrances, one set of capabilities

LibTV is Liblib's AI video tool. It has two completely different doors.

For humans, it is an infinite canvas. The interface is nodes, with wires and parameters, covering script, image, video, and audio. How professional is it? There is a real camera UI, with aperture and focal length, a multi-angle 3D preview, one-click relighting that can even generate rim light, grid splits, and an automatic pass from script to storyboard. It looks complex. For a working creator, that complexity is a weapon.

For agents, it is a Skill. Install is one line. It works with Claude Code, Codex, and OpenClaw. You say "make a 10-second video of a ballet dancer." The agent calls the Skill. The backend handles the storyboard, the model choice, the parameters, and the generation. The result comes back.

Same product. Same underlying capability. Two different doors.

## Open the interface, protect the brain

The Skill design is clever. The Skill on the user's side only triggers and talks. The real work runs on a backend agent.

That means:

- What you ship is an interface, not a brain.
- The core prompts, the strategy for calling models, and the storyboard logic stay invisible.
- You can keep changing the backend, and users upgrade without noticing.

Why bother? A lot of Skills today are fully open. The know-how walks out the door. No moat means no protection. No protection means no room to charge. No commercial ecosystem means the flywheel never starts.

The agent ecosystem needs openness. Openness is not the same as giving the core away.

## Agents draft. Humans finish

Another detail I like: every job an agent runs becomes a project on the canvas, with the nodes already wired.

The workflow looks like this:

1. A regular user says one sentence to an agent.
2. The agent calls LibTV and produces a draft scored at 70.
3. If that is good enough, they ship it.
4. If they want to refine it, they open the canvas. The assets and the nodes are already there.

Agents go from 0 to 70. Humans go from 70 to 100. The two doors are not silos. They connect.

![Draft-to-refine on the canvas](../../assets/inline-dual-entry-human-agent-design-02.jpg)

## What this means if you ship a product

A few practical takeaways.

First, design an interface an agent can use from day one. Bolting on an agent door after the product is "done" often means the architecture cannot support it.

Second, split the underlying capabilities into atoms. Generate an image, edit an image, generate video, edit video, generate audio. Each is its own atom. The UI and the Skills are just different callers.

Third, a pro user and a casual user are no longer a forced choice. Pros use the UI, and the complexity is their weapon. Casual users use an agent, and one sentence is enough. One product serves both.

Fourth, a Skill is an interface, not a brain. Open the trigger and the transport. Protect the core logic. That is how commercialization can last in an agent ecosystem.

## The product shape I keep coming back to

This is starting to look like the default architecture for products in the agent era:

```
┌─────────────────────────────────┐
│     Atomic capabilities         │
│  (image / video / audio / script)│
└──────────┬──────────┬───────────┘
           │          │
    ┌──────┴───┐ ┌────┴─────┐
    │  UI door │ │ Agent door│
    │ (canvas) │ │ (Skills) │
    └──────────┘ └──────────┘
         │            │
    Power users    Casual users
    Fine control   One sentence
```

Behind the two doors is a recombination of atomic capabilities. Humans and agents coexist, and each takes what they need.

If you are building desktop software, this belongs in the architecture on day one, not as an "AI feature" added later.

## References

- [Original post](https://x.com/i/status/2034121715811553657)
- Author: 数字生命卡兹克 (@Khazix0918)
- Product: [LibTV](https://libtv.liblib.art) (Liblib)

## Related posts

- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]
- [[agent-skills-hub|Agent Skills Hub: finding and managing good Skills]]
- [[hello-world|An agent-friendly blog]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
