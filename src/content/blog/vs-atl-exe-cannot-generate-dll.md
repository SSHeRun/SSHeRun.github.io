---
title: 'VS ATL的exe模板无法生成dll的解决方案'
description: '使用 VS 的 ATL exe 模板生成 DLL 时报 MIDL 无法生成 DLLDATA.C，原因通常是目录路径不对，改好预构建和链接路径即可。'
pubDate: '2021-04-29'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-vs-atl-exe-cannot-generate-dll.jpg'
tags: ['Windows', '教程']
---

## 问题

在 Visual Studio（VS）里用 ATL（Active Template Library）的 `.exe` 模板建好工程后，直接构建附带的代理存根工程，往往会碰到下面这条报错信息：

```
EXEC : error : MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
```

紧接着构建输出里还能看到对应的提示脚本内容：

```
if exist dlldata.c goto :END
echo Error: MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
Exit 1
:END
```

![深夜对着 IDE 排查 ATL 工程](../../assets/inline-vs-atl-exe-cannot-generate-dll-01.jpg)

## 操作过程

整个复现步骤其实很短，基本是照着默认向导一路点下来就会触发：

```mermaid
graph TB
打开VS-->新建ATL项目
新建ATL项目-->选择生成.exe项目
选择生成.exe项目-->产生ATLProject1和ATLProject1PS两个工程
产生ATLProject1和ATLProject1PS两个工程-->运行ATLProject1PS工程
运行ATLProject1PS工程-->提示报错
```

## 错误原因

顺着上面的报错字面去看，好像是主工程里没留接口。但反过来仔细一想，VS 自带的模板应该不会这么麻烦，接口相关的代码理应自动生成才对，因此问题不太可能出在接口本身。

再留意提示脚本里的 `if exist `，这很明显是一条生成前事件。既然脚本只是在检查文件是否存在，那么把查找 `dlldata.c` 的位置改对，应该就能绕开这个报错。

实际情况也正是如此。代理存根（PS）工程里配有一个预构建事件，用来检查 `dlldata.c` 是否存在；但这个文件和代理存根工程的 `.vcxproj` 并不在同一个文件夹里，脚本自然找不到它。需要修改所有配置和平台下的预构建事件，让它到上层对应的主工程目录里去找 `dlldata.c`。

顺着同一条线索往下看，链接代理存根工程时还会遇到同样的问题：链接器会找不到 `ATLProject1ps.def`，因为这个模块定义文件同样放在 `ATLProject1` 文件夹里。

![调整预构建事件与链接器输入](../../assets/inline-vs-atl-exe-cannot-generate-dll-02.jpg)

## 解决方法

既然根源都是路径没指对目录，修复也分成对应的两步。

### 第一步

打开代理存根工程的预构建事件配置，把检查路径指向主工程目录：

```
if exist ../ATLProject1/dlldata.c goto :END
echo Error: MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
Exit 1
:END
```

### 第二步

接着把链接器里模块定义文件的位置也一起改过来，具体入口路径如下：

```mermaid
graph TB
项目属性-->链接器
链接器-->输入
输入-->模块定义文件
模块定义文件-->输入../ATLProject1/ATLProject1PS.def
```

两处都改完后，代理存根工程就能顺利找到 `dlldata.c` 和模块定义文件，原来的 MIDL 报错也就消失了。

## 为什么会找错目录

如果你好奇模板为什么会默认配错，看一眼两个工程各自的工作目录就明白了。MIDL（微软接口定义语言编译器）编译 `.idl` 时，生成的 `dlldata.c`、`*_p.c`、`*_i.c` 都落在**主工程**目录下；而代理存根工程的预构建事件和链接器，默认都以自己的工程目录作为当前目录去找文件。两边目录对不上，就制造出了「文件明明生成了，构建却说没生成」的错觉。目录结构大致如下：

```
ATLProject1/                  ← 解决方案目录
├── ATLProject1/              ← 主工程：MIDL 在这里生成 dlldata.c
│   ├── ATLProject1.idl
│   ├── dlldata.c
│   └── ATLProject1PS.def
└── ATLProject1PS/            ← 代理/存根工程：预构建事件在这里找 dlldata.c
```

至于报错文案里提到的「至少要有一个接口」，那只是脚本里写死的提示语，预构建事件本身只检查文件在不在，并不会去统计接口数量。**看到这类报错时，先确认脚本到底在哪个目录里找文件，往往比怀疑 IDL 更快。**

## 更稳的写法：用宏代替裸相对路径

前面用的 `../ATLProject1/` 虽然能跑通，但它依赖构建时的当前目录。如果希望配置更稳，可以把相对路径换成 MSBuild（微软构建引擎）宏：

```
if exist "$(ProjectDir)..\ATLProject1\dlldata.c" goto :END
echo Error: MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
Exit 1
:END
```

模块定义文件一栏同理，改为 `$(ProjectDir)..\ATLProject1\ATLProject1PS.def`。

这里刻意选用 `$(ProjectDir)`，而不是 `$(SolutionDir)`：用命令行 `msbuild` 单独构建 `.vcxproj` 时没有解决方案上下文，`$(SolutionDir)` 会处于未定义状态，路径又会断掉。

## 排查对照表

如果在套用上面步骤时还是卡住，可以按现象对照下表逐项排查：

| 现象 | 真正原因 | 处理 |
|------|----------|------|
| `MIDL will not generate DLLDATA.C` | 预构建事件在 PS 工程目录里找 `dlldata.c` | 按上文修改预构建事件路径 |
| 链接时报无法打开 `ATLProject1PS.def` | `.def` 在主工程目录 | 修改「模块定义文件」路径 |
| 主工程目录里确实没有 `dlldata.c` | 主工程还没编译，MIDL 没跑过 | 先生成主工程，并确认 PS 工程依赖主工程 |
| IDE 里正常、命令行构建失败 | 用了 `$(SolutionDir)` | 改用 `$(ProjectDir)` 拼路径 |

最后还有一步别漏掉：在「生成依赖项」下的「项目依赖项」里，确认 PS 工程依赖主工程，让 MIDL 一定先跑完，否则并行构建时偶尔还是会复现同一个错误。

## 相关文章

- [[windows-c-drive-cleanup-guide|Windows C盘清理完全指南：安全释放系统空间]]
- [[winpe-pecmd-commands|WinPE下的PECMD命令详解]]
