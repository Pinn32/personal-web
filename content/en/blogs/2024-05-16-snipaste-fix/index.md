---
title: Fix Snipaste Stuck on Top of the Screen
date: '2024-05-16'
description: Three ways to handle a frozen Snipaste paste that pins itself over the
  whole screen.
tags:
- Windows
- Software
- Tips
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716195638111.png
aliases:
- /blogs/snipaste-fix/
---

## The Problem {#the-problem}

- Operating system: Windows 10
- Snipaste version: 2.9.1

Snipaste froze while taking a screenshot. The paste pinned itself over the entire screen and could not be closed, and it blocked every other window.

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716222648765.png" alt="The Frozen Paste Pinned over the Entire Screen" loading="lazy"><figcaption>The Frozen Paste Pinned over the Entire Screen</figcaption></figure>

</div>

## Method 1: Kill the Snipaste Process {#method-1-kill-the-snipaste-process}

This takes advantage of how Snipaste replaces pastes: swap the full-screen paste for a small one first, then end the process.

1. Press `Win + S` to bring up the taskbar and the search bar.
2. Type one or two short words in the search box and copy them.
3. Press `F3` to paste. The new paste (the text you just copied) replaces the old full-screen one. It is still frozen, but small enough to leave the rest of the screen usable.
4. Press `Ctrl + Shift + Esc` (or right-click the taskbar) to open Task Manager, switch to the Details tab, find `snipaste.exe`, right-click it, and end the task. Reopen Snipaste afterwards and it works normally.

<div class="frame" style="max-width:25rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716223045315.png" alt="Bring Up the Search Bar and Copy Some Text" loading="lazy"><figcaption>Bring Up the Search Bar and Copy Some Text</figcaption></figure>

</div>

<div class="frame" style="max-width:35rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716223649756.png" alt="End snipaste.exe in Task Manager" loading="lazy"><figcaption>End snipaste.exe in Task Manager</figcaption></figure>

</div>

## Method 2: Restart the Computer {#method-2-restart-the-computer}

1. Press `Win + D` (or another shortcut such as `Win + S`) to bring up the taskbar.
2. Close all other programs from the taskbar, then restart the computer.

## Method 3: Uninstall and Reinstall {#method-3-uninstall-and-reinstall}

1. Press `Win + D` (or another shortcut) to bring up the taskbar.
2. Open the Start menu, find Snipaste, right-click to uninstall, then install it again.
