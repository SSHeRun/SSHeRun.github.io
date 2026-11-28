---
title: 'gstack: the Claude Code factory YC''s CEO uses'
description: "Garry Tan open-sourced gstack, 15 Skills that turn Claude Code into a virtual engineering team. He runs that team while remaining YC CEO."
pubDate: '2026-03-20'
updatedDate: '2026-03-21'
heroImage: '../../assets/cover-gstack-yc-ceo-factory-en.jpg'
tags: ['Claude Code', 'Skills', '工程', '开源']
lang: en
translationKey: 'gstack-yc-ceo-factory'
---

Garry Tan is the CEO of Y Combinator. In 60 days he wrote more than 600,000 lines of production code. 35% of that is tests. Usable output is 10,000 to 20,000 lines a day. At the same time he was still doing the full-time job of YC CEO.

This was not overtime. It was tools. He open-sourced the Claude Code kit he actually uses. It is called gstack. It took 26,900 stars in a week.

![A software-factory line](../../assets/inline-gstack-yc-ceo-factory-01.jpg)

## What gstack is

In one line, it turns Claude Code into a virtual engineering team that you actually manage.

A CEO rethinks product direction. An engineering manager locks the architecture. A designer catches failures of AI taste. A paranoid reviewer hunts bugs in production. QA opens a real browser and clicks through. A release engineer opens the PR.

There are fifteen specialist roles, plus six safety tools. All of them are Markdown files and slash commands. The license is MIT. It is free.

## Install in 30 seconds

You need Claude Code, Git, and Bun v1.0+.

```bash
git clone https://github.com/garrytan/gstack.git ~/.claude/skills/gstack
cd ~/.claude/skills/gstack && ./setup
```

The first ten minutes can go like this. `/office-hours`, then `/plan-ceo-review`, then `/review`, then `/qa`.

## The full Skill list

| Skill | Role | What it does |
|-------|------|--------------|
| `/office-hours` | YC office hours | The start. Six forced questions redefine the problem, attack the premise, generate implementation options. The design doc feeds downstream Skills |
| `/plan-ceo-review` | CEO / founder | Rethink the problem. Find the 10-star product hiding in the request. Four modes: expand, selective expand, hold scope, shrink |
| `/plan-eng-review` | Engineering manager | Lock architecture, data flow, diagrams, edges, tests. Force hidden assumptions up |
| `/plan-design-review` | Senior designer | Interactive plan-mode design review. Score each dimension 0–10, define what a 10 is, fix the plan |
| `/design-consultation` | Design partner | Build a full design system from zero. Learn the industry, propose creative risk, generate real mockups |
| `/review` | Staff engineer | Find bugs that pass CI and blow up in production. Auto-fix the obvious. Flag completeness gaps |
| `/investigate` | Debugger | Systematic root-cause. Iron rule: no investigation, no fix. Trace data flow, test hypotheses, stop after three failures |
| `/design-review` | Designer who codes | Live-site visual audit + fix loop. 80-item audit, then fix. Atomic commits, before/after screenshots |
| `/qa` | QA lead | Test the app, find bugs, fix in atomic commits, re-verify. Auto-write a regression test for each fix |
| `/qa-only` | QA reporter | Same method, report only — when you want a bug list and no code changes |
| `/ship` | Release engineer | Sync main, run tests, audit coverage, push, open a PR. If you have no test framework it builds one. One command |
| `/document-release` | Tech writer | Update every project doc to match what you just shipped. Catch a stale README |
| `/retro` | Engineering manager | Team-aware weekly retro. Per-person breakdown, ship streak, test-health trend, growth chances |
| `/browse` | QA engineer | Eyes for the agent. Real Chromium, real clicks, real screenshots. ~100ms per command |
| `/setup-browser-cookies` | Session manager | Import cookies from a real browser (Chrome, Arc, Brave, Edge) into a headless session. Test authenticated pages |
| | | |
| **Second AI** | | |
| `/codex` | Second opinion | Independent review from OpenAI Codex CLI. Three modes: code review (pass/fail gate), adversarial challenge, open consult with session continuity |
| | | |
| **Safety & tools** | | |
| `/careful` | Safety rail | Warn before destructive commands (`rm -rf`, `DROP TABLE`, force-push, `git reset --hard`). Any warning can be overridden. Common build cleanups are already allowlisted |
| `/freeze` | Edit lock | Restrict all file edits to one directory. Blocks Edit/Write outside the fence. Accident prevention while debugging |
| `/guard` | Full safety | `/careful` + `/freeze` in one command. Maximum safety for production work |
| `/unfreeze` | Unlock | Remove the `/freeze` fence; edit anywhere again |
| `/gstack-upgrade` | Self-updater | Upgrade gstack. Detects global vs vendored install, syncs both, shows what changed |

