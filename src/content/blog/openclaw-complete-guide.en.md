---
title: 'OpenClaw / Clawdbot complete guide'
description: "A 24/7 assistant that reaches you first and remembers you. Hardware, real workflows, memory files, and ten optimizations, so it works like a deputy."
pubDate: '2026-03-13'
heroImage: '../../assets/cover-openclaw-complete-guide-en.jpg'
tags: ['OpenClaw', 'Agent', '教程']
lang: en
translationKey: 'openclaw-complete-guide'
---

What is OpenClaw, also called Clawdbot? It is a 24/7 AI assistant that can contact you first, and that keeps a long-term memory. This piece merges three deep tutorials, so you can run it from zero.

![A host that stays on at night](../../assets/inline-openclaw-complete-guide-01.jpg)

## What is Clawdbot?

**Clawdbot is Claude Code, plus a workflow shaped like a bot.**

Here is how it differs from a normal chat model.

| Trait | ChatGPT | Clawdbot |
|-------|---------|----------|
| Interaction | Conversational. You drive it | Automated. It can drive the machine |
| Runtime | On demand | 24/7 in the background |
| Memory | One conversation | Long-term |
| Initiative | It waits | It notifies you |

### Three core abilities

1. **Long-term memory.** Every conversation, your preferences, and things you mentioned in passing.
2. **It reaches you.** A task is done, new mail arrives, or a stock moves.
3. **It runs 24/7.** You can vibe-code while you swim. It runs, corrects, and tests on its own.

---

## Hardware and how to deploy

### What to run it on

**A Mac mini is the recommendation.**

- The power draw is low, so leaving it on is cheap.
- The performance is real. It is Apple silicon.
- The value is good.
- A base model is enough. 32 GB of RAM and a 1 TB disk is comfortable.

**A VPS is the alternative.**

- It is more stable, and you do not buy hardware.
- Local capabilities are fewer, and a fast VPS is expensive.
- Try a cheap VPS first. Upgrade if it earns its keep.

### The network: Tailscale

It solves three things.

1. Every device sits on one virtual local network.
2. You can reach the Mac mini remotely, over VNC.
3. It can be a VPN, if you set an exit node.

Pair it with a UPS, so a blip in power or in the network does not kill the service.

---

## Workflows people actually run

### 1. Task management

- Speak a todo into Telegram.
- It files the item into Apple Reminders.
- It sets a due date.
- It researches ahead of time and packs a brief.

### 2. One full workflow: wrapping Apple Intelligence

1. Find a framework that wraps the Apple Intelligence 3B model as an API compatible with OpenAI.
2. Run tests and score what the model can do.
3. Write it up as a blog post, automatically.
4. Pair local Whisper for speech turned into text.
5. Measure the hit to performance.
6. Summarize it into a post and publish.
7. Package it as a Skill for the next time.

The key is this. It uses a browser the way a person would, and it automates the whole path to publish.

### 3. Information

**X, also called Twitter.**

- Configure Bird CLI, the command-line tool for X.
- Scan the lists you follow, every day.
- Big news goes out immediately. Small stuff becomes a digest, three times a day.
- When something is interesting, you can dig in interactively.

**Operations.**

- Watch how the VPS is used.
- Read the historical logs.
- Recommend a smaller box. The bill goes from $48 a month to $12 a month, which is 75% less.

### 4. It repairs itself, and it iterates

- When it breaks, it fixes itself.
- When it finds a need or a bug, it opens a pull request.
- It can stand up a new Clawdbot instance. That is AI driving AI.

---

## Configuration, and the holes people fall into

### Which model

A sane setup looks like this.

- The main line is Claude CLI authentication.
- The plan is Claude Code Max, at $200 a month, for coding and for experiments.
- The cheaper choice is to set the model to Sonnet 4.5.

### Memory. This is the core

The files are laid out like this.

```
workspace/
├── IDENTITY.md      # who the agent is (name, species, tone, emoji)
├── USER.md          # who you are (name, timezone, preferences, workflows)
├── SOUL.md          # persona (voice, reply templates, boundaries)
├── HEARTBEAT.md     # scheduled jobs
├── MEMORY.md        # long-term memory (core facts, decisions, todos)
├── TOOLS.md         # how to use your custom tools
└── memory/          # dated work notes
    ├── 2026-03-08.md
    └── 2026-03-09.md
```

**Sessions work like this.**

