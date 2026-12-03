---
title: Recovering Misplaced Windows Shell Folders
date: '2024-04-22'
description: Recovering Windows shell folders such as Documents, Videos, and Pictures
  after they were accidentally moved to the root of a drive.
tags:
- Windows
- Tips
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615210515071.png
aliases:
- /blogs/recover-shellfolder/
---

<style>
figcaption {
   text-align: center;
}
</style>

## Preface {#preface}

This was the first extended troubleshooting write-up I kept in Notion, and it marked the start of my habit of documenting how I solve problems, both to share and to reference later.

The write-up prompted me to adopt Notion much more often as a regular tool. Investigating this particular problem also introduced me to VSCode, my first encounter with an IDE, and it is where my interest in programming began.

The [Takeaways](#takeaways) section presents the summary of the problem and the shortest path to a fix. The remainder of the article documents how I diagnosed the problem and worked through it.

## Takeaways {#takeaways}

### The Problem {#the-problem}

A Windows 10 shell folder (e.g., `Desktop`, `Documents`, `Pictures` ) was accidentally moved to the root of a drive (e.g., `D:\`, `E:\`). How can it be recovered?

### The Fix {#the-fix}

1. **Create the target folder** (e.g., `E:\Users\UserName\Videos\`).
2. **Edit the registry.**
   - Press `Win + R` and type `regedit`.
   - Go to `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders`.
   - Find the entry whose value is the drive root (e.g., `E:\`).
   - Change it to the path of the folder you just created (e.g., `E:\Users\UserName\Videos\`).
   - Save and restart the computer.
3. **Show hidden system files.**
   - Open the target folder.
   - Go to `File > Options > View`.
   - Check `⏺ Show hidden files, folders, and drives`.
   - Uncheck `◻ Hide protected operating system files`.
4. **Restore icon & display name.**
   - Find `desktop.ini` in the target folder, open it in Notepad.
   - Set the `IconResource` and `LocalizedResourceName` entries to the right resource index (listed in [Table 1](#tbl-shellfolder-resource)).

```ini {title="desktop.ini"}
[.ShellClassInfo]
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,<NameResource index>
IconResource=%SystemRoot%\system32\imageres.dll,<IconResource index>
<OtherEntries...>
```

> Once finished, remember to re-hide the system files revealed in step 3.

## The Problem: Moving a Shell Folder by Mistake {#the-problem-moving-a-shell-folder-by-mistake}

While cleaning up my C drive one day, I noticed that a batch of shell folders under `C:\Users\<username>` had not yet been moved to the E drive, so I decided to relocate them all at once.

<figure id="fig-sysfolders" style="max-width:12rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618163644834.png" alt="System Folders" loading="lazy"><figcaption>Figure 1: System Folders</figcaption></figure>

Taking the *Saved Games* file as an example, I opened its `Properties` , and clicked `Location` tab. Then I changed its path from `C:\Users\Lenovo\Saved Games` to `E:\`, and clicked `Move`.

<figure id="fig-relocate-folder" style="max-width:24rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618164612644.png" alt="Changing the Folder Location" loading="lazy"><figcaption>Figure 2: Changing the Folder Location</figcaption></figure>

However, the Saved Games folder suddenly vanished. At that point I realized I had set the root of the E drive itself as the destination. I thus began searching for a fix, but the results were not what I expected — people are talking about games rather than Windows shell folders.

I then tried other shell folders as search terms: *Videos* (too common a word, yielding noisy results), *3D Objects* (a distinctive name, but obscure), *Desktop* (a special case whose fixes might not generalize), etc.

After a few attempts, I settled on a solution: editing the registry.

<figure id="fig-sol-modify-reg" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619150258176.png" alt="The Fix: Editing the Registry" loading="lazy"><figcaption>Figure 3: The Fix: Editing the Registry</figcaption></figure>

## The Fix: Editing the Registry {#the-fix-editing-the-registry}

The steps are as follows:

1. **Create the target folder `E:\Saved Games\` to hold the Saved Games folder where you want to move.**

2. **Press `Win + R` to open the Run dialog, type `regedit`, and open the Registry Editor.**

<figure id="fig-open-reg" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618165301964.png" alt="Opening the Registry Editor" loading="lazy"><figcaption>Figure 4: Opening the Registry Editor</figcaption></figure>

3. **Locate and change the path.**  
   Go to:  
   `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders`
   
   Find the entry whose value is `E:\` and change it to `E:\Saved Games`.  
   (Be sure to create the folder before editing the registry.)

<figure id="fig-modify-reg" style="max-width:40rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig7.png" alt="Editing the Registry" loading="lazy"><figcaption>Figure 5: Editing the Registry</figcaption></figure>

4. **Restart and verify.**  
   After restarting your computer, press `Win + R` and type `shell:SavedGames`. If it opens `E:\Saved Games`, the recovery succeeded.

<figure id="fig-test-reg" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig11.png" alt="Verifying the Registry Change" loading="lazy"><figcaption>Figure 6: Verifying the Registry Change</figcaption></figure>

<figure id="fig-jump-saved-games" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig12.png" alt="Jumping to Saved Games" loading="lazy"><figcaption>Figure 7: Jumping to Saved Games</figcaption></figure>

**At this point the folder works again, but it still shows the default folder icon.**

### Restoring the Icon {#restoring-the-icon}

[An article](https://www.digitalcitizen.life/where-find-most-windows-10s-native-icons/#How%20Are%20Windows%20Icons%20stored?) was found explaining where Windows stores its system icons.

<figure id="fig-win-icon-loc" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig14.png" alt="Article: Where Windows Stores Icons" loading="lazy"><figcaption>Figure 8: Article: Where Windows Stores Icons</figcaption></figure>

Through `Properties > Customize > Change Icon`, I found that the current icon source was `SHELL32.dll` . However, the *Saved Games* icon was not included there, suggesting that shell folder icons are stored across multiple DLL files.

<figure id="fig-current-icon-loc"><div class="fig2">

<figure style="max-width:90%"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618175423568.png" alt="Properties &gt; Customize &gt; Change Icon" loading="lazy"><figcaption>Properties &gt; Customize &gt; Change Icon</figcaption></figure>

<figure style="max-width:90%"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig15-2.png" alt="Current Icon Location" loading="lazy"><figcaption>Current Icon Location</figcaption></figure>

</div>
<figcaption>Figure 9: Current icon file: SHELL32.dll</figcaption></figure>

I went through the DLL files listed in [the article](https://www.digitalcitizen.life/where-find-most-windows-10s-native-icons/#How%20Are%20Windows%20Icons%20stored?) and eventually found the *Saved Games* icon in `imageres.dll`, along with the icons for *Desktop*, *Videos*, and others.

<figure id="fig-icon-dll" style="max-width:20rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig-icon-dll.png" alt="Other System Files Containing Icons" loading="lazy"><figcaption>Figure 10: Other System Files Containing Icons</figcaption></figure>

<figure id="fig-imageres" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig17.png" alt="Icon found in imageres.dll" loading="lazy"><figcaption>Figure 11: Icon found in imageres.dll</figcaption></figure>

Once the icon was linked to the correct resource, it's icon was restored. 

<figure id="fig-icon-recovered" style="max-width:10rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig18.png" alt="Icon Restored" loading="lazy"><figcaption>Figure 12: Icon Restored</figcaption></figure>

On an English-language system, this completes the recovery. On other systems, the folder's localized display name may still need to be restored. For example, on Simplified Chinese systems, the folder should display `保存的游戏` while keeping the actual folder name `Saved Games`.

### Restoring a Localized Display Name {#localized-name}

Searching for how to make a folder's display name differ from its actual folder name, I found the following solution:

<figure id="fig-search-results" style="max-width:30rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619151015705.png" alt="Search Results" loading="lazy"><figcaption>Figure 13: Search Results</figcaption></figure>

**Steps:**

1. Open the target folder in **File Explorer**.
2. Click the **View** tab on the toolbar of the File Explorer window.
3. Check the **Hidden items** box, then click **Options**.
4. Click the **View** tab.
5. **Uncheck "Hide protected operating system files"**, then click **Yes** and **OK** to confirm change.

<figure id="fig-show-hidden" style="max-width:45rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618160908267.png" alt="Show Hidden Items" loading="lazy"><figcaption>Figure 14: Show Hidden Items</figcaption></figure>

<figure id="fig-show-hidden-sysfiles" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618161338780.png" alt="Unhide Protected Operating System Files" loading="lazy"><figcaption>Figure 15: Unhide Protected Operating System Files</figcaption></figure>

A `desktop.ini` file now appears inside the `Saved Games` folder.

<figure id="fig-desktop-ini" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig23.png" alt="The desktop.ini File" loading="lazy"><figcaption>Figure 16: The desktop.ini File</figcaption></figure>

**Step 6: Open it in Notepad.**  
We can see the `IconResource` entry is pointing to `imageres.dll`, which is the icon we restored previously.

<figure id="fig-desktop-ini-content" style="max-width:22rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618162811351.png" alt="Content of desktop.ini" loading="lazy"><figcaption>Figure 17: Content of desktop.ini</figcaption></figure>

Following the guide, I added the following line to `desktop.ini` ([Figure 18](#fig-modify-display-name)):

```ini
LocalizedResourceName=保存的游戏
```

<figure id="fig-modify-display-name" style="max-width:22rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig25.png" alt="Editing the Display Name" loading="lazy"><figcaption>Figure 18: Editing the Display Name</figcaption></figure>

After saving, however, the name appeared as garbled text ([Figure 19](#fig-display-name-encode-error)). English displayed correctly while the Chinese characters turned into mojibake, indicating that the file encoding was wrong.

<figure id="fig-display-name-encode-error" style="max-width:10rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig26.png" alt="Display Name Turned into Mojibake" loading="lazy"><figcaption>Figure 19: Display Name Turned into Mojibake</figcaption></figure>

#### Method 1: Change the File Encoding^[Added June 16, 2026] {#method-1}

The bottom-right corner of Notepad showed the current encoding as `UTF-8`, but `desktop.ini` should be saved as `UTF-16 LE`.

<figure id="fig-default-encoding" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260617121023832.png" alt="Notepad&#x27;s Default Encoding Method" loading="lazy"><figcaption>Figure 20: Notepad's Default Encoding Method</figcaption></figure>

To avoid garbling the Chinese name, enter it and then click `File > Save As`.

<figure id="fig-save-as" style="max-width:30rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618194335092.png" alt="Save As" loading="lazy"><figcaption>Figure 21: Save As</figcaption></figure>

Set `Save as type` to `All Files (*.*)` and `Encoding` to `UTF-16 LE`, then save and overwrite the original file.

<figure id="fig-modify-encoding" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618194954213.png" alt="Changing the Encoding Method" loading="lazy"><figcaption>Figure 22: Changing the Encoding Method</figcaption></figure>

A moment later, the display name was restored.

<figure id="fig-rebirth-0" style="max-width:12rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260618195203026.png" alt="Saved Games Restored" loading="lazy"><figcaption>Figure 23: Saved Games Restored</figcaption></figure>

#### Method 2: Reference a Resource Index {#method-2-reference-a-resource-index}

Instead of changing the encoding, you can also reference a resource index. The index points to a localized string inside `shell32.dll` file, which resolves to the display name according to your Windows display language.

For example, [Figure 24](#fig-name-info-source) shows the `LocalizedResourceName` entry in the original `desktop.ini` file of the *Videos* folder is pointing to the resource in `shell32.dll` with the index `-21791`.

<figure id="fig-name-info-source" style="max-width:22rem"><img src="https://raw.githubusercontent.com/Pinn32/img/refs/heads/main/blogs/fix-misplaced-sysfolders/fig27.png" alt="Where the Videos Display Name Comes From" loading="lazy"><figcaption>Figure 24: Where the Videos Display Name Comes From</figcaption></figure>

I thus started to looking for name resource indices inside `shell32.dll` , but the results covered mainly icon resources instead of name resources.

Then, I turned to AI for help, but ChatGPT gave me fabricated answers <i class="bi bi-emoji-frown" style="color:var(--pf-primary)"></i>.

When I asked how to inspect the contents of `shell32.dll`, ChatGPT recommended **Visual Studio**.

<figure id="fig-ask-visual-studio" style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619001643834.png" alt="Asking How to Inspect shell32.dll" loading="lazy"><figcaption>Figure 25: Asking How to Inspect shell32.dll</figcaption></figure>

With no programming background, I mistakenly downloaded Visual Studio **Code** instead. It became my first encounter with an IDE. Later, when my professor noticed I was doing assignments in VSCode rather than Jupyter and asked why, I just pulled up this article <i class="bi bi-emoji-wink" style="color:var(--pf-primary)"></i>.

<figure id="fig-vscode-and-visual-studio" style="max-width:15rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615215305385.png" alt="VSCode and Visual Studio" loading="lazy"><figcaption>Figure 26: VSCode and Visual Studio</figcaption></figure>

Following ChatGPT's instructions, I created a new solution in Visual Studio and loaded `C:\Windows\System32\shell32.dll` to view its resource directory.

<figure id="fig-ai-suggest" style="max-width:40rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619221622134.png" alt="AI&#x27;s Instructions" loading="lazy"><figcaption>Figure 27: AI's Instructions</figcaption></figure>

<figure id="fig-vs-interface" style="max-width:45rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260615215843231.png" alt="Interface of Visual Studio" loading="lazy"><figcaption>Figure 28: Interface of Visual Studio</figcaption></figure>

Visual Studio showed only the structure of the resource directory, not the actual entry indices. Since `shell32.dll` is very large, checking every entry by hand was not realistic.

In the end, I compared the `desktop.ini` file with one from another computer that hadn't be modified. The correct resource index turned out to be `-21814` — just four numbers away from the `-21810` I had tried earlier. I might have found it with a few more guesses <i class="bi bi-emoji-grin" style="color:var(--pf-primary)"></i>.

I added the following line to the `desktop.ini` in the *Saved Games* folder:

```ini
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,-21814
```

<figure id="fig-after-change" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619222135645.png" alt="After the Change" loading="lazy"><figcaption>Figure 29: After the Change</figcaption></figure>

> More resource indices of display names and icons for common shell folders are listed in [Table 1](#tbl-shellfolder-resource).

**Saved Games shell folder is finally fully restored!**

<figure id="fig-rebirth" style="max-width:12rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619224046895.png" alt="Saved Games Restored" loading="lazy"><figcaption>Figure 30: Saved Games Restored</figcaption></figure>

So far, both the icon and the display name were restored to their defaults.

<figure id="fig-default-icon" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619224305642.png" alt="Default Icon Restored" loading="lazy"><figcaption>Figure 31: Default Icon Restored</figcaption></figure>

**Lesson Learned: When moving a shell folder, change only the drive letter in the path. Do not set the bare root directory as the destination.**

<figure id="fig-move-system-folder" style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260619224636448.png" alt="Moving a Shell Folder: Change Only the Drive Letter" loading="lazy"><figcaption>Figure 32: Moving a Shell Folder: Change Only the Drive Letter</figcaption></figure>

## Appendix: Resource Indices for Shell Folders {#appendix-resource-indices-for-shell-folders .unnumbered}

Use the **icon** resource index to restore a folder's icon (needed on every system):

```ini
IconResource=%SystemRoot%\system32\imageres.dll,<IconResource index>
```

If your Windows display language gives the folder a localized name (see [Restoring a Localized Display Name](#localized-name)), also set the **name** resource index. It points to a localized string in `shell32.dll`, so the same number resolves to whatever your system language is:

```ini
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,<NameResource index>
```

For example, for the *Pictures* folder:

```ini {title="Pictures\\desktop.ini"}
LocalizedResourceName=@%SystemRoot%\system32\shell32.dll,-21779
IconResource=%SystemRoot%\system32\imageres.dll,-113
```

> Note: the display-name resources for *Contacts* and *3D Objects* come from other DLL files, not `shell32.dll` (see [Footnotes](#footnotes)).

<p class="tblcap" id="tbl-shellfolder-resource">Table 1: Resource Indices for Shell Folders</p>

| Folder | Name Resource Indices^[Unless marked otherwise, name resources come from `@%SystemRoot%\system32\shell32.dll,<index>`.] | Icon Resource Indices^[Icon resources come from `%SystemRoot%\system32\imageres.dll,<index>`.] |
| :----: | :------: | :------: |
| 桌面 (Desktop) | -21769 | -183 |
| 文档 (Documents) | -21770 | -112 |
| 图片 (Pictures) | -21779 | -113 |
| 音乐 (Music) | -21790 | -108 |
| 视频 (Videos) | -21791 | -189 |
| 下载 (Downloads) | -21798 | -184 |
| 搜索 (Searches) | -9031 | -18 |
| 链接 (Links) | -21810 | -185 |
| 收藏夹 (Favorites) | -21796 | -115 |
| 保存的游戏 (Saved Games) | -21814 | -177 |
| 联系人 (Contacts) | wab32res.dll, -10100^[The *Contacts* name resource comes from `@%CommonProgramFiles%\system\wab32res.dll,-10100`.] | -181 |
| 3D对象 (3D Objects) | windows.<wbr>storage.dll, -21825^[The *3D Objects* name resource comes from `@%SystemRoot%\system32\windows.storage.dll,-21825`.] | -198 |

[>> View More Original desktop.ini Contents](https://superuser.com/a/1172777)
