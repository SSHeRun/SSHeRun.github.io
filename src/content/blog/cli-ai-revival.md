---
title: 'CLI：AI 时代的命令行复兴'
description: '飞书、钉钉、谷歌、Stripe 等纷纷开源 CLI：相比 GUI 和 MCP，命令行结构清晰、支持管道组合且更省 Token，更适合 Agent 调用。'
pubDate: '2026-04-05'
heroImage: '../../assets/cover-cli-ai-revival.jpg'
tags: ['工程', 'Agent', '工具']
---

## 核心观点

CLI（命令行界面）正在 AI 时代迎来复兴。近期飞书、钉钉、企微、谷歌、Stripe 等巨头都陆续开源了自己的 CLI 产品。背后的原因很直接：**CLI 是 AI 的母语**，相比 GUI（图形用户界面），命令行天然更适合 AI Agent 直接调用。

![弧形终端操作台](../../assets/inline-cli-ai-revival-01.jpg)

## 为什么 CLI 适合 AI？

### CLI 的天然优势

把 CLI 放进 Agent 的工作流里，有五项天然优势立刻显露出来：

1. **纯文本输入与输出。** 大模型天生擅长读写文本，不需要绕道识别界面像素。
2. **结构化输出。** 返回结果规整，方便 Agent 直接解析并交给下一步处理。
3. **报错信息清晰。** 命令行出错时会直接打印具体原因，Agent 和人都更容易定位问题。
4. **易于组合。** 借助管道符，可以把多条小命令串成一条复杂流水线。
5. **具备自解释性。** Agent 只要跑一遍 `--help` 就能现场查清参数用法，这种渐进式披露能省下大量上下文 Token。

### 实际案例

拿视频切分来说，在 GUI 里操作需要导入剪辑软件、拖进度条找时间点、切分再导出；换成 CLI，一行命令就能直接跑完：

```bash
# GUI 方式：导入剪辑软件 → 找时间点 → 切分 → 导出
# CLI 方式：一行命令搞定
ffmpeg -i input.mp4 -t 00:00:5 -c copy part1.mp4
```

## 两个重要开源项目

除了大厂自带的官方工具，社区里还冒出了两个专门帮存量软件「补出命令行」的开源项目。

### 1. CLI Anything

它的核心功能是用一行命令，把任意开源软件改造成 CLI 版本。整套自动化流程分成 7 步：

1. 分析目标软件的源代码，找出图形界面背后真正的 API 逻辑。
2. 规划清晰的 CLI 命令分组。
3. 设计输入与输出格式。
4. 编写命令行实现代码。
5. 补齐对应的测试用例。
6. 更新使用文档。
7. 打包发布。

一个很直观的实战案例，是把拖拽式画图工具 draw.io 改造成 CLI。原本画流程图必须在界面上手动拖框连线；CLI 化之后，AI 可以直接通过命令行生成流程图和架构图，而且产出的文件依然能在 draw.io 里正常打开和继续编辑。

```bash
# 安装
/plugin marketplace add HKUDS/CLI-Anything
/plugin install cli-anything

# 使用
/cli-anything:cli-anything ./drawio
```

目前项目已经测试覆盖了包括 OBS、draw.io 在内的 11 款软件。

### 2. OpenCLI

如果目标软件没有开源，而是网页或桌面壳子，OpenCLI 的思路是把任意网站或 Electron 应用直接转换成 CLI。

安装方式很常规：

```bash
npm install -g @jackwener/opencli
```

装好之后，查资讯、问模型或搜职位都能在终端里一行搞定：

```bash
# 查询 Hacker News 热门话题
opencli hackernews top --limit 5

# 询问 Grok
opencli grok ask "你的问题"

# Boss 直聘搜索职位
opencli boss search --city 青岛 --keyword 软件开发 -f json
```

它的几个特点很贴合日常自动化需求：

- 内置支持几十种常见网站和工具。
- 支持二次开发，可以按需补充自定义命令。
- 底层自动驱动浏览器抓取页面，再把干净的结果送回命令行。

## CLI 与 MCP 的对比

聊到让 Agent 调用外部工具，绕不开和 MCP（模型上下文协议）的对比。

### MCP 的劣势

1. **上下文占用偏高。** 接入时往往要把所有工具名、参数定义和使用示例一股脑塞进上下文窗口。
2. **对人类不太友好。** 调用过程像黑盒，一旦报错很难手动复现和调试。
3. **不支持管道符。** 没法像 CLI 那样顺手把前一个命令的输出直接灌进下一个命令。

