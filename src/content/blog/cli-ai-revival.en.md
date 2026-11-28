---
title: 'CLI: the command-line revival in the AI era'
description: "Feishu, DingTalk, Google, and Stripe are all shipping CLIs: compared with GUIs and MCP, command lines use fewer tokens and compose cleanly for AI agents."
pubDate: '2026-04-05'
heroImage: '../../assets/cover-cli-ai-revival-en.jpg'
tags: ['工程', 'Agent', '工具']
lang: en
translationKey: 'cli-ai-revival'
---

## The claim

The CLI (command-line interface) is enjoying an AI-era revival. Feishu, DingTalk, WeCom, Google, Stripe, and other major platforms have all recently open-sourced CLI products. The reason is straightforward: **a CLI is an AI's native language**, making it far easier for an agent to invoke than a GUI (graphical user interface).

![A curved terminal console](../../assets/inline-cli-ai-revival-01.jpg)

## Why CLIs fit AI

### Natural advantages

When you put a CLI inside an agent workflow, five built-in advantages stand out right away:

1. **Text in and text out.** Language models are native text machines and do not have to guess at pixels on a screen.
2. **Structured output.** Command results come back in predictable formats that agents can parse cleanly.
3. **Clear errors.** Explicit failure messages make debugging far easier for both agents and humans.
4. **Composability.** Shell pipes let you chain small commands into multi-step workflows.
5. **Self-explaining flags.** Running `--help` gives an agent progressive disclosure on demand instead of burning tokens upfront.

### A concrete case

Trimming a video in a GUI means importing the file, scrubbing to the timestamp, splitting, and exporting. On the command line, a single command handles the whole job:

```bash
# GUI: import into an editor → find the cut → split → export
# CLI: one command
ffmpeg -i input.mp4 -t 00:00:5 -c copy part1.mp4
```

## Two projects worth knowing

Beyond vendor-built tools, two open-source projects are turning existing software and websites into command lines.

### 1. CLI Anything

CLI Anything turns any open-source application into a CLI with a single command. Its automated pipeline runs through 7 steps:

1. Read the source code to uncover the real API logic behind the UI.
2. Plan logical command groups.
3. Design clean inputs and outputs.
4. Implement the CLI code.
5. Write test cases.
6. Update documentation.
7. Publish the package.

A vivid real-world example is converting draw.io, a drag-and-drop diagramming tool, into a CLI. Instead of dragging boxes around a canvas, an agent can generate flowcharts and architecture diagrams directly from the terminal, and the output files still open cleanly inside draw.io for manual edits.

```bash
# Install
/plugin marketplace add HKUDS/CLI-Anything
/plugin install cli-anything

# Use
/cli-anything:cli-anything ./drawio
```

So far, the project has been tested on 11 applications, including OBS and draw.io.

### 2. OpenCLI

When an app is closed-source, a website, or an Electron desktop wrapper, OpenCLI converts it into a command-line tool instead.

Install it globally with npm:

```bash
npm install -g @jackwener/opencli
```

Once installed, browsing news, querying models, or searching job boards all become one-liners:

```bash
# Hacker News top stories
opencli hackernews top --limit 5

# Ask Grok
opencli grok ask "your question"

# Search jobs on BOSS Zhipin
opencli boss search --city Qingdao --keyword "software engineer" -f json
```

Three traits make it handy for everyday automation:

- It already supports dozens of websites and tools out of the box.
- You can extend it with custom commands for your own workflows.
- Under the hood, it drives a browser automatically and prints clean results back to the terminal.

## CLI versus MCP

Any discussion of giving agents tool access quickly runs into a comparison with MCP (Model Context Protocol).

### Where MCP is weaker

1. **Heavy context overhead.** Standard MCP setups inject every tool name, parameter schema, and usage example into the prompt context upfront.
2. **Harder for humans to inspect.** Calls behave like a black box, making failures harder to debug and reproduce manually.
3. **No shell pipes.** You cannot chain tool outputs together into a single streaming pipeline the way you can on the command line.

