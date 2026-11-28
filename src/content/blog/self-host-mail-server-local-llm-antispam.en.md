---
title: "Self-hosting email in 2026, with local LLM spam filtering"
description: "Self-hosting email in 2026 is workable. You need a static IP and PTR at home, and rspamd plus a local model so the full message never goes to a cloud API."
pubDate: '2026-08-26'
heroImage: '../../assets/cover-self-host-mail-server-local-llm-antispam-en.jpg'
tags: ['教程', '工具', '开源']
lang: en
translationKey: 'self-host-mail-server-local-llm-antispam'
---

Spend a week in self-hosting circles and someone will say it: **self-host anything except email.**

Blocklists, the spam folder, and mail that never arrives: those stories are real. In 2026, the last big blocker is mostly solved. **A local model plus rspamd** can classify spam at the level of a big provider, without sending your mail to a cloud API.

This walkthrough follows [Christian Haschek](https://blog.haschek.at/2026/you-should-selfhost-your-mail.html), who runs a managed-service practice, moves companies off Gmail and Microsoft, and moved his own Google Workspace to mail he hosts himself.

![Self-hosted mail and data sovereignty](../../assets/inline-self-host-mail-server-local-llm-antispam-01.jpg)

## Can you run it at home?

A VPS is the safe default. **Home works when every row below is true:**

| Requirement | Why it matters |
|-------------|-----|
| **Static IPv4** | A dynamic IP breaks MX and PTR. Check [blocklists](https://mxtoolbox.com/blacklists.aspx) first |
| **No CGNAT** | Carrier-grade NAT blocks inbound port 25 |
| **A PTR you can edit** | Reverse DNS must resolve to `mail.yourdomain.com`. That takes a ticket to the ISP |
| **Open ports** | `25` `143` `465` `587` `993` |

**Will a short outage lose mail?** Usually no. The sender retries. The author's rule of thumb: **if the link is down less than 40% of the day, mail still arrives.**

## Which mail stack?

| Option | Best for |
|--------|----------|
| **[docker-mailserver](https://docker-mailserver.github.io/)** | **The default pick.** Docker, and sane defaults |
| [Stalwart](https://stalw.art/) | A modern Rust stack |
| [Mailcow](https://mailcow.github.io/) | An all-in-one setup with a web UI |
| Postfix and Dovecot, by hand | Learning, if you accept the maintenance |

He still runs an older ISPConfig install. **Starting today, he would pick docker-mailserver.**

## DNS: miss one record, and you miss the inbox

### SPF: who is allowed to send as you

```txt
v=spf1 mx a ~all
```

### DKIM: a signature on every message

The server generates the keys. You publish the public key as a TXT record:

```txt
v=DKIM1; t=s; h=sha256; p=MIGf[...]B;
```

### DMARC: a policy against forged mail from your domain

This is the policy layer on top of SPF and DKIM. If you are unsure, use a [DMARC generator](https://dmarcian.com/dmarc-xml/).

### The MX record and the A record

1. `mail.yourdomain.com` gets an A record pointing at the server IP.
2. The MX priority is `10`, and the value is `mail.yourdomain.com`.

### PTR, meaning reverse DNS

**Only your ISP or your VPS provider can set this.** The IP must reverse to `mail.yourdomain.com`, or the big providers will bounce you.

![DNS records and deliverability](../../assets/inline-self-host-mail-server-local-llm-antispam-02.jpg)

**Before you go live:** send a test message through [mail-tester.com](https://www.mail-tester.com/). You get SPF, DKIM, DMARC, blocklists, and a content score in one place.

## Antispam: a local model changed the rules

Classic open-source antispam, meaning IP lists, keywords, and Spamhaus, was bad enough to send people back to Gmail. The big providers win because they see billions of messages a day.

### The stack: rspamd's GPT plugin, plus local llama.cpp

[rspamd](https://rspamd.com/) already does DNS checks, Bayes, and blacklists. The **GPT plugin** sends the headers, the subject, and the body to a model and expects JSON:

```json
{
  "probability": 0.85,
  "reason": "unsolicited commercial content with suspicious Punycode URL"
}
```

**The privacy rule:** never send the full message to OpenAI. Run the model locally.

### The model, and how to install it

**Model:** `unsloth/gemma-4-12B-it-qat-GGUF:UD-Q4_K_XL`. About 7GB of RAM or VRAM, and it handles more than one language.

```bash
curl -LsSf https://llama.app/install.sh | sh

llama serve -hf unsloth/gemma-4-12B-it-qat-GGUF:UD-Q4_K_XL \
  --reasoning off -fa on -c 16000 --temp 0.7
```

Open `http://localhost:8080` and see whether the chat UI loads. If it does, the API is ready.

### An rspamd config

`/etc/rspamd/local.d/gpt.conf`:

```ini
allow_ham = true;
allow_passthrough = true;
enabled = true;

type = "openai";
url = "http://192.168.1.5/v1";
model = "unsloth/gemma-4-12B-it-qat-GGUF:UD-Q4_K_XL";
api_key = "this-is-ignored-on-llama.cpp";

max_tokens = 100;
temperature = 0.1;
timeout = 30.0;
json = true;

prompt = "You are an expert email spam classifier. Analyze the following email headers, subject, and body. Respond with a JSON object containing two keys: 'probability' (a floating point number between 0.0 and 1.0 indicating spam probability) and 'reason' (a short sentence explaining why). Output only the raw JSON object, no markdown code fences.";

context {
  enabled = true;
  level = "user";
  min_messages = 5;
  message_ttl = 1209600;
  ttl = 2592000;
}
```

The `context` block stores a digest of recent mail per recipient in Redis, over a 14-day window, and injects it after **5 or more messages**. Classification starts to match how your inbox actually looks, and it stays local.

![Local LLM mail classification pipeline](../../assets/inline-self-host-mail-server-local-llm-antispam-03.jpg)

**No GPU?** Raise `timeout`. Inference on the CPU is slower, and it still works.

rspamd's web UI lets you paste a message and see how it would have been scored. That is how you tune the prompt and the threshold.

## Clients

On the desktop, **[Thunderbird](https://www.thunderbird.net/)**. It is open source, search is good enough, and there is an Android app. If you want webmail, Mailcow and similar bundles include a panel.

## Operations: control means you are responsible

A modern stack applies security updates on its own. **Backups, and a drill where you actually restore, are yours:**

- Lost mail data means lost business history and personal history.
- Run at least one recovery where you pretend the disk died.
- Remote access, key rotation, and rspamd rule updates belong on a regular checklist.

![Mail server ops and backups](../../assets/inline-self-host-mail-server-local-llm-antispam-04.jpg)

## A quick decision

| Your situation | What to do |
|-----------|----------------|
| Static IP, a PTR you can set, and privacy comes first | docker-mailserver at home, plus a local model |
| The home network is shaky | A VPS, with the same stack |
| You only want `@mydomain.com`, and you do not want to run a mail transfer agent | The Cloudflare Workers path, for example Cloud-Mail |
| A team, plus compliance | Mailcow, or a managed host, with strict backups |

## Bottom line

**It works.** A brief outage rarely loses mail. DNS, PTR, and spam were the hard parts, and they now have mature answers.

If you already run a homelab and a local model, connecting rspamd is probably the **next step with the most leverage**: filtering at the level of Gmail, and the data never leaves your network.

---

**Source:** [You should self-host your mail server](https://blog.haschek.at/2026/you-should-selfhost-your-mail.html)

## Related posts

- [[x-3-open-source-tools-autoclip-cloud-mail-open-lovable|Three open-source tools from X]]
- [[windows-c-drive-cleanup-guide|A complete guide to cleaning a Windows C: drive]]
- [[openclaw-deployment-guide|OpenClaw deployment guide]]
- [[cloudflare-workers-access-vibe-coded-apps|Cloudflare Workers Access for vibe-coded apps]]
