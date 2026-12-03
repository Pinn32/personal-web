---
title: Notion 数据库工作流
date: '2026-07-16'
description: 我基于 Notion 数据库搭建的自动化工作流。
tags:
- Notion
- 数据库
- 效率
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716134621505.png
aliases:
- /blogs/ntn-workflows/
---

## 项目进度自动追踪工作流 {#项目进度自动追踪工作流}

这套工作流几乎不需要手动维护就能记录项目进度。三类关联数据库分工协作：任务 → 进度 → 项目。我通过 Notion Calendar 记录任务，数据自动填充至三个数据库；同时，外部应用可以通过 Notion API 读取数据库内容。

比如，我用它来记录本站的开发进度。博客 [Notion 数据库自动同步技巧](/zh/blogs/ntn-db-auto-sync/) 介绍了同步的搭建方式。  
本站数据库：[Quarto Website Database](https://app.notion.com/p/394a25f9fecd80b88fadc11537fb59b0)

<!-- flowchart -->

<figure class="light-content"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260712013355165.svg" alt="" loading="lazy"></figure>

<figure class="dark-content"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260712013519774.svg" alt="" loading="lazy"></figure>

<!-- flowchart -->

我在 Notion Calendar 中将每项任务记入任务数据库 ("Quarto Dev Track")。每日进度由 Rollup 与 Formula 属性自动汇总至进度数据库 ("Quarto Change Log")，并可通过 Notion API 同步至外部应用（例如本站）。项目数据库 ("All Projects") 则集中展示所有项目的进度与关键统计。

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716191552656.png" alt="All Projects 数据库总览" loading="lazy"><figcaption>All Projects 数据库总览</figcaption></figure>

</div>

## 用 Notion 数据库做 CMS {#用-notion-数据库做-cms}

Monthly Love 是我的一个 Web 项目，用 Notion 数据库作为内容管理系统 (CMS)。应用基于 Next.js、TypeScript 与 Notion API，借助 Claude Code 搭建。配置仅需一次，之后所有内容都在 Notion 界面中管理。

代码托管在 GitHub：[Pinn32/monthly-love](https://github.com/Pinn32/monthly-love)  
在线演示见 [monthly-loveletter.vercel.app](https://monthly-loveletter.vercel.app/)（门户密码 `missu`；示例页面密码 `123`）。

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716192021172.png" alt="Monthly Love 数据库：Notion 作为 CMS" loading="lazy"><figcaption>Monthly Love 数据库：Notion 作为 CMS</figcaption></figure>

</div>

## 课程作业管理 {#课程作业管理}

我用 Notion 管理每学期的课程，结合 Notion Calendar 记录作业，实时查看作业进度，自动计算成绩，结课后生成图表与统计数据并提供改进意见。

在线示例：[2026春季学期课程管理](https://app.notion.com/p/3232/2026-Spring-Course-Dashboard-2e8a25f9fecd8075a3d1d5e4dc0df493)

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716191715075.png" alt="课程作业统计与图表" loading="lazy"><figcaption>课程作业统计与图表</figcaption></figure>

</div>

## 其他 Notion 数据库 {#其他-notion-数据库}

作为 Notion 重度用户，我还搭建了不少数据库来打理日常生活，下面是几个例子。

### 自动扣费数据库 {#自动扣费数据库}

管理我的订阅服务。一次性配置后，数据库会自动更新续费日期并按时提醒我。

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716191645135.png" alt="自动扣费提醒数据库" loading="lazy"><figcaption>自动扣费提醒数据库</figcaption></figure>

</div>

### 日志数据库 {#日志数据库}

记录我每天的进步、经验、反思和生活点滴。

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716191751879.png" alt="Journal 数据库（标签分组视图）" loading="lazy"><figcaption>Journal 数据库（标签分组视图）</figcaption></figure>

</div>

### 学习数据库 {#学习数据库}

这个数据库是我所有页面和数据库的主要入口之一，各具体项目在其子页面中逐步落地。

<div class="frame" style="max-width:40rem">

<figure><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260716191821645.png" alt="Learning 数据库总览" loading="lazy"><figcaption>Learning 数据库总览</figcaption></figure>

</div>

## 彩蛋 {#彩蛋}

分享 Notion 页面时链接往往很长，欢迎试用我的 [短链接生成器](/zh/tools/2026-04-06-url-shortener/) ;P
