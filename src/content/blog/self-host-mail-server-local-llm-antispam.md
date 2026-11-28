---
title: "自建邮件服务器：docker-mailserver + rspamd + 本地 LLM 反垃圾"
description: '2026 年自建邮件不再只是恐怖故事。家里要静态 IP 和 PTR，反垃圾用 rspamd 接本地模型，全文不必发给云端。'
pubDate: '2026-08-26'
heroImage: '../../assets/cover-self-host-mail-server-local-llm-antispam.jpg'
tags: ['教程', '工具', '开源']
---

在自建社区里，有一句老话：**什么都能自己搭，就是别碰邮件服务器。**

进了黑名单、邮件进不了收件箱、反垃圾形同虚设，这些吓人的故事不是假的。到了 2026 年，情况变了。**本地的大语言模型，加上 rspamd**，把最后一道坎，也就是垃圾邮件，基本填平了。如果你在意数据留在自己手里，这篇值得认真看。

原文来自一位做托管服务的从业者 [Christian Haschek](https://blog.haschek.at/2026/you-should-selfhost-your-mail.html)。他帮企业从 Gmail 和 Microsoft 迁出来，也把自己的 Google Workspace 换成了自己托管的邮箱。

![自建邮件与数据主权](../../assets/inline-self-host-mail-server-local-llm-antispam-01.jpg)

## 先回答：家里能跑吗？

通常建议用 VPS。但是**家里的网络如果下面几条全都满足，是可以跑的，而且可以认为 100% 能跑**：

| 条件 | 为什么重要 |
|------|-----------|
| **静态 IPv4** | 动态 IP 会让 MX 和 PTR 失效。先查 [黑名单](https://mxtoolbox.com/blacklists.aspx) |
| **不是 CGNAT** | 运营商那层大内网 NAT 之下，外网连不进 25 端口 |
| **PTR 可以改** | 反向 DNS 必须解析到 `mail.yourdomain.com`，这只能找运营商开 |
| **端口开放** | `25` `143` `465` `587` `993` |

**断网会丢信吗？** 一般不会。SMTP 的发件方会重试。作者的经验是，**每天断网的时间少于 40%，仍然正常**。早期互联网经常中断，这套协议就是为这种情况设计的。

## 选什么邮件软件？

| 方案 | 适合谁 |
|------|--------|
| **[docker-mailserver](https://docker-mailserver.github.io/)** | **从零开始的首选**。Docker 一键部署，默认值合理 |
| [Stalwart](https://stalw.art/) | 现代的 Rust 技术栈，适合在意性能的人 |
| [Mailcow](https://mailcow.github.io/) | 想要网页管理面板的一体化方案 |
| 纯手工的 Postfix 加 Dovecot | 给极客和学习用，维护成本高 |

作者因为历史原因用的是 ISPConfig。**如果今天新开一套，他会选 docker-mailserver。**

## DNS：不配齐，就进不了收件箱

邮件软件通常会引导你，核心就是这几条。

### SPF：谁有资格代你发信

```txt
v=spf1 mx a ~all
```

### DKIM：每封邮件的加密签名

服务器生成一对密钥，把公钥写进 DNS 的 TXT 记录，形状像这样：

```txt
v=DKIM1; t=s; h=sha256; p=MIGf[...]B;
```

### DMARC：防止别人伪造你的域名

它是 SPF 和 DKIM 上面的那一层政策。拿不准的话，用这个 [DMARC 生成器](https://dmarcian.com/dmarc-xml/)。

### MX 记录和 A 记录

1. `mail.yourdomain.com` 的 A 记录指向服务器 IP。
2. MX 记录的优先级是 `10`，值是 `mail.yourdomain.com`。

### PTR，也就是反向 DNS

**只能由运营商或 VPS 商家来设置。** 你的 IP 反向解析必须回到 `mail.yourdomain.com`，否则大厂的邮箱会直接拒收。

![DNS 记录与邮件可达性](../../assets/inline-self-host-mail-server-local-llm-antispam-02.jpg)

**上线之前必做的一件事：** 去 [mail-tester.com](https://www.mail-tester.com/) 发一封测试信，看 SPF、DKIM、DMARC、黑名单和内容评分。作者说，这个工具救过他很多次。

## 反垃圾：本地模型改变了规则

传统的开源反垃圾靠 IP 黑名单、关键词和 Spamhaus。**效果差到会把人逼回 Gmail。** 大厂的优势，是每天处理几亿封邮件攒下来的集体判断。

### 方案：rspamd，加上 GPT 插件，再接本地的 llama.cpp

[rspamd](https://rspamd.com/) 本身就有黑名单、DNS 查询和贝叶斯过滤。真正发生质变的是 **GPT 插件**。它把邮件的 headers、subject 和 body 交给模型，让模型返回一段 JSON：

```json
{
  "probability": 0.85,
  "reason": "unsolicited commercial content with suspicious Punycode URL"
}
```

**隐私上的前提：** 邮件是高度敏感的数据，**不能**把全文发给 OpenAI 的接口。办法是用**本地模型**。

### 推荐的模型和安装

**模型：** `unsloth/gemma-4-12B-it-qat-GGUF:UD-Q4_K_XL`。大约 7GB 的内存或显存，支持多语言，用来做分类够用。

```bash
# macOS / Linux
curl -LsSf https://llama.app/install.sh | sh

# 启动 OpenAI 兼容 API
llama serve -hf unsloth/gemma-4-12B-it-qat-GGUF:UD-Q4_K_XL \
  --reasoning off -fa on -c 16000 --temp 0.7
```

浏览器打开 `http://localhost:8080` 能聊天，就说明服务是好的。

### rspamd 的配置示例

`/etc/rspamd/local.d/gpt.conf`：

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

`context` 这一段会在 Redis 里存每个收件人近期邮件的摘要，窗口是 14 天。**积到 5 封以上**之后，才开始把这些摘要放进提示词。分类会越来越懂你的收信习惯，而且全程都在本地。

![本地 LLM 邮件分类流水线](../../assets/inline-self-host-mail-server-local-llm-antispam-03.jpg)

**没有 GPU 怎么办？** 把 `timeout` 调大。用 CPU 推理会慢，但能跑。

rspamd 自带网页界面。你可以粘贴任意一封邮件，看它当时会怎么判。调提示词和阈值的时候，这个界面很有用。

## 客户端用什么？

作者在桌面上用 **[Thunderbird](https://www.thunderbird.net/)**。它开源，搜索够用，Android 上也有。喜欢网页邮箱的人，可以选 Mailcow 这类套件自带的面板。

## 运维：你掌控一切，也负责一切

docker-mailserver 这类现代方案支持自动的安全更新。但是**备份，以及真的去演练恢复**，是你自己的事：

- 邮件数据丢了，等于业务通信和个人通信一起没了。
- 至少做一次「假装硬盘坏了」的恢复测试。
- 远程访问、密钥轮换、rspamd 规则更新，放进常规的检查清单。

![邮件服务器运维与备份](../../assets/inline-self-host-mail-server-local-llm-antispam-04.jpg)

## 快速决策

| 你的情况 | 建议 |
|---------|------|
| 有静态 IP，也能改 PTR，而且在意隐私 | 在家里跑 docker-mailserver，再加本地模型 |
| 家里的网络条件一般 | 用 VPS（例如 Hetzner），软件栈相同 |
| 只要 `@mydomain.com` 能收发，不想养一套邮件传输系统 | 看 Cloudflare Workers 那条路线，例如 Cloud-Mail |
| 要满足企业合规，而且是多人协作 | 用 Mailcow，或者托管服务，再加上严格的备份策略 |

## 结论

**能建起来，能用，垃圾邮件也可以控住。** 服务器短时间停机，不会把信弄丢。真正卡住人的是 DNS、PTR 和反垃圾，这些现在都有成熟的解法。

如果你已经在跑家庭实验室，也已经有本地模型，把 rspamd 接上去，可能是**下一步里性价比最高的一件事**。收件箱的过滤可以接近 Gmail，数据不出家门。

---

**参考原文：** [You should self-host your mail server](https://blog.haschek.at/2026/you-should-selfhost-your-mail.html)

## 相关文章

- [[x-3-open-source-tools-autoclip-cloud-mail-open-lovable|X 上三款开源神器]]
- [[windows-c-drive-cleanup-guide|Windows C盘清理完全指南]]
- [[openclaw-deployment-guide|OpenClaw 部署完全指南]]
- [[cloudflare-workers-access-vibe-coded-apps|Cloudflare Workers Access]]
