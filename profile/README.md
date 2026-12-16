<p align="center">
  <img src="images/banner.svg" alt="AmbiBack: open-source ambient backlighting for TVs and monitors" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ambiback/ambiback-firmware/releases/latest"><img alt="Firmware" src="https://img.shields.io/github/v/release/ambiback/ambiback-firmware?label=firmware&style=flat-square&color=ff8a3d"></a>
  <a href="https://github.com/ambiback/ambiback-manager/releases/latest"><img alt="Android app" src="https://img.shields.io/github/v/release/ambiback/ambiback-manager?label=android%20app&style=flat-square&color=c2307a"></a>
  <a href="https://github.com/ambiback/ambiback-pc/releases/latest"><img alt="Windows client" src="https://img.shields.io/github/v/release/ambiback/ambiback-pc?label=windows%20client&style=flat-square&color=3b2a8f"></a>
  <a href="https://github.com/ambiback/ambiback-flasher/releases/latest"><img alt="USB flasher" src="https://img.shields.io/github/v/release/ambiback/ambiback-flasher?label=usb%20flasher&style=flat-square&color=0e5b8c"></a>
  <img alt="License GPL v3" src="https://img.shields.io/badge/license-GPL%20v3-555?style=flat-square">
</p>

<p align="center">
  <a href="https://www.ambiback.de/"><b>Website</b></a> ·
  <a href="https://ambiback.github.io/ambiback-web-flasher/"><b>Web Flasher</b></a> ·
  <a href="https://ambiback.github.io/ambiback-ui/"><b>Web UI</b></a> ·
  <a href="https://github.com/ambiback/.github/discussions"><b>Discussions</b></a> ·
  <a href="#deutsch"><b>Deutsch</b></a>
</p>

**AmbiBack** lets the light behind your TV or monitor follow the picture. An ESP32 drives the LED strip and gets its colors from a camera that films the screen, from a PC that captures the desktop, or over the network. It can also pass the colors on to Philips Hue and other lights.

> [!NOTE]
> AmbiBack devices have not been on sale for around five years. This is a DIY and open-source project, with no product support. The code moved to this organization in November 2026. Each repository says what has been tested on real hardware since then.

## How it works

<table>
  <tr>
    <th width="33%">1 · Install</th>
    <th width="33%">2 · Set up</th>
    <th width="33%">3 · Light</th>
  </tr>
  <tr>
    <td valign="top">Connect an ESP32 board by USB and install the firmware from the <a href="https://ambiback.github.io/ambiback-web-flasher/">Web Flasher</a> in Chrome or Edge, including the Wi-Fi setup.</td>
    <td valign="top">Open the <a href="https://ambiback.github.io/ambiback-ui/">Web UI</a> or the <a href="https://github.com/ambiback/ambiback-manager">Android app</a>: LED count, TV corners, brightness, scenes.</td>
    <td valign="top">The camera films the TV, or <a href="https://github.com/ambiback/ambiback-pc">AmbiBack PC</a> sends the screen colors. Philips Hue lights can join in.</td>
  </tr>
</table>

## Boards

The firmware builds for 14 ESP32 boards, among them:

<p align="center">
  <img src="images/boards.png" alt="M5Stack Timer Camera X, M5Stack Unit CamS3 5MP, M5Stack Atom Lite, AmbiBack LED V1 and AmbiBack Bridge" width="100%">
</p>

## Projects

### Web UI · [ambiback-ui](https://github.com/ambiback/ambiback-ui)

