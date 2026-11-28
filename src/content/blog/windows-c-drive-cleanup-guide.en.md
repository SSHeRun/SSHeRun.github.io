---
title: 'A complete guide to cleaning a Windows C: drive'
description: 'When C: fills up, clear caches, move folders, then temp files. Turn hibernation off only if you do not need it. Most people need not reinstall.'
pubDate: '2020-09-14'
heroImage: '../../assets/cover-windows-c-drive-cleanup-guide-en.jpg'
tags: ['Windows', '教程']
lang: en
translationKey: 'windows-c-drive-cleanup-guide'
---

A full C: drive is probably one of the most common Windows headaches. The longer you use the machine, the less free space you have. After Windows 10 spread, the system itself started taking more.

What follows is a cleanup path from simple to advanced. The steps are straightforward, and the side effects are small.

> **Safety:** a few of these steps carry some risk to the system or to personal files. Each section is marked with difficulty and safety. Stay inside your own level.

![A Win10 desktop running out of C: space](../../assets/inline-windows-c-drive-cleanup-guide-01.jpg)

| Stage | What you do | Difficulty | Safety | Typical win |
|---|---|---|---|---|
| 1 | Software / Storage Sense caches | Easy | High | A few GB (depends on cache pile-up) |
| 2 | Move personal folders & app caches | Easy | High | Often the biggest slice (WeChat / Downloads) |
| 3 | Temp, logs, large files | Medium | High (don’t delete whole folders) | A few GB to more |
| 4 | Compress / disable hibernate / reinstall | Advanced | Depends | Last resort — back up first |

![Moving load off C: onto another volume](../../assets/inline-windows-c-drive-cleanup-guide-03.jpg)

## 1. The fastest and simplest move: clean with software

**Difficulty: easy. Safety: high.**

Cleaning caches with software is the most ordinary and convenient move. There are plenty of free tools. Huorong's built-in junk cleaner is one of them.

### The cleanup that Windows 10 already has

If you do not want a third-party cleaner, Windows 10 can do this itself.

1. Click Start at the bottom left, then the gear, and open Settings.
2. Open Storage.
3. Turn Storage Sense on.

When space is tight, the system will clean caches on a schedule. You can also run a cleanup immediately from the same screen.

> These clicks match Windows 10 version 1909. Earlier builds look a little different. Upgrade if you can.

## 2. Move apps and personal files off C:

Software cleanup is modest. The space you get back is limited. To go further, you have to move things yourself.

### 1. Move personal folders

**Difficulty: easy. Safety: high.**

In Storage settings, move the personal directories to D: or to another data volume, then apply.

Documents, Pictures, and the rest that were on C: now live on D:.

#### Moving them by hand, when you are not on Windows 10 1909

In This PC, right-click the Desktop folder, open Properties, open Location, then Move. You can park the Desktop folder on another partition.

> **Important:** create the destination folder on the other partition before you move.

Do the same for Documents, Downloads, Pictures, Music, and Videos. You free C: now, and those folders will not eat C: as they grow.

### 2. Move the caches of everyday apps

A lot of everyday software installs on C:. Left alone, the caches get very large. Changing the save path in settings is usually enough to give C: a lot of room back.

**The usual ones:**

| App | What usually balloons | Where to change it |
|---|---|---|
| WeChat desktop | Group images / files — tens of GB is common | Settings → File management → storage path |
| QQ | Chat history and file cache | Message history / file directory in settings |
| Photoshop | Scratch disk | Preferences → Scratch Disks → non-C: |
| Browsers | Downloads and cache | Settings → Downloads / Privacy |

In each app, find the file location or the cache directory, and point it at D: or another volume.

## 3. Clean the Windows folder and the large files by hand

The steps above already free a lot of cache. Next, go after space the system itself is using.

![Moving folders from C: to another volume](../../assets/inline-windows-c-drive-cleanup-guide-02.jpg)

### 1. Clean inside the Windows folder

**Difficulty: medium. Safety: high.**

#### Temp

