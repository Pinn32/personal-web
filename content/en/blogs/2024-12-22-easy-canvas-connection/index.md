---
title: Fixing Easy Canvas Connection Problems
date: '2024-12-22'
description: How to fix Easy Canvas failing to connect to a Windows PC over Wi-Fi
  or a USB cable.
tags:
- Windows
- Software
- Tips
cover: https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713135350905.png
aliases:
- /blogs/easy-canvas-connection/
---

## Connect Through Wi-Fi {#connect-through-wi-fi}

### AMDS & Bonjour Services {#amds-bonjour-services}

1. Press Win + R to open the Run dialog, type `services.msc`, and click OK to open the Services window.

<figure style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713141049044.png" alt="Open services.msc" loading="lazy"><figcaption>Open services.msc</figcaption></figure>

2. Check that the Apple Mobile Device Service (AMDS), Bonjour, and EL Display Hub Service Application services are present, and confirm each one is Running with its startup type set to Automatic.

<div class="fig2">

<figure style="max-width:70%"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713130516392.png" alt="Check the Bonjour service" loading="lazy"><figcaption>Check the Bonjour service</figcaption></figure>

<figure style="max-width:90%"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713130818769.png" alt="Check the AMDS service" loading="lazy"><figcaption>Check the AMDS service</figcaption></figure>

</div>

<figure style="max-width:25rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713131327750.png" alt="Check the EL Display Hub service" loading="lazy"><figcaption>Check the EL Display Hub service</figcaption></figure>

3. If a service is present but not running, right-click it and open Properties.

<figure style="max-width:20rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713141143533.png" alt="Open Properties" loading="lazy"><figcaption>Open Properties</figcaption></figure>

4. Set Startup type to Automatic and click OK.

<figure style="max-width:30rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713141545692.png" alt="Change the startup type" loading="lazy"><figcaption>Change the startup type</figcaption></figure>

5. Right-click the service again and choose Restart. (Do the same for AMDS.)

<figure style="max-width:20rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713141739672.png" alt="Restart the service" loading="lazy"><figcaption>Restart the service</figcaption></figure>

### Reinstall iTunes {#reinstall-itunes}

If AMDS and Bonjour services are missing, reinstall iTunes.

1. Press Win + S to open search, search for iTunes, and check whether it's already installed.

<figure style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713131640926.png" alt="Check for iTunes" loading="lazy"><figcaption>Check for iTunes</figcaption></figure>

2. If iTunes is installed but the AMDS or Bonjour services are missing, uninstall it and reinstall. Open Control Panel and choose Uninstall a program.

<figure style="max-width:30rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713141931566.png" alt="Uninstall a program" loading="lazy"><figcaption>Uninstall a program</figcaption></figure>

3. Right-click to uninstall both Bonjour and iTunes.

<div class="fig2">

<figure style="max-width:90%"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713142026540.png" alt="Uninstall Bonjour" loading="lazy"><figcaption>Uninstall Bonjour</figcaption></figure>

<figure style="max-width:80%"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713142827075.png" alt="Uninstall iTunes" loading="lazy"><figcaption>Uninstall iTunes</figcaption></figure>

</div>

4. If you can't find iTunes in the uninstall list, press Win to open the Start menu, find iTunes, and right-click to uninstall it.

<figure style="max-width:20rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713142217287.png" alt="Uninstall iTunes from the Start menu" loading="lazy"><figcaption>Uninstall iTunes from the Start menu</figcaption></figure>

5. Reinstall iTunes. Don't install it from the Microsoft Store; instead, open the [official site](https://www.apple.com/itunes/), scroll down to "Looking for other versions?", choose Windows, download iTunes64Setup.exe, and install it manually.

<figure style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713142515831.png" alt="Looking for other versions" loading="lazy"><figcaption>Looking for other versions</figcaption></figure>

<figure style="max-width:35rem"><img src="https://raw.githubusercontent.com/Pinn32/img/main/img/pic-go/20260713142938059.png" alt="Download iTunes for Windows" loading="lazy"><figcaption>Download iTunes for Windows</figcaption></figure>

6. After installing, reopen the Services window and check the AMDS and Bonjour services.

## Connect Through Cable {#connect-through-cable}

A cable connection usually fails because the AMDS (Apple Mobile Device Service) and Bonjour services are missing or disabled. They're meant to install automatically along with iTunes, but if you've ever uninstalled iTunes and reinstalled it from the Microsoft Store, they may be gone. When that happens, uninstall iTunes and reinstall it from another source.