The control page for every AmbiBack device, for phone and desktop, in English and German. Colors, scenes, brightness, the LEDs around the TV and the camera corners. Runs [on GitHub Pages](https://ambiback.github.io/ambiback-ui/) and talks to the device in your network.

<p align="center">
  <img src="images/ui-light.png" alt="Web UI: light page with modes, colors and scenes" width="49%">
  <img src="images/ui-tv.png" alt="Web UI: LEDs around the TV and the corners in the camera picture" width="49%">
</p>

### Firmware · [ambiback-firmware](https://github.com/ambiback/ambiback-firmware)

ESP32 firmware for the LED strip, the camera, DreamScreen, Philips Hue and network clients. Modes: camera, video from the network, ambient scenes, relay to other devices. Finds the TV corners by itself by lighting one side of the LEDs at a time.

### Install firmware · [ambiback-web-flasher](https://github.com/ambiback/ambiback-web-flasher) and [ambiback-flasher](https://github.com/ambiback/ambiback-flasher)

The **Web Flasher** installs the firmware over USB right in the browser, with a serial monitor and a crash decoder. The **USB Flasher** for Windows also builds the firmware from source.

<p align="center">
  <img src="images/web-flasher.png" alt="AmbiBack Web Flasher in the browser" width="49%">
  <img src="images/usb-flasher.png" alt="AmbiBack USB Flasher for Windows, choosing the device by picture" width="49%">
</p>

### Android app · [ambiback-manager](https://github.com/ambiback/ambiback-manager)

Finds AmbiBack devices in the network, sets them up over Wi-Fi or USB and controls them. The APK is in the [releases](https://github.com/ambiback/ambiback-manager/releases/latest).

<p align="center">
  <img src="images/phones.png" alt="AmbiBack Manager on Android and the Web UI on a phone" width="80%">
</p>

### Windows client · [ambiback-pc](https://github.com/ambiback/ambiback-pc)

Captures the Windows desktop and sends the colors to AmbiBack devices, Philips Hue (Entertainment), WLED, Govee, OpenRGB, Nanoleaf and LIFX. Setup and portable ZIP in the [releases](https://github.com/ambiback/ambiback-pc/releases/latest).

<p align="center">
  <img src="images/pc.png" alt="AmbiBack PC: two monitors, a device list with AmbiBack and Hue lights" width="49%">
  <img src="images/pc-device.png" alt="AmbiBack PC: quick control of an AmbiBack device" width="49%">
</p>

### Hardware · [ambiback-hardware](https://github.com/ambiback/ambiback-hardware)

<img src="images/pcb.png" alt="AmbiBack LED Control v0r1 PCB for the M5Stack Atom Lite" width="220" align="right">

The v0r1 LED controller PCB for the M5Stack Atom Lite was designed by [Andreas "Andy" Hofmann](https://github.com/ezcGman). KiCad project, Gerber files and renderings are licensed under CC BY-NC-SA 4.0. It is a prototype: review the design before you order boards, and note that the board uses G33 for the LED data.

<br clear="right">

## All repositories

| Repository | What it is | State |
| --- | --- | --- |
| [ambiback-firmware](https://github.com/ambiback/ambiback-firmware) | ESP32 firmware | All 14 device types compile with Arduino ESP32 core 3.3.7. Tested on real hardware: operating modes and colour test (0.5.238), Philips Hue and online update; on an M5Stack Timer Camera X the firmware list (0.5.239), automatic corner detection in a dark room (0.5.240) and relaying to a Bridge (0.5.243). Unit CamS3 not confirmed yet |
| [ambiback-ui](https://github.com/ambiback/ambiback-ui) | React web interface | [Live on GitHub Pages](https://ambiback.github.io/ambiback-ui/), tested on real hardware |
| [ambiback-web-flasher](https://github.com/ambiback/ambiback-web-flasher) | USB flasher in the browser | [Live](https://ambiback.github.io/ambiback-web-flasher/), flashing tested on real boards |
| [ambiback-flasher](https://github.com/ambiback/ambiback-flasher) | Windows tool to build and flash | [Release](https://github.com/ambiback/ambiback-flasher/releases/latest) with installer, version 1.1.2 tested with real hardware |
| [ambiback-manager](https://github.com/ambiback/ambiback-manager) | Android app | [Release](https://github.com/ambiback/ambiback-manager/releases/latest), tested on a phone with real AmbiBack hardware |
| [ambiback-pc](https://github.com/ambiback/ambiback-pc) | Windows client | [Release](https://github.com/ambiback/ambiback-pc/releases/latest), Hue and WLED tested with real devices, testers wanted for the other lights |
| [ambiback-hardware](https://github.com/ambiback/ambiback-hardware) | LED controller PCB | Prototype, not tested with the current firmware |
| [ambiback-tv-legacy](https://github.com/ambiback/ambiback-tv-legacy) | Former Android TV app | Archived, not rebuilt |

## History

AmbiBack began in 2019/2020 as an independent development. DreamScreen had previously been distributed and supported in Germany, until that came to an abrupt end in late 2019. This led to the idea of a camera-based system, which was built from 2020 to 2021. Oliver Kohlgraf of Tele-Kohlgraf provided major support and contributed ideas. The entire implementation is by Andre Lorbach.

The AmbiBack Bridge was sold for a short time as an interim solution for DreamScreen owners. The camera and PC versions remained prototypes.

## License

The software projects are licensed under the GNU GPL v3. The PCB data in ambiback-hardware is licensed under CC BY-NC-SA 4.0. Third-party code keeps its own license, as noted in each repository.

Philips Hue, DreamScreen, WLED, Govee, OpenRGB, Nanoleaf, LIFX and M5Stack are trademarks of their respective owners. This project is not affiliated with them.

---

## Deutsch

**AmbiBack** lässt das Licht hinter Fernseher oder Monitor dem Bild folgen. Ein ESP32 steuert den LED-Streifen und bekommt die Farben von einer Kamera, die den Bildschirm filmt, von einem PC, der den Desktop erfasst, oder über das Netzwerk. Die Farben kann es auch an Philips Hue und andere Lampen weitergeben.

> [!NOTE]
> AmbiBack-Geräte werden seit rund fünf Jahren nicht mehr verkauft. AmbiBack ist heute ein DIY- und Open-Source-Projekt ohne Produktsupport. Der Code ist im November 2026 in diese Organisation umgezogen. Jedes Repository sagt, was seitdem mit echter Hardware getestet wurde.

### So funktioniert es

1. **Installieren:** ESP32-Board per USB anschließen und die Firmware mit dem [Web Flasher](https://ambiback.github.io/ambiback-web-flasher/) in Chrome oder Edge installieren, samt WLAN-Einrichtung.
2. **Einrichten:** In der [Weboberfläche](https://ambiback.github.io/ambiback-ui/) oder der [Android-App](https://github.com/ambiback/ambiback-manager) LED-Anzahl, Fernseher-Ecken, Helligkeit und Szenen einstellen.
3. **Leuchten:** Die Kamera filmt den Fernseher, oder [AmbiBack PC](https://github.com/ambiback/ambiback-pc) sendet die Bildschirmfarben. Philips-Hue-Lampen können mitleuchten.

Die Firmware baut für 14 ESP32-Boards. Bilder der Boards und Programme stehen oben im englischen Teil.

### Repositories

| Repository | Was es ist | Stand |
| --- | --- | --- |
| [ambiback-firmware](https://github.com/ambiback/ambiback-firmware) | ESP32-Firmware für LEDs, Kamera, DreamScreen, Hue und Netzwerk-Clients | Alle 14 Gerätetypen bauen mit dem Arduino-ESP32-Core 3.3.7. Auf echter Hardware getestet: Betriebsarten und Farbtest (0.5.238), Philips Hue und Online-Update; auf einer M5Stack Timer Camera X die Firmware-Liste (0.5.239), die automatische Eckenerkennung im dunklen Raum (0.5.240) und die Weiterleitung an eine Bridge (0.5.243). Unit CamS3 noch nicht bestätigt |
| [ambiback-ui](https://github.com/ambiback/ambiback-ui) | Weboberfläche für Handy und Desktop | [Auf GitHub Pages](https://ambiback.github.io/ambiback-ui/), auf echter Hardware getestet |
| [ambiback-web-flasher](https://github.com/ambiback/ambiback-web-flasher) | USB-Flasher im Browser mit seriellem Monitor und Absturz-Decoder | [Online](https://ambiback.github.io/ambiback-web-flasher/), Flashen auf echten Boards getestet |
| [ambiback-flasher](https://github.com/ambiback/ambiback-flasher) | Windows-Tool zum Bauen und Flashen der Firmware | [Release](https://github.com/ambiback/ambiback-flasher/releases/latest) mit Installer, Version 1.1.2 mit echter Hardware getestet |
| [ambiback-manager](https://github.com/ambiback/ambiback-manager) | Android-App zum Finden, Einrichten und Steuern | [Release](https://github.com/ambiback/ambiback-manager/releases/latest), auf einem Handy mit echter AmbiBack-Hardware getestet |
| [ambiback-pc](https://github.com/ambiback/ambiback-pc) | Windows-Client für AmbiBack, Hue, WLED, Govee, OpenRGB, Nanoleaf und LIFX | [Release](https://github.com/ambiback/ambiback-pc/releases/latest), Hue und WLED mit echten Geräten getestet, Tester für die übrigen Lampen gesucht |
| [ambiback-hardware](https://github.com/ambiback/ambiback-hardware) | Platine für den LED-Controller | Prototyp, nicht mit der aktuellen Firmware getestet |
| [ambiback-tv-legacy](https://github.com/ambiback/ambiback-tv-legacy) | Frühere Android-TV-App | Archiviert, nicht neu gebaut |

### Hardware

Die Platine v0r1 für den LED-Controller mit M5Stack Atom Lite stammt von [Andreas „Andy“ Hofmann](https://github.com/ezcGman). KiCad-Projekt, Gerber-Dateien und Renderings stehen unter CC BY-NC-SA 4.0. Sie ist ein Prototyp: Prüfe den Entwurf, bevor du Platinen bestellst, und beachte, dass die Platine G33 für die LED-Daten nutzt.

### Geschichte

AmbiBack begann 2019/2020 als eigene Entwicklung. Zuvor wurde DreamScreen in Deutschland vertrieben und betreut, bis das Ende 2019 abrupt endete. Daraus entstand die Idee eines kamerabetriebenen Systems, das von 2020 bis 2021 umgesetzt wurde. Oliver Kohlgraf von Tele-Kohlgraf hat das Projekt maßgeblich unterstützt und war an den Ideen beteiligt. Die gesamte Umsetzung stammt von Andre Lorbach.

Die AmbiBack Bridge wurde kurze Zeit als Zwischenlösung für DreamScreen-Besitzer verkauft. Die Kamera- und die PC-Version blieben Prototypen.

### Lizenz

Die Softwareprojekte stehen unter der GNU GPL v3. Die Platinendaten in ambiback-hardware stehen unter CC BY-NC-SA 4.0. Drittcode behält seine eigene Lizenz, siehe die einzelnen Repositories.

Philips Hue, DreamScreen, WLED, Govee, OpenRGB, Nanoleaf, LIFX und M5Stack sind Marken ihrer jeweiligen Inhaber. Dieses Projekt steht in keiner Verbindung zu ihnen.
