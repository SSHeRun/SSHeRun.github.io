---
title: 'VS ATL exe template cannot generate a DLL'
description: "When a Visual Studio ATL exe template hits a MIDL DLLDATA.C error, the file is in the main project folder, not missing an interface. Fix two paths to build."
pubDate: '2021-04-29'
updatedDate: '2026-11-16'
heroImage: '../../assets/cover-vs-atl-exe-cannot-generate-dll-en.jpg'
tags: ['Windows', '教程']
lang: en
translationKey: 'vs-atl-exe-cannot-generate-dll'
---

## The error

After creating an ATL (Active Template Library) `.exe` project in Visual Studio, building the companion proxy-stub project often fails with this error:

```
EXEC : error : MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
```

Right alongside it, the pre-build script prints the logic that triggered the failure:

```
if exist dlldata.c goto :END
echo Error: MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
Exit 1
:END
```

![Debugging an ATL project late at night](../../assets/inline-vs-atl-exe-cannot-generate-dll-01.jpg)

## How you get here

Reproducing the error takes just a few clicks through the default wizard:

```mermaid
graph TB
OpenVS["Open Visual Studio"]-->NewATL["New ATL project"]
NewATL-->ChooseExe["Choose an .exe project"]
ChooseExe-->TwoProjects["You get ATLProject1 and ATLProject1PS"]
TwoProjects-->RunPS["Build ATLProject1PS"]
RunPS-->Error["The error above"]
```

## What is actually wrong

Taken at face value, the error makes it sound like you forgot to define an interface. A stock Visual Studio template should generate that automatically, so an interface bug is unlikely to be the real culprit.

Look closely at `if exist` — this is a **pre-build event**. Because the script only checks whether the file is present, pointing it at the right folder for `dlldata.c` should clear the error.

That is indeed what happens here. The proxy-stub (PS) project runs a pre-build event that looks for `dlldata.c`, but the file does not live in the same folder as the PS `.vcxproj`. Update the pre-build event across all configurations and platforms so it checks the main project folder instead.

Linking the PS project hits the exact same directory mismatch: the linker cannot find `ATLProject1ps.def` because that module-definition file also sits inside the `ATLProject1` folder.

![Adjust the pre-build event and linker inputs](../../assets/inline-vs-atl-exe-cannot-generate-dll-02.jpg)

## The fix

Since both failures come from looking in the wrong folder, the fix takes two path updates.

### Step one

Update the PS project's pre-build event so it checks the main project folder:

```
if exist ../ATLProject1/dlldata.c goto :END
echo Error: MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
Exit 1
:END
```

### Step two

Next, update the linker's module-definition file path through Project Properties:

```mermaid
graph TB
Props["Project properties"]-->Linker["Linker"]
Linker-->Input["Input"]
Input-->Def["Module definition file"]
Def-->Path["Set it to ../ATLProject1/ATLProject1PS.def"]
```

Once both paths are updated, the PS project can locate `dlldata.c` and the `.def` file, and the MIDL error disappears.

## Why it looks in the wrong folder

The reason this mismatch happens becomes clear once you check where each project operates. When MIDL (Microsoft Interface Definition Language compiler) compiles the `.idl` file, it writes `dlldata.c`, `*_p.c`, and `*_i.c` into the **main project** folder. The PS project's pre-build event and linker, however, resolve paths relative to their own project folder. Because the two directories disagree, a generated file looks missing. Roughly, the layout looks like this:

```
ATLProject1/                  ← solution folder
├── ATLProject1/              ← main project: MIDL writes dlldata.c here
│   ├── ATLProject1.idl
│   ├── dlldata.c
│   └── ATLProject1PS.def
└── ATLProject1PS/            ← proxy/stub project: pre-build looks for dlldata.c here
```

The message about "at least 1 interface" is simply hard-coded text in the script. The pre-build event checks whether the file exists and never counts interfaces. **When you see this error, check which folder the script is searching before you suspect the IDL.**

## A sturdier version: macros instead of bare relative paths

The relative path `../ATLProject1/` works, yet it relies on the current working directory at build time. Using MSBuild (Microsoft Build Engine) macros is safer:

```
if exist "$(ProjectDir)..\ATLProject1\dlldata.c" goto :END
echo Error: MIDL will not generate DLLDATA.C unless you have at least 1 interface in the main project.
Exit 1
:END
```

Set the module-definition file to `$(ProjectDir)..\ATLProject1\ATLProject1PS.def` in the same way.

Choosing `$(ProjectDir)` over `$(SolutionDir)` is deliberate here. If you build the `.vcxproj` directly from the command line with `msbuild`, there is no solution context, so `$(SolutionDir)` stays undefined and the path breaks again.

## Troubleshooting table

If the build still fails after these edits, match the symptom against the table below:

| Symptom | Real cause | Fix |
|---------|------------|-----|
| `MIDL will not generate DLLDATA.C` | Pre-build event searches the PS project folder for `dlldata.c` | Change the pre-build path as above |
| Linker cannot open `ATLProject1PS.def` | The `.def` lives in the main project folder | Change the module-definition path |
| `dlldata.c` really is missing from the main folder | The main project has not been built, so MIDL never ran | Build the main project first; make the PS project depend on it |
| Works in the IDE, fails on the command line | The path uses `$(SolutionDir)` | Build the path from `$(ProjectDir)` |

Do not skip one final check: open Project Dependencies under Build Dependencies and confirm that the PS project depends on the main project so MIDL always runs first. Otherwise, parallel builds can occasionally trigger the same error again.

## Related posts

- [[windows-c-drive-cleanup-guide|A complete guide to cleaning a Windows C: drive]]
- [[winpe-pecmd-commands|PECMD commands in WinPE]]