在 ScaleKit 的测试里，拿 GitHub 官方 MCP 和 GitHub CLI 做同任务对比，CLI 消耗的 Token 数量比 MCP 少了成倍不止。

### CLI 的管道符优势

下面这条筛选并导出 Issue 的命令，一次就能把拉取、解析、过滤、排序和写 CSV 全做完：

```bash
# 一条命令完成复杂任务
gh issue list --repo openclaw/openclaw | 
  ConvertFrom-Json | 
  Where-Object {$_.title -like "*bug*"} | 
  Sort-Object created_at | 
  Export-Csv bugs.csv
```

如果换成 MCP 来实现同样的流程，Agent 往往要来回多次调用工具，Token 消耗和等待时间都会明显往上蹿。

### MCP 的优势

当然，MCP 也有 CLI 很难替代的适用场景：

1. **多租户场景。** 能做更细粒度、更严格的权限隔离与控制。
2. **标准化安装包。** 具备统一的鉴权与分发规范。
3. **云端部署。** 更契合托管在云端的 AI Agent 平台。

### 技术融合趋势

两条路线其实已经在互相吸收对方的长处：

- **Claude Code 和 Codex** 都上线了 tool search 功能，改成按需加载 MCP 工具定义，明显借鉴了 CLI 的渐进式披露思路。
- **MCPorter** 则干脆做了一层桥接，把现有 MCP 服务直接转换成 CLI 格式供 Agent 调用。

![玻璃管道数据流](../../assets/inline-cli-ai-revival-02.jpg)

## 官方 CLI 工具示例

除了社区封装，主流平台自带的官方 CLI 已经相当好用。

### GitHub CLI

登录后就能直接查 Issue、建仓库，命令干净利落：

```bash
# 安装后登录
gh auth login

# 查看 issue
gh issue list --repo openclaw/openclaw

# 创建仓库
gh repo create my-new-repo
```

除了 GitHub，飞书、钉钉、企微、Stripe 等平台也都推出了各自的官方 CLI。

## 对我的启发

把这些工具和对比收拢到一起，有四点可以直接落到日常产品和工作流里。

### 1. 产品设计思路

如果想让自己的软件支持 AI Agent 调用，**可以优先考虑提供 CLI，而不是一上来就写 MCP**。CLI 的 Token 消耗更低，省去了实现整套 MCP 协议的开发成本，而且同时对人类和 AI 友好——人自己也能随时在终端里测试和排查问题。

### 2. CLI Anything 的价值

换个角度看，以后如果要给既有软件补 CLI 能力，本质上就是让 **CLI Anything 帮你自动生成一份命令行版本的操作说明书**。团队不需要一行行手写 CLI 代码，AI 会自动读源码生成对应命令；以 draw.io 为例，全过程大约 46 分钟就能自动跑完。

### 3. 工作流自动化

把各种 CLI 工具和 AI Agent 拼在一起，就能覆盖自动化操作软件与网站、串联多个工具形成完整工作流，并把大量重复手工操作交出去。

### 4. 当前可用的工具

目前顺手就能拿来试的工具主要有四类：

- **CLI Anything**：把开源软件自动改造成 CLI。
- **OpenCLI**：把网站和 Electron 应用包装成 CLI。
- **官方 CLI**：GitHub、飞书、钉钉等平台原生提供。
- **MCPorter**：由 OpenClaw 作者开发，负责把 MCP 转成 CLI。

## 行动清单

- [ ] 尝试用 CLI Anything 把常用的开源工具 CLI 化
- [ ] 探索 OpenCLI 支持的网站列表，看有哪些可以自动化
- [ ] 研究如何把自己的产品设计成 CLI 优先
- [ ] 关注 MCP 和 CLI 的融合趋势

## 相关资源

- CLI Anything：https://github.com/HKUDS/CLI-Anything （2.5 万 Star）
- OpenCLI：https://github.com/jackwener/opencli
- 视频版：https://www.bilibili.com/video/BV1G29EBGE8b/
- GitHub CLI：https://cli.github.com/

---

*来源：[V2EX - TechShrimp](https://www.v2ex.com/t/1203629)*

## 相关文章

- [[hello-world|做一个对 Agent 友好的博客]]
- [[openclaw-complete-guide|OpenClaw/Clawdbot 完全指南：从入门到精通]]
- [[learn-by-scraping|学一个新领域，我现在的第一步是把它抓下来]]