## Skill deep-dives

### `/office-hours` — where every project should start

Before you plan, before you review, and before you write code, sit down. Think with a YC-style partner about what you are actually building. Not what you think you are building. What you are **actually** building.

**The reframe**

Here is a real project. The user said they wanted a calendar-briefing app. That is a reasonable request. Then it asked about the pain. It wanted concrete examples, not a hypothesis. They described assistants missing things. Calendar items that had gone stale across several Google accounts. Prep documents that were AI slop. Hours spent chasing an event that was in the wrong place.

It came back with this. **I am going to challenge the frame, because I think you have already outgrown it. You said a calendar briefing app for managing several Google calendars. What you actually described is a chief-of-staff AI.**

Then it pulled out five capabilities. The user had not realized they were describing these.

**Watch the calendar.** Across every account. Detect stale information, a missing location, and a gap in permissions.

**Generate real preparation.** Not a logistics summary. Intellectual work for a board meeting, a podcast, or a fundraise.

**Run a CRM.** Who you are about to see. What the relationship is. What they want. What the history is.

**Prioritize time.** Mark the preparation that has to start early. Block time on purpose. Rank events by importance.

**Trade money for leverage.** Actively look for work that can be delegated or automated.

That reframe changed the whole project. They were going to build a calendar app. They are now building something 10× more valuable. The Skill listened to the pain, not to the feature request.

**The premises**

After the reframe, it lays the premises out for you to check. It does not ask whether this sounds good. It states claims about the product that can be shown to be false.

The calendar is the anchor data source, and the value sits in the intelligence layer on top. Assistants are not replaced. They gain a superpower. The narrowest wedge is one calendar brief that actually works. CRM integration is required. It is not a nice extra.

You can agree, disagree, or adjust. Every premise you accept is load-bearing inside the design document.

**Ways to build it**

Then it produces 2 to 3 concrete options, with an honest estimate of the work.

Option A is the calendar brief first. That is the narrowest wedge, and it can ship tomorrow. The effort is M. A human needs about 3 weeks. Claude Code needs about 2 days.

Option B is the CRM first. Draw the relationship graph before anything else. The effort is L. A human needs about 6 weeks. Claude Code needs about 4 days.

Option C is the full vision. Do all of it at once. The effort is XL. A human needs about 3 months. Claude Code needs about 1.5 weeks.

It recommends A. You learn from real use. The CRM data arrives on its own in week two.

**Two modes**

Startup mode is for a founder, or an internal founder, who is building a business. You get six forced questions. They are distilled from the way a YC partner evaluates a product. Is the demand real. What is the status quo. Is the urgency concrete. Where is the narrowest wedge. What did you observe, and what surprised you. Does it fit the future. These questions are meant to be uncomfortable. If you cannot name a specific person who needs this product, that is the most important thing to learn before you write code.

Builder mode is for a hackathon, a side project, open source, learning, and fun. You get an enthusiastic collaborator who helps you find the coolest version of the idea. What would make someone say whoa. What is the fastest path to something you can share. The questions generate. They do not interrogate.

**The design document**

Both modes end by writing a design document into `~/.gstack/projects/`. That document feeds `/plan-ceo-review` and `/plan-eng-review` directly. The full life cycle is now this. `office-hours → plan → implement → review → QA → ship → retro`.

### `/plan-ceo-review` — founder mode

This is where I want the model to think with taste, ambition, empathy for the user, and a long horizon. I do not want it to take the request literally. I want it to ask a more important question first.

**What is this product actually for?**

I think of this as Brian Chesky mode.

The point is not to close the obvious ticket. The point is to rethink the problem from the user's side, and to find the version that feels inevitable, pleasant, and even a little magical.

