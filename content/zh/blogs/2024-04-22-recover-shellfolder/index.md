---
title: 误移系统文件夹恢复
date: '2024-04-22'
description: 恢复意外移到磁盘根目录的 Windows 系统文件夹, 如 `文档`, `视频`, `图片`等。
tags:
- Windows
- 教程
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615210515071.png
toc_expand: 2
aliases:
- /blogs/recover-shellfolder/
---

<style>
figcaption {
   text-align: center;
}
</style>

## 前言 {#前言}

这是我在 Notion 写下的第一篇较长的问题解决记录，也是我养成"记录解决过程"这一习惯的起点，既为分享，也留作日后自查。

写完之后，我用 Notion 记录的频率明显提高。此外，深究这个问题让我第一次接触到 VSCode，从此初识 IDE，也由此燃起了对编程的兴趣。

[总结](#总结) 部分里提炼了核心结论与最简解决方案；正文中则详细记录了问题的发现与探索过程。

## 总结 {#总结}

### 问题 {#问题}

Win10 系统文件夹（Shell Folders，如 `桌面`、`文档`、`图片`）被意外移动至磁盘根目录（如 `D:\`、`E:\`），如何恢复？

### 解决方法 {#解决方法}

1. **新建目标文件夹**（如 `E:\Users\UserName\Videos\`）
2. **修改注册表**
   - 按 `Win + R` 输入 `regedit`
   - 导航至 `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders`
   - 找到数据值为磁盘根目录（如 `E:\`）的条目
   - 将其改为新建文件夹的路径（如 `E:\Users\UserName\Videos\`）
   - 保存后重启电脑
3. **显示系统隐藏文件**
   - 打开目标文件夹
   - 进入 `文件 > 选项 > 查看`
   - 勾选 `⏺ 显示隐藏的文件、文件夹或驱动器`
   - 取消勾选 `◻ 隐藏受保护的操作系统文件`
4. **修改 `desktop.ini`**
   - 用记事本打开 `desktop.ini`
   - 填写 `IconResource` 和 `LocalizedResourceName` 项，编号可在 [表 1](#tbl-shellfolder-resource) 查询
   - 显示名称若不想引用资源索引，也可直接填写中文显示名 `LocalizedResourceName=<中文显示名>`，再按 [方法1](#方法1) 修改编码方式并保存

```ini {title="desktop.ini"}
[.ShellClassInfo]
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,<显示名称资源编号>
IconResource=%SystemRoot%\system32\imageres.dll,<图标资源编号>
<其他项...>
```

> 注：修改完成后，记得重新隐藏步骤 3 中显示的系统文件。

## 问题: 误移系统文件夹 {#问题-误移系统文件夹}

某天整理 C 盘，发现 `C:\Users\<用户名>` 下还有一批系统文件夹未迁移至 E 盘，便打算一并处理。

<figure id="fig-sysfolders" style="max-width:8rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig1.png" alt="系统文件夹" loading="lazy"><figcaption>图 1：系统文件夹</figcaption></figure>

我打开 `保存的游戏` 的 `属性 > 位置`，把路径 `C:\Users\Lenovo\Saved Games` 直接改成 `E:\`，再点击 `移动`。

<figure id="fig-relocate-folder" style="max-width:24rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig2.png" alt="更改文件夹位置" loading="lazy"><figcaption>图 2：更改文件夹位置</figcaption></figure>

结果 `保存的游戏` 就此消失——我这才意识到，自己把 E 盘根目录本身设成了目标路径。我开始搜索解决方案，但结果与预期不符。

<figure id="fig-search-sol" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig3.png" alt="搜寻解决办法" loading="lazy"><figcaption>图 3：搜寻解决办法</figcaption></figure>

于是我改用其他系统文件夹作为关键词：`视频`（名字太常见，结果嘈杂）、`3D 对象`（名字独特，但知名度低）、`桌面`（情况特殊，方案未必通用）等。

<figure id="fig-search-other-sysfolders" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig4.png" alt="搜寻类似系统文件夹" loading="lazy"><figcaption>图 4：搜寻类似系统文件夹</figcaption></figure>

几经尝试，最终锁定了解决方案：修改注册表。

<figure id="fig-sol-modify-reg" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig5.png" alt="解决办法: 修改注册表" loading="lazy"><figcaption>图 5：解决办法: 修改注册表</figcaption></figure>

## 解决: 修改注册表 {#解决-修改注册表}

按照以下步骤执行：

1. **在 E 盘新建目标文件夹 `E:\Saved Games`，用于存放 `保存的游戏`。**

2. **按 `Win + R` 打开运行窗口，输入 `regedit` 打开注册表编辑器。**

<figure id="fig-open-reg" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig6.png" alt="打开注册表" loading="lazy"><figcaption>图 6：打开注册表</figcaption></figure>

3. **定位并修改路径**  
   导航至以下路径：  
   `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders`  
   （注意：是 **User Shell Folders**，不是 Shell Folders）  
   
   找到数据值为 `E:\` 的条目，将其改为 `E:\Saved Games`。  
   （务必先建好文件夹，再改注册表）

<figure id="fig-modify-reg" style="max-width:40rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig7.png" alt="修改注册表" loading="lazy"><figcaption>图 7：修改注册表</figcaption></figure>

4. **重启电脑，验证结果**  
   重启后按 `Win + R` 输入 `shell:SavedGames`，若能跳转到 `E:\Saved Games`，则恢复成功。

<figure id="fig-test-reg" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig11.png" alt="验证注册表修改成功" loading="lazy"><figcaption>图 8：验证注册表修改成功</figcaption></figure>

<figure id="fig-jump-saved-games" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig12.png" alt="成功跳转 Saved Games" loading="lazy"><figcaption>图 9：成功跳转 Saved Games</figcaption></figure>

**此时功能已恢复，但文件夹仍是默认图标，中文名称 `保存的游戏` 也未显示（见 [图 1](#fig-sysfolders)）。以下步骤用于恢复其外观。**

### 恢复图标 {#恢复图标}

我首先尝试手动更改文件夹图标。

<figure id="fig-search-fodler-icon" style="max-width:40rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig13.png" alt="直接搜索图标" loading="lazy"><figcaption>图 10：直接搜索图标</figcaption></figure>

找到[一篇文章](https://www.digitalcitizen.life/where-find-most-windows-10s-native-icons/#How%20Are%20Windows%20Icons%20stored?)，介绍了 Windows 系统图标的存储位置。

<figure id="fig-win-icon-loc" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig14.png" alt="文章: Win图标存储位置" loading="lazy"><figcaption>图 11：文章: Win图标存储位置</figcaption></figure>

通过 `属性 > 自定义 > 更改图标` 发现，当前图标来自 `SHELL32.dll`，但其中并没有 `保存的游戏` 对应的图标，由此推断，系统还有其他存放图标的 DLL 文件。

<figure id="fig-current-icon-loc"><div class="fig2">

<figure style="max-width:85%"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig15-1.png" alt="属性 &gt; 自定义 &gt; 更改图标" loading="lazy"><figcaption>属性 &gt; 自定义 &gt; 更改图标</figcaption></figure>

<figure style="max-width:85%"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig15-2.png" alt="当前图标位置" loading="lazy"><figcaption>当前图标位置</figcaption></figure>

</div>
<figcaption>图 12：当前图标文件 - SHELL32.dll</figcaption></figure>

参照[文章](https://www.digitalcitizen.life/where-find-most-windows-10s-native-icons/#How%20Are%20Windows%20Icons%20stored?)列出的多个 DLL 逐一排查后，最终在 `imageres.dll` 中找到了 `保存的游戏` 的图标，以及 `桌面`、`视频` 等图标。

<figure id="fig-icon-dll" style="max-width:20rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig-icon-dll.png" alt="其他包含图标的系统文件" loading="lazy"><figcaption>图 13：其他包含图标的系统文件</figcaption></figure>

<figure id="fig-imageres" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig17.png" alt="找到图标 - imageres.dll" loading="lazy"><figcaption>图 14：找到图标 - imageres.dll</figcaption></figure>

将图标指向正确的资源后，图标恢复正常。但文件夹的显示名称仍未还原为 `保存的游戏`。

<figure id="fig-icon-recovered" style="max-width:10rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig18.png" alt="成功恢复图标" loading="lazy"><figcaption>图 15：成功恢复图标</figcaption></figure>

### 恢复文件名 {#恢复文件名}

搜索"如何让文件名与显示名不同"，找到了如下方案：

<figure id="fig-search-results"><div class="fig2">

<figure style="max-width:60%"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig19-1.png" alt="搜索结果" loading="lazy"><figcaption>搜索结果</figcaption></figure>

<figure style="max-width:60%"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig19-2.png" alt="搜索结果: 具体内容" loading="lazy"><figcaption>搜索结果: 具体内容</figcaption></figure>

</div>
<figcaption>图 16：搜索结果 - 让文件名和显示名不一样</figcaption></figure>

**操作步骤：**

1. **勾选"显示隐藏的项目"**，点击 **选项**。
2. **点击"查看"** 标签页。
3. **取消勾选"隐藏受保护的操作系统文件"**，点击 **是**。

<figure id="fig-show-hidden" style="max-width:45rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig20.png" alt="显示隐藏的项目" loading="lazy"><figcaption>图 17：显示隐藏的项目</figcaption></figure>

<figure id="fig-show-hidden-sysfiles" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig21.png" alt="取消隐藏受保护的操作系统文件" loading="lazy"><figcaption>图 18：取消隐藏受保护的操作系统文件</figcaption></figure>

<figure id="fig-confirm" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig22.png" alt="确定显示" loading="lazy"><figcaption>图 19：确定显示</figcaption></figure>

此时 `Saved Games` 文件夹内出现 `desktop.ini` 文件。

<figure id="fig-desktop-ini" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig23.png" alt="desktop.ini 文件" loading="lazy"><figcaption>图 20：desktop.ini 文件</figcaption></figure>

用记事本打开，可见其中 `IconResource` 条目已指向 `imageres.dll`，正是上一步恢复的图标。

<figure id="fig-desktop-ini-content" style="max-width:22rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig24.png" alt="desktop.ini 文件具体内容" loading="lazy"><figcaption>图 21：desktop.ini 文件具体内容</figcaption></figure>

按照教程，在 `desktop.ini` 文件中新增如下内容（[图 22](#fig-modify-display-name)）：

```ini
LocalizedResourceName=保存的游戏
```
 
但保存后文件名出现乱码（[图 23](#fig-display-name-encode-error)）：英文能正常显示，中文却变成乱码，说明文件编码格式不对。

<figure id="fig-modify-display-name" style="max-width:22rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig25.png" alt="修改文件显示名" loading="lazy"><figcaption>图 22：修改文件显示名</figcaption></figure>

<figure id="fig-display-name-encode-error" style="max-width:10rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig26.png" alt="显示名变成乱码" loading="lazy"><figcaption>图 23：显示名变成乱码</figcaption></figure>

#### 方法1：修改编码方式^[2026年06月16日 新增内容] {#方法1}

记事本右下角显示当前编码为 `UTF-8`，而经查证，`desktop.ini` 的编码应为 `UTF-16 LE`。

<figure id="fig-default-encoding" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260617121023832.png" alt="记事本默认编码" loading="lazy"><figcaption>图 24：记事本默认编码</figcaption></figure>

为避免中文乱码，在填好中文名称后，点击 `文件 > 另存为`。

<figure id="fig-save-as" style="max-width:30rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260617134348580.png" alt="另存为" loading="lazy"><figcaption>图 25：另存为</figcaption></figure>

将 `保存类型` 设为 `所有文件(*.*)`，`编码` 设为 `UTF-16 LE`，保存并替换原文件。

<figure id="fig-modify-encoding" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260617134443109.png" alt="修改编码" loading="lazy"><figcaption>图 26：修改编码</figcaption></figure>

稍等片刻，文件名称即恢复。

<figure id="fig-rebirth-0" style="max-width:12rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615235720052.png" alt="保存的游戏 复活" loading="lazy"><figcaption>图 27：<code>保存的游戏</code> 复活</figcaption></figure>

#### 方法2：填写资源索引 {#方法2-填写资源索引}

除了修改编码，还可以引用资源索引。

查看未受影响的 `视频` 文件夹的 `desktop.ini`，发现其显示名称并非直接写入中文字符串，而是引用 `shell32.dll` 中的资源索引（格式为 `@%SystemRoot%\system32\shell32.dll,-XXXXX`）。

<figure id="fig-name-info-source" style="max-width:22rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig27.png" alt="&quot;视频&quot;显示名信息来源" loading="lazy"><figcaption>图 28："视频"显示名信息来源</figcaption></figure>

于是我着手搜索 `shell32.dll` 中的名称资源编号。

<figure id="fig-search-name-resource" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig28.png" alt="搜索 shell.32 名称资源" loading="lazy"><figcaption>图 29：搜索 <code>shell.32</code> 名称资源</figcaption></figure>

但搜索结果只涉及图标资源，没有名称编号。

<figure id="fig-search-result-icon-resource" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig29.png" alt="搜索结果: 对图标资源的讨论" loading="lazy"><figcaption>图 30：搜索结果: 对图标资源的讨论</figcaption></figure>

转而向 AI 求助：

<figure id="fig-ask-ai" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615212707012.png" alt="求助AI" loading="lazy"><figcaption>图 31：求助AI</figcaption></figure>

但 ChatGPT 给出的编号是虚构的。

<figure id="fig-fake-answer" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615212844148.png" alt="虚构答案" loading="lazy"><figcaption>图 32：虚构答案</figcaption></figure>

> 注：-21810 对应的是"链接"，并非"保存的游戏"。

我又追问如何查看 `shell32.dll` 的内容，ChatGPT 推荐使用 Visual Studio。

<figure id="fig-ask-visual-studio" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615213053253.png" alt="询问如何查看 shell32.dll 内容" loading="lazy"><figcaption>图 33：询问如何查看 <code>shell32.dll</code> 内容</figcaption></figure>

编程零基础的我，手滑下载成了 Visual Studio **Code**。正是这一误打误撞，让我首次接触到 IDE。后来课上老师发现我用 VSCode 而非 Jupyter 写作业，追问缘由，我便掏出了这篇文章 <i class="bi bi-emoji-wink" style="color:var(--pf-primary)"></i>。

<figure id="fig-vscode-and-visual-studio" style="max-width:15rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615215305385.png" alt="VSCode 和 Visual Studio" loading="lazy"><figcaption>图 34：VSCode 和 Visual Studio</figcaption></figure>

按 ChatGPT 指示，在 Visual Studio 中新建解决方案，加载 `C:\Windows\System32\shell32.dll` 查看资源目录。

<figure id="fig-ai-suggest" style="max-width:40rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615215723081.png" alt="AI 指示" loading="lazy"><figcaption>图 35：AI 指示</figcaption></figure>

<figure id="fig-vs-interface" style="max-width:45rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615215843231.png" alt="Visual Studio 界面" loading="lazy"><figcaption>图 36：Visual Studio 界面</figcaption></figure>

然而 Visual Studio 只能显示资源目录结构，无法直接确认条目编号；加之 `shell32.dll` 内容庞大，逐条查找并不现实。

最后我只好直接对照另一台未修改过的电脑上的 `desktop.ini`。正确编号原来是 `-21814`，与之前试过的 `-21810` 仅差 4，再多试几次或许就碰对了。

在 `保存的游戏` 文件夹的 `desktop.ini` 文件中新增如下内容：

```ini
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,-21814
```

<figure id="fig-after-change" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615220143319.png" alt="对照别人电脑更改后" loading="lazy"><figcaption>图 37：对照别人电脑更改后</figcaption></figure>

除 `保存的游戏` 外，其他系统文件夹的显示名称资源编号可在 [表 1](#tbl-shellfolder-resource) 中查询。

**"保存的游戏" —— 堂堂复活！**

<figure id="fig-rebirth" style="max-width:12rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615235720052.png" alt="保存的游戏 复活" loading="lazy"><figcaption>图 38：<code>保存的游戏</code> 复活</figcaption></figure>

至此，图标与显示名称均已恢复默认。

<figure id="fig-default-icon" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260616000059488.png" alt="默认图标恢复" loading="lazy"><figcaption>图 39：默认图标恢复</figcaption></figure>

**教训：迁移系统文件夹时，只修改路径中的盘符，不要将根目录直接设为目标路径。**

<figure id="fig-move-system-folder" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260616000208909.png" alt="移动系统文件：只修改盘符" loading="lazy"><figcaption>图 40：移动系统文件：只修改盘符</figcaption></figure>

## 附录：系统文件夹对应资源 {#附录-系统文件夹对应资源 .unnumbered}

将下表 ([表 1](#tbl-shellfolder-resource)) 中的名称资源编号和图片资源编号填入以下代码中：

```ini
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,<显示名称资源编号>
IconResource=%SystemRoot%\system32\imageres.dll,<图标资源编号>
```

以 `图片` 文件夹为例：

```ini {title="Pictures\\desktop.ini"}
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,-21779
IconResource=%SystemRoot%\system32\imageres.dll,-113
```

> 注：`联系人` 和 `3D对象` 的显示名称资源并来自其他 DLL 文件 (见 [脚注](#脚注))。

<p class="tblcap" id="tbl-shellfolder-resource">表 1：系统文件夹对应资源编号表</p>

| 文件夹 | 显示名称资源编号^[除特殊标记外，其余名称资源均来自: `@%SystemRoot%\system32\shell32.dll,<编号>`] | 图标资源编号^[图标资源均来自 `%SystemRoot%\system32\imageres.dll,<编号>`] |
| :----: | :------: | :------: |
| 桌面 | -21769 | -183 |
| 文档 | -21770 | -112 |
| 图片 | -21779 | -113 |
| 音乐 | -21790 | -108 |
| 视频 | -21791 | -189 |
| 下载 | -21798 | -184 |
| 搜索 | -9031 | -18 |
| 链接 | -21810 | -185 |
| 收藏夹 | -21796 | -115 |
| 保存的游戏 | -21814 | -177 |
| 联系人 | wab32res.dll, -10100^[`联系人` 的名称资源来自: `@%CommonProgramFiles%\system\wab32res.dll,-10100`] | -181 |
| 3D对象 | windows.<wbr>storage.dll, -21825^[`3D对象` 的名称资源来自: `@%SystemRoot%\system32\windows.storage.dll,-21825`] | -198 |

[>> 查看更多 desktop.ini 原始内容](https://superuser.com/a/1172777)
