---
title: 'Vibe Coding 的副作用：Cloudflare 让 Workers 默认先登录'
description: 'Cloudflare Access for Workers 把登录门禁绑在 Worker 上，支持账号级默认私有，让预览 URL 不再裸奔。'
pubDate: '2026-08-26'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-cloudflare-workers-access-vibe-coded-apps.jpg'
tags: ['工程', '教程', '工具']
---

AI 让产品、运营、设计都能「vibe code」出一个能用的内部工具，点几下就部署到公网。开发体验爽是爽，安全团队的头也大了：**任何员工都可能把半成品或内部数据意外暴露在互联网上。**

[Cloudflare 这篇官方博文](https://blog.cloudflare.com/workers-protected-by-access/) 推出的 **Access for Workers**，核心就做一件事：**把公司登录门禁直接挂在 Worker 上，而不再指望每个开发者自己记得给每个域名加锁。**

## 旧方案的坑：锁的是域名，不是应用

![内部应用一键加锁](../../assets/inline-cloudflare-workers-access-vibe-coded-apps-01.jpg)

以前必须在 **hostname（主机名）级别**配置 Cloudflare Access。一个 Worker 挂了多少个自定义域名（custom domain）、路由（route）、workers.dev 子域和预览 URL，就要分别想着去加策略。只要新加一个域名忘了配，应用就**直接裸奔**。

预览环境尤其容易出问题。每次执行 `wrangler deploy` 或触发 Pages preview，都可能生成新的预览地址，开发迭代越快，数据泄露的窗口就越多。

## 新方案：策略跟着 Worker 走

现在你可以把 Access 策略**直接绑到 Worker 本身**，也可以在账号级别一键开启默认保护：

- 无论请求从自定义域名、路由、workers.dev 子域还是预览地址进来，都会**先过 Access 鉴权，再进入你的代码**。
- 你可以选择**只保护预览环境**，或者**保护所有主机名**。
- 开启**账号级默认私有**后，现有和未来新建的所有 Worker 都会自动受保护；确实需要公开的单个 Worker，再单独设置放行（bypass）。

当多层规则同时存在时，优先级依次是主机名高于 Worker，Worker 高于账号，也就是最具体的那条规则生效。

## 开发者最该关心的：`ctx.access`

以前要在 Worker 里自己解析 JWT（JSON Web Token，身份令牌）、验签并提取声明（claims）。开启 Access 之后，每个通过认证的请求都会自带 `ctx.access`：

```js
export default {
  async fetch(request, env, ctx) {
    if (!ctx.access) {
      return new Response("Access required", { status: 403 });
    }
    const identity = await ctx.access.getIdentity();
    const email = identity?.email ?? "unknown";
    return new Response(`Hello, ${email}`);
  }
};
```

通过它可以直接拿到 `email`、`name` 和 `groups`，用来做个性化展示、权限控制或审计都很顺手。针对 Agent 或自动化调用场景，它也支持 **service token**（服务令牌）。

本地开发同样不需要每次部署后再登录验证，在 `wrangler.jsonc` 里模拟一个测试身份即可：

```json
{
  "access": {
    "dev": {
      "aud": "my-app",
      "identity": { "email": "admin@company.com" }
    }
  }
}
```

## 内部平台：dispatch Worker 一把锁

![边缘 Worker 与身份验证](../../assets/inline-cloudflare-workers-access-vibe-coded-apps-02.jpg)

如果你在用 **Workers for Platforms** 给员工搭内部部署平台，只要在 **dispatch Worker**（分发入口 Worker）上配一次 Access，整个 namespace（命名空间）里的所有子应用就会默认私有。Cloudflare 还开源了 [internal-sites-template](https://github.com/cloudflare/templates/tree/main/internal-sites-template)，把拖拽部署和默认加锁打包在一起，很适合「人人都能 vibe code，但不能人人都直接上公网」的团队。

## 底层为什么现在才做得顺：FL2

这并不是纯粹的产品包装，背后依赖底层架构的切换。在旧架构 FL1（基于 NGINX 和 Lua）里，Access 跑在 Worker 逻辑之前；如果要按单个 Worker 来挂策略，就必须把路由和执行拆开，牵一发动全身。

新一代 **FL2** 是基于 Rust 的模块化边缘代理，通过严格的分阶段模块和编译期依赖检查，才把「按 Worker 粒度加 Access」安全地落地。基础设施先铺平了，产品层面才敢喊「一键开启」。

## 值得怎么用

结合不同团队的风险点，可以按下面的方式落地：

| 场景 | 建议 |
|------|------|
| 公司全员 vibe 内部工具 | 账号级默认私有，需要公网访问的生产单站再设 bypass |
| 只有预览环境怕泄露 | 仅对 preview 加锁，生产域名保持公开 |
| 个人 side project 团队内测 | 单 Worker 挂 Access 和 IdP，比自建 OAuth 省事 |
| Agent 与自动化访问 | 使用 service token |

## 一个请求到底怎么走

把上面的规则串起来，一个外部请求进来大致会经过这条链路：

```mermaid
graph TD
  A["请求：custom domain / route / workers.dev / preview"] --> B{"命中哪一级策略"}
  B -->|"hostname 级（最具体）"| C["按 hostname 策略"]
  B -->|"Worker 级"| D["按 Worker 策略"]
  B -->|"账号级"| E["默认私有"]
  C --> F{"登录或 service token 通过？"}
  D --> F
  E --> F
  F -->|"否"| G["拦在边缘，代码不执行"]
  F -->|"是"| H["Worker 执行，ctx.access 带身份"]
```

最关键的是最后两格：**没通过鉴权的请求，连你的业务代码都碰不到。**这比在应用里手写 `if (!user) return 401` 可靠得多，后者只要漏掉一个路由就会留下缺口。

## 几个容易踩的坑

真要上线开启默认私有，还有四处常见细节要提前处理。

**1. 门禁不等于权限。** Access 只回答「你是不是公司的人」，不回答「你能不能删这条数据」。应用内部的角色权限判断依然得自己写，而 `ctx.access` 里的 `groups` 正好可以拿来用。

**2. 回调和 webhook 会被一起锁住。** 支付回调、GitHub webhook 和第三方表单推送都不会走公司的 SSO（单点登录）。在账号级一键全开之前，先盘点哪些 Worker 需要接收外部回调，并逐个做好规划：单独放行、改用 service token，或者拆成独立的 Worker。

**3. service token 也是密钥。** 给 Agent 和 CI（持续集成）用的 token 应该放进 Secrets，按用途分别签发并定期轮换，千万不要图省事直接写进代码或仓库。

**4. 本地 mock 身份只能留在本地。** `wrangler.jsonc` 里的 `dev` 身份只是为了本地开发方便，上线前务必确认它只在本地生效，避免把「人人都是 admin」的配置带进生产环境。

## 上线前自查清单

开启之后，可以用下面这张表逐项核对一遍：

| 检查项 | 怎么确认 |
|--------|----------|
| 账号是否默认私有 | 新建一个空 Worker，访问 workers.dev 地址，应被要求登录 |
| 预览 URL 是否加锁 | 随便部署一个 preview，用无痕窗口打开 |
| 公开站点是否显式 bypass | 列出所有需要公网访问的 Worker，逐个确认 |
| 外部回调是否可达 | 用第三方平台的「发送测试回调」功能验证 |
| 代码里是否兜底检查 `ctx.access` | 搜一下入口函数，缺失时返回 403 |

## 小结

Vibe coding 把「谁能部署」的门槛几乎打没了，**默认安全态**就必须跟着产品走，而不能靠开发者记忆兜底。Access for Workers 把零信任配置从「锁域名」推进到「锁应用」，对跑在 Workers 和 Pages 上的团队来说，是一项实打实能减少事故和运维负担的基础配置。

**文档：** [Cloudflare Access for Workers](https://developers.cloudflare.com/workers/configuration/cloudflare-access/)

## 相关文章

- [[hello-world|做一个对 Agent 友好的博客]]
- [[cli-ai-revival|CLI：AI 时代的命令行复兴]]
- [[self-host-mail-server-local-llm-antispam|2026 自建邮件服务器教程]]
- [[x-3-open-source-tools-autoclip-cloud-mail-open-lovable|X 上三款开源神器]]