**An example**

Suppose I am building a listing app in the style of Craigslist. I say, let sellers upload photos of their items.

A weak assistant adds a file picker and saves the image.

That is not a real product.

Inside `/plan-ceo-review`, I want the model to ask whether photo upload is itself the feature. Maybe the real job is to help a person make a listing that can actually sell.

If that is the real job, the whole plan changes.

The model should then ask these things. Can we recognize the product from the photo. Can we infer a SKU or a model. Can we search the web and draft a title and a description. Can we pull specifications, a category, and a price comparison. Can we suggest which photo should be the main image because it converts best. Can we tell that an uploaded photo is ugly, too dark, too messy, or low in trust. Can we make the experience feel premium, instead of a dead form from 2007.

That is what `/plan-ceo-review` does for me.

It does not only ask how to add this feature. It asks **what 10-star product is hiding inside this request.**

**Four modes**

Expand the scope, and dream bigger. The agent proposes an ambitious version. Each expansion is presented as a separate decision you can opt into. The recommendation is enthusiastic.

Selective expansion keeps your current scope as the baseline, and then looks at what else is possible. The agent floats opportunities one by one, in a neutral way. You pick the ones worth doing.

Hold the scope, and be as strict as possible about the plan you already have. Do not float an expansion.

Shrink the scope, and find the smallest version that can work. Cut everything else.

The vision and the decisions are written to `~/.gstack/projects/`, so they survive the end of the chat. A special vision can be promoted into `docs/designs/` in the repo, for the team to see.

### `/plan-eng-review` — engineering-manager mode

Once the product direction is right, I want a completely different kind of intelligence. I do not want more ideation that spreads. I do not want more of the question, would it not be cool if. I want the model to be my best technical lead.

This mode should lock these things down. Architecture. System boundaries. Data flow. State transitions. Failure modes. Edge cases. Trust boundaries. Test coverage.

One unlock was unexpectedly large for me. Diagrams.

When you force an LLM to draw the system, it becomes more complete. Sequence diagrams, state diagrams, component diagrams, data-flow diagrams, even a test matrix. A diagram forces a hidden assumption up to the surface. It makes a fuzzy plan harder to hide inside.

So `/plan-eng-review` is where I want the model to build the technical spine. That spine has to be able to carry the product vision.

**The review-ready dashboard**

Every review, including CEO, Eng, and Design, records its result. At the end of each review you see a dashboard.

```
+====================================================================+
|                    REVIEW-READY DASHBOARD                          |
+====================================================================+
| Review          | Runs | Last run            | Status    | Required|
|-----------------|------|---------------------|-----------|---------|
| Eng Review      |  1   | 2026-03-16 15:00    | CLEAR     | YES     |
| CEO Review      |  1   | 2026-03-16 14:30    | CLEAR     | no      |
| Design Review   |  0   | —                   | —         | no      |
+--------------------------------------------------------------------+
| Verdict: CLEARED — Eng Review passed                               |
+====================================================================+
```

Eng Review is the only required gate. You can turn it off with `gstack-config set skip_eng_review true`. CEO and Design are informational. One is recommended for a product change. The other is recommended for a UI change.

**From the plan into QA**

When `/plan-eng-review` finishes the test-review section, it writes a test plan into `~/.gstack/projects/`. When you later run `/qa`, it picks that plan up on its own. The engineering review feeds the QA tests. There is no manual copy and paste in between.

### `/plan-design-review` — review the design before any code

This is a senior designer reviewing your plan. The moment is before you write a single line of code.

Most plans describe what the backend does. They never specify what the user actually sees. The empty state. The error state. The loading state. The mobile layout. The risk of AI slop. Those decisions get postponed to the moment of implementation. Then an engineer ships "no items found" as the empty state, because nobody specified a better line.

`/plan-design-review` catches all of that while the plan is still a plan. A fix is still cheap at that point.

It works the same way as `/plan-ceo-review` and `/plan-eng-review`. It is interactive. One question at a time. It uses **STOP + AskUserQuestion**. It scores each design dimension from 0 to 10. It explains what a 10 looks like. Then it edits the plan toward that standard. The score decides the work. A low score means a lot of repair. A high score means a fast pass.