In ScaleKit's benchmark comparing the official GitHub MCP server against the GitHub CLI, the CLI used multiples fewer tokens for the same tasks.

### The pipe advantage

One command can list issues, parse JSON, filter by title, sort by timestamp, and export to CSV in a single pass:

```bash
# One pipeline for a real job
gh issue list --repo openclaw/openclaw |
  ConvertFrom-Json |
  Where-Object {$_.title -like "*bug*"} |
  Sort-Object created_at |
  Export-Csv bugs.csv
```

Doing the same job over MCP requires repeated tool calls, driving up both token spend and wall-clock time.

### Where MCP is stronger

Still, MCP shines in setups where plain CLIs fall short:

1. **Multi-tenant environments**, where strict permission boundaries are mandatory.
2. **Standardized packaging**, offering a shared authentication and distribution model.
3. **Cloud deployments**, which fit hosted AI agent platforms cleanly.

### The two are starting to meet

Both approaches are already borrowing ideas from each other:

- **Claude Code and Codex** added tool search to load MCP definitions on demand, directly borrowing CLI-style progressive disclosure.
- **MCPorter** bridges the two worlds by wrapping an MCP server as a CLI that agents can call.

![Data flowing through glass pipes](../../assets/inline-cli-ai-revival-02.jpg)

## Official CLIs

Alongside community wrappers, first-party CLIs from major platforms are already mature enough for daily agent use.

### GitHub CLI

Sign in once, and checking issues or spinning up repositories takes one line:

```bash
# Sign in after install
gh auth login

# List issues
gh issue list --repo openclaw/openclaw

# Create a repo
gh repo create my-new-repo
```

Feishu, DingTalk, WeCom, Stripe, and other platforms now maintain official CLIs of their own as well.

## What I take from this

Pulling these tools and tradeoffs together yields four practical takeaways.

### 1. Product design

If you want AI agents to operate your software, **start with a CLI before jumping straight to MCP**. It burns fewer tokens, costs less to build since you skip implementing the full MCP protocol, and works smoothly for both models and humans—you can test and debug every command yourself.

### 2. What CLI Anything is really for

When an existing codebase eventually needs a command line, CLI Anything essentially acts as **an auto-generated command-line manual** built straight from your repo. Instead of hand-writing wrappers, the AI reads the source and produces the CLI automatically—finishing draw.io end-to-end in about 46 minutes.

### 3. Workflow automation

Pairing CLI tools with an AI agent lets you automate desktop apps and websites, chain multiple tools into coherent workflows, and cut down repetitive manual chores.

### 4. What you can use today

Four tool categories are ready to try right now:

- **CLI Anything**: converts open-source software into CLIs.
- **OpenCLI**: wraps websites and Electron apps as CLIs.
- **Official CLIs**: first-party tools from GitHub, Feishu, DingTalk, and others.
- **MCPorter**: built by the OpenClaw author to translate MCP servers into CLIs.

## Action list

- [ ] Try CLI Anything on an open-source tool you already use
- [ ] Browse the sites OpenCLI supports and pick one to automate
- [ ] Think about designing your own product CLI-first
- [ ] Watch how MCP and CLI continue to converge

## Links

- CLI Anything: https://github.com/HKUDS/CLI-Anything (25k stars)
- OpenCLI: https://github.com/jackwener/opencli
- Video: https://www.bilibili.com/video/BV1G29EBGE8b/
- GitHub CLI: https://cli.github.com/

---

*Source: [V2EX — TechShrimp](https://www.v2ex.com/t/1203629)*

## Related posts

- [[hello-world|An agent-friendly blog]]
- [[openclaw-complete-guide|OpenClaw / Clawdbot complete guide]]
- [[learn-by-scraping|When I learn a new field, I scrape it first]]