**Path:** `C:\Windows\Temp`

This holds temporary files and cache. Deleting the files inside will not break the system.

> **Do not delete the folder itself.** Delete only what is inside it. If a file will not delete, it is in use. Reboot, then try again.

#### Logs

**Path:** `C:\Windows\system32\logfiles`

These are records from the system and from software. Most people never need them. The files inside can be deleted.

#### Backup

**Path:** `C:\Windows\winsxs\backup`

These are backup copies of software. They are basically unused. The files inside can be deleted.

#### Prefetch

**Path:** `C:\Windows\Prefetch`

Windows prepares folders you have opened. Cleaning this folder on a schedule saves space. The tradeoff is that a folder you open often may take a little longer to open the next time.

#### Help

**Path:** `C:\Windows\Help`

These are the system help files. Very few people use them. Deleting the files inside is a reasonable trade for the space.

> **Again:** do not delete these folders. Delete the files inside them.

### 2. Go after files that have grown huge

**Difficulty: medium. Safety: high.**

#### Windows.edb, the search database

This is the database for Windows Search. It stores search results as a cache. If you search often, it grows.

**Path:** `C:\ProgramData\Microsoft\Search\Data\Applications\Windows`

You can delete the file. The system will keep running. Or search Indexing Options from the Start menu, open Advanced, and rebuild the index. That resets the size.

> **Important:** on some machines this file is very large, sometimes 70–80 GB. Emptying it can bring a nearly full C: drive back.

### 3. Turn hibernation off

**Difficulty: medium. Safety: high.**

Hibernation writes what is in memory to a cache on disk, so it uses a lot of space. If C: is tight and you do not need hibernation, turn it off.

**Steps:**

1. Right-click Start, choose Search, and type `cmd`.
2. Right-click Command Prompt, and choose Run as administrator.
3. Enter `powercfg -h off`, then press Enter.

Hibernation is now off.

To turn it back on, do the same thing and enter `powercfg -h on`.

### 4. Move the page file off C:

**Difficulty: medium. Safety: medium.**

Some large programs that use a lot of memory, Photoshop for example, cause Windows to set aside disk as a buffer when RAM runs short.

**A tool that can do this:** Lenovo Smart Solution, 联想智能解决工具.

1. Search for 联想智能解决工具.
2. Download the disk-cleanup tool inside it.
3. After you open it, the first item is the virtual-memory setting.
4. Choose custom virtual memory, and put it on another volume, such as D:.
5. Set the maximum a bit larger than the physical memory.
6. Confirm, save, and reboot.

> **Caution:** if this is new to you, go carefully. In some cases this step can make the system less stable.

## 4. What to consider only at the end

The methods above should fix a full C: drive for most people.

### Growing the partition without wiping it (higher risk, not for beginners)

Tools such as DiskGenius or Partition Assistant can resize the partition without wiping the data first. The risk is still there.

### Planning the partitions again (the option to prefer)

Everything above is a repair. The more lasting fix is to give C: more room from the start.

**A reasonable split:**

- **Office work:** give the system volume about 100–120 GB.
- **Design work** (photos, video, CAD): consider using the whole disk as the system volume, and do not split it further.

The next time you reinstall, back up first, delete the old partitions, and create them again. That deals with a full C: drive more thoroughly.

## Summary

From simple to advanced, the order looks like this.

1. **Clean with software.** This is the simplest. Storage Sense in Windows 10, or a third-party cleaner.
2. **Move files.** This is the one worth doing. Personal folders and app caches go to another volume.
3. **Clean by hand.** This is the next step. The folders inside Windows, and the files that have grown huge.
4. **Change system settings.** This goes further. Turn hibernation off, or move the page file.
5. **Repartition.** This is the last option. On the next reinstall, leave C: more room.

Pick the level that matches your skill. Go one step at a time. Put safety first.

## Related posts

- [[winpe-pecmd-commands|PECMD commands in WinPE]]
- [[vs-atl-exe-cannot-generate-dll|VS ATL exe template cannot generate a DLL]]