There are seven rounds on the plan. Information architecture. Coverage of interaction states. The user journey. The risk of AI slop. Whether the design system lines up. Responsive layout and a11y. Design decisions that are still open. In each round it looks for a gap. If the gap is obvious, it fixes it. If the gap is a real trade-off, it asks you to make the design choice.

### `/design-consultation` — a design system from zero

`/plan-design-review` audits a site that already exists. `/design-consultation` is for when you have nothing. No design system. No choice of type. No palette. You start from zero. You want a senior designer to sit down and build the whole visual identity with you.

This is a conversation, not a form. The agent asks about your product, your users, and your audience. It thinks about what the product needs to convey. Trust, speed, craft, warmth, or whatever else fits. Then it works backward to concrete choices. It proposes a complete, consistent design system. An aesthetic direction. Typography, which is 3 or more fonts, each with a specific role. A palette with hex values. A spacing scale. A layout method. A motion strategy. Every recommendation comes with a reason. Every choice reinforces the others.

Consistency is only the floor. Every dashboard for a developer tool looks the same. A clean sans serif. A soft gray. A blue accent. They are all consistent. They are also all forgettable. What takes a product from looking fine to something people actually recognize is **a creative risk taken on purpose**. An unexpected serif in the title. A bold accent that nobody in your category uses. Tighter spacing, so the data feels authoritative instead of airy.

That is what `/design-consultation` is really about. It does not only propose a safe system. It proposes the safe choices and the risky choices together. It tells you which is which. These choices make you literate inside the category. Here is where I think you should break the convention, and why. You choose which risks to take. The agent checks that the whole system stays consistent either way.

### `/review` — paranoid staff-engineer mode

A test that passes does not mean the branch is safe.

`/review` exists because a whole class of bugs can survive CI and then hit you in production. This mode is not about making the dream bigger. It is not about making the plan prettier. It asks something else.

**What else can break?**

This is a structural audit, not a nitpick about style. I want the model to look for these things. An N+1 query. A stale read. A race. A bad trust boundary. A missing index. A bug that escaped. A broken invariant. Bad retry logic. A test that passes and still misses the real failure mode. A forgotten handler for an enum. You add a new state or a new type constant, and `/review` follows it through every switch and every allowlist in the repo. Not only the file you changed.

**Fix first**

A finding has to become an action, not only a list. An obvious, mechanical fix is applied on its own. Dead code, a stale comment, and an N+1 query are in this class. You see each one as `[AUTO-FIXED] file:line Problem → what it did`. A genuinely ambiguous issue is surfaced for you to decide. Security, a race, and a design decision are in this class.

**Gaps in completeness**

`/review` now flags an implementation that took a shortcut, when the complete version would take under 30 minutes of Claude Code time. If you picked the 80% solution, and the 100% solution is a lake rather than an ocean, the review calls it out.

### `/qa` — real-browser QA

When something is broken and you do not know why, `/investigate` is your systematic debugger. It follows one iron rule. **No investigation of the root cause, no fix.**

It does not guess and then patch. It traces the data flow. It matches known bug patterns. It tests one hypothesis at a time. If three attempts to fix it all fail, it stops and questions the architecture, instead of thrashing. That is how it prevents the spiral of let me try once more, which burns hours.

**Four modes**

Diff-aware mode turns on by itself on a feature branch. It reads `git diff main`. It recognizes which pages your change touches. Then it tests those pages specifically.

Full mode is a systematic pass over the whole app. It takes 5 to 15 minutes. It records 5 to 10 issues that have evidence.

Quick mode uses `--quick`. This is a 30-second smoke test. The home page, plus the first five navigation targets.

Regression mode uses `--regression baseline.json`. It runs the full mode, then compares the result with a previous baseline.

**Regression tests, written for you**

When `/qa` fixes a bug and has verified the fix, it generates a regression test that captures that exact bad scene. The test carries a full attribution, so you can trace it back to the QA report.

### `/ship` — release-engineer mode

Once I have decided what to build, the technical plan is set, and a serious review has already run, I do not want more talk. I want execution.

`/ship` is for the last mile. It faces a branch that is already ready. It is not the tool for deciding what to build.