- Each conversation is its own session.
- You can split them by a Telegram ID, or by a Discord channel.
- Do not delete them. They become long-term memory.
- `/new` starts a fresh one. `/reset` clears one.

---

![A layered memory archive](../../assets/inline-openclaw-complete-guide-02.jpg)

## Ten optimizations

### 1. Do not let it forget. There are three methods

A long session gets compacted, and the context is lost.

The fixes are these.

1. Use `memory/` to write down the key decisions and today's progress.
2. Use `SESSION.md` for the current goal, the decisions already made, and the ideas you explicitly killed.
3. Run `/compact` yourself. Do not wait for the automatic compact. Pass a custom prompt.

Two minutes of notes beats twenty minutes of explaining it again.

### 2. Write `IDENTITY.md`

```markdown
- Name: give the agent a name
- Tone: sharp / warm / chaotic / calm
  - sharp: short and direct
  - warm: patient and friendly
- Signature emoji: one that represents it
```

The clearer the role, the less it drifts.

### 3. Write `USER.md`

Include these.

- Who you are.
- What you prefer.
- Your timezone. This matters.
- How you like to write.

For example:

```markdown
Writing:
- pragmatic
- spoken, not theatrical
- like talking to a peer
```

### 4. Configure an allowlist. This is efficiency

```json
{
  "allowlist": [
    "read",
    "search",
    "write_md"
  ]
}
```

The rules are these.

- Low-risk operations stay open. Read, search, and write documents.
- High-risk operations stay locked. Delete, change the config, and publish.

### 5. Use Skills

A Skill is a workflow defined in Markdown. The agent walks the steps. It is a capability you can reuse.

Get them from ClawHub, the public registry, which has 10,000 or more Skills. To install one, drop `SKILL.md` in the right directory.

Start with the two or three you will actually use. Add more after they are a habit.

### 6. Keep training the agent

Three habits.

1. Append the mistake to `LEARNING.md` the moment it fails.
2. Write daily notes in `memory/`. That fights amnesia, and it builds a model of how you work.
3. Correct it while it is happening. Say what was wrong, and what to do instead.

It is painful early. It is cheap later.

### 7. Upload images automatically

The scene is a screenshot in chat, or an asset you want inside a document.

A Node script of about 30 lines does it.

1. Read the file.
2. Compute the MD5.
3. Build the path as `year/month/md5.ext`.
4. Upload it to R2.
5. Return the CDN address.

The free tier of Cloudflare R2 is enough for this.

### 8. Share resources across agents

```bash
# 1. a shared directory
mkdir shared/

# 2. common scripts and config
shared/
├── SHARED.md
├── upload-to-r2.js
└── notion-api.js

# 3. symlink into each agent
ln -s ../../shared agent1/workspace/shared
ln -s ../../shared agent2/workspace/shared
```

Change it once. Every agent picks it up.

### 9. Never let the agent edit its own config

This was a hard lesson. It was asked to edit `openclaw.json`. It wrote the file wrong. Validation failed. The instance restarted 36 times.

The guards are these.

1. Make it read the official docs, and confirm how the fields nest, before it edits.
2. If you only have one instance, a bad edit is a manual repair.
3. If you can, let a second instance manage the config.

### 10. Collaborate in a Telegram group

Three steps.

1. In BotFather, turn Privacy Mode off.
2. Send a message in the group, then hit the getUpdates API, and take the group id.
3. In the config, set `requireMention: false`.

You have to set `requireMention: false`. Otherwise it only answers when it is mentioned.

---

## Treat the agent like a new hire

Do these up front.

1. Write `IDENTITY.md`, `USER.md`, and `LEARNING.md`.
2. Stand up a mechanism for memory.
3. Pick the Skills that fit.
4. Configure the allowlist.

Do these as you go.

1. Log mistakes to `LEARNING.md`.
2. Write notes in `memory/`.
3. Correct it when it drifts.
4. Run `/compact` on a cadence, and keep the context that matters.

Over time it knows you better, it costs less of your attention, and it becomes an actual assistant.

---

## Links

- GitHub: https://github.com/openclaw/openclaw
- Site: https://openclaw.ai
- ClawHub: https://clawhub.com
- Discord: https://discord.com/invite/clawd

---

## Related posts

- [[openclaw-deployment-guide|OpenClaw deployment guide: five setups]]
- [[cli-ai-revival|CLI: the command-line revival in the AI era]]
- [[agent-skills-hub|Agent Skills Hub: finding and managing good Skills]]
- [[hello-world|An agent-friendly blog]]