This is where the model should stop playing a brainstorming partner and start playing a disciplined release engineer. Sync main. Run the tests that should run. Confirm that the branch is in a sane state. If the repo expects a changelog or a version, update them. Push. Create or update the PR.

**Bootstrapping tests**

If the project has no test framework, `/ship` builds one. It detects the runtime. It looks for a fitting framework. It installs the framework. It writes 3 to 5 real tests against your actual code. It sets up CI/CD with GitHub Actions. It creates `TESTING.md`. The goal is 100% test coverage. Tests make vibe coding safe, rather than yolo coding.

**The coverage audit**

Every run of `/ship` draws a map of code paths from your diff. It looks for the matching tests. It produces an ASCII coverage map with quality stars. A gap gets a test that was generated for it. The body of your PR shows the coverage. `Tests: 42 → 47 (+5 new)`.

**The review gate**

Before `/ship` creates a PR, it looks at the review-ready dashboard. If Eng Review is missing, it asks. It does not block you. The decision is saved per branch. So you are not asked twice.

A lot of branches die after the interesting work is done, when only the boring release work is left. A person procrastinates that part. AI should not.

### `/browse` — eyes for the agent

`/browse` is the Skill that closes the loop. Before it, an agent could think and could write code, and it was still half blind. It could only guess at UI state, the login flow, a redirect, a console error, an empty state, and a broken layout. Now it can go and look.

This is a compiled binary. It talks to a Chromium daemon that stays up. Underneath is Microsoft's Playwright. The first call starts the browser, about 3 seconds. Each call after that is about 100 to 200 milliseconds. The browser keeps running between commands. So cookies, tabs, and localStorage carry over.

**Handing the browser over**

When the headless browser gets stuck, on a CAPTCHA, on MFA, or on a complicated login, hand it to the user.

```
Claude: I am stuck on a CAPTCHA on the login page. Opening a visible Chrome so you can solve it.

        > browse handoff "stuck on login CAPTCHA"

        Chrome opens at https://app.example.com/login with your cookies and tabs intact.
        Solve the CAPTCHA and tell me when you are done.

You:    done

Claude: > browse resume

        New snapshot. Logged in. Continuing QA.
```

The browser keeps all of its state across the handoff. Cookies, localStorage, and tabs stay. After `resume`, the agent gets a new snapshot from the place you left. If the browse tools fail 3 times in a row, it automatically suggests `handoff`.

### `/codex` — a second opinion

When `/review` catches a bug from Claude's point of view, `/codex` brings in a completely different AI, the Codex CLI from OpenAI, to review the same diff. The training is different. The blind spots are different. The strengths are different. Where the two overlap, you learn what is actually true. A finding that only one side makes is a bug that neither one would have caught alone.

**Three modes**

Review mode runs `codex review` on the current diff. Codex reads every changed file. It grades each finding by severity. P1 is critical. P2 is high. P3 is medium. It returns pass or fail. Any P1 is a fail. The review is fully independent. Codex cannot see Claude's review.

Challenge mode is adversarial. Codex actively tries to break your code. It looks for an edge case, a race, a security hole, and an assumption that fails under load. It uses the maximum reasoning effort, which is `xhigh`. You can think of it as a penetration test of your logic.

Consult mode is an open conversation with continuity across the session. You can ask Codex anything about the codebase. A follow-up reuses the same session. So the context is still there. It fits the moment when you ask whether you are thinking about this the right way.

**Across two models**

When `/review` (Claude) and `/codex` (OpenAI) have both reviewed the same branch, you get a comparison across the models. Findings that overlap are high confidence. Findings that belong only to Codex are a different eye. Findings that belong only to Claude are the other eye. This is the two-doctors, one-patient way of reviewing code.

## Safety rails

Four Skills add a rail to any Claude Code session. They work through Claude Code's PreToolUse hook. They are transparent. The scope is this session. There is no config file.

**`/careful`** is for when you are near production, about to run a destructive command, or simply want a net. You can say be careful, or you can run `/careful`. Every Bash command is checked against known dangerous patterns. That includes `rm -rf`, `DROP TABLE`, `git push --force`, `git reset --hard`, `kubectl delete`, and others. Common cleanups of build output are already on the allowlist. `rm -rf node_modules`, `dist`, and `.next` are in that class. Ordinary work does not raise a false alarm.

**`/freeze`** limits every file edit to one directory. When you are debugging a billing bug, you do not want Claude to accidentally "fix" unrelated code in `src/auth/`. `/freeze src/billing` blocks every Edit and every Write outside that path. `/investigate` turns this limit on by itself. It recognizes the module under debug, and it freezes edits inside that directory.

**`/guard`** is full safety. One command contains both `/careful` and `/freeze`. A destructive command gets a warning. Edits are limited to a directory. Use it when you touch production, or when you debug a system that is live.

**`/unfreeze`** removes the boundary set by `/freeze`. After that you can edit everywhere again. The hooks stay registered for this session. They simply allow everything. Run `/freeze` again, and you set a new boundary.

![A ring of parallel workstations](../../assets/inline-gstack-yc-ceo-factory-02.jpg)

## 10–15 parallel sprints

A single gstack sprint is already strong. The real change is running them in parallel. With Conductor you can run 10 to 15 Claude Code sessions at the same time. Each one sits in its own workspace. One does office hours. One does review. One implements a feature. One does QA. You manage them the way a CEO manages a team. You look only at the nodes that need a decision from you. The rest run on their own.

## Greptile integration

[Greptile](https://greptile.com) is a YC company. It reviews your PRs automatically. What it catches are real bugs. A race. A security issue. Something that passes CI and then blows up in production. It has saved me more than once. I like these people.

**How it works**

The problem with any automatic reviewer is triage. Greptile is good. Not every comment is a real issue. Some are false positives. Some flag something you already fixed three commits ago. Without a layer of triage, comments pile up. You start ignoring them. That defeats the purpose.

gstack is what solves this. `/review` and `/ship` can now see Greptile. They read Greptile's comments. They classify each one. Then they act.

A valid issue is added to the critical findings, and it is fixed before release. An issue that is already fixed gets an automatic reply, acknowledging that it was caught. A false positive is pushed back. You confirm it. The reply that explains why it is wrong goes out.

The result is two layers of review. Greptile catches things asynchronously on the PR. Then `/review` and `/ship` triage those findings as part of the normal workflow. Nothing falls through the crack.

**Learning from history**

Every false positive you confirm is saved to `~/.gstack/greptile-history.md`. Later runs automatically skip known false-positive patterns in this repo. `/retro` tracks Greptile's hit rate over time. So you can see whether the signal-to-noise ratio is getting better.

## Why gstack works

Back to three insights from the earlier analysis.

First, a role, rather than a prompt. Each Skill is a role with a clear boundary of duty. It has more structure than a blank prompt.

Second, a stance, rather than knowledge. `plan-ceo-review` does not teach Claude business knowledge. It gives Claude a severe stance for review, and a process that cannot be skipped. That is why an engineering Skill can review a business plan.

Third, a process, rather than chaos. Think, then Plan, then Build, then Review, then Test, then Ship. Each stage has a tool that matches it. Without a process, ten agents are ten sources of mess. With a process, each agent knows what it is supposed to do.

## How this sits with the earlier posts

This is the fourth piece in the Agent Skills series, and the one closest to practice.

Google's five design patterns are the theoretical frame. Anthropic's lessons on Skills are the official method. dontbesilent's analysis of plan-ceo-review is a deep cut of a single Skill. This full gstack guide is a practical guide to a whole toolkit.

Put the four pieces together and they walk from theory to practice. They cover this much of what there is to know about Agent Skills.

## References

- [gstack on GitHub](https://github.com/garrytan/gstack) (MIT)
- [Garry Tan](https://x.com/garrytan), Y Combinator CEO
- [Conductor](https://conductor.build), parallel-sprint tool
- [[top-skill-yc-ceo-review|What a top Skill looks like]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
- [[agent-skills-five-design-patterns|Five design patterns for Agent Skills]]

## Related posts

- [[top-skill-yc-ceo-review|What a top Skill looks like: YC CEO's 600-line review prompt]]
- [[anthropic-skills-lessons|Lessons from hundreds of Skills inside Anthropic]]
- [[taste-at-speed-pm-skill|Taste at Speed: when building is cheap, PM skill changes]]
- [[software-engineering-splits-three|Software engineering is splitting into three layers]]
