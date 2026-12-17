# Contributing to AmbiBack

Thank you for helping! Contributions of every size are welcome: bug reports, tests on real hardware, translations, documentation, code and PCB improvements.

## Where things live

| Repository | What it is |
|---|---|
| [ambiback-firmware](https://github.com/ambiback/ambiback-firmware) | ESP32 firmware (Arduino, C++) |
| [ambiback-ui](https://github.com/ambiback/ambiback-ui) | Web UI (React, Vite) |
| [ambiback-web-flasher](https://github.com/ambiback/ambiback-web-flasher) | Install the firmware from the browser |
| [ambiback-manager](https://github.com/ambiback/ambiback-manager) | Android app (Kotlin) |
| [ambiback-pc](https://github.com/ambiback/ambiback-pc) | Windows client (C#) |
| [ambiback-flasher](https://github.com/ambiback/ambiback-flasher) | Windows build and flash tool (C#) |
| [ambiback-hardware](https://github.com/ambiback/ambiback-hardware) | KiCad and Gerber files of the controller PCB |

Each repository has its own README with build and test steps.

## Good ways to start

- **Test on your hardware.** Much of the code moved to this organization in November 2026 and not every board has been tested since. A short report ("works on board X with version Y") helps a lot. Each open test has its own issue:
  - Boards: [Atom Lite as LED controller](https://github.com/ambiback/ambiback-firmware/issues/33), [camera build with Timer Camera X and Atom Lite](https://github.com/ambiback/ambiback-firmware/issues/32), [Unit CamS3-5MP](https://github.com/ambiback/ambiback-firmware/issues/34), [any other board](https://github.com/ambiback/ambiback-firmware/issues/30)
  - Lights for AmbiBack PC: [overview](https://github.com/ambiback/ambiback-pc/issues/58) with one issue each for Nanoleaf, LIFX, OpenRGB, Govee, other DDP receivers and AmbiBack devices
  - Web Flasher: [device status, Wi-Fi setup and crash report with a real board](https://github.com/ambiback/ambiback-web-flasher/issues/16)
  - PCB: [LED controller v0r1](https://github.com/ambiback/ambiback-hardware/issues/1)
- Look for issues labelled [`good first issue`](https://github.com/search?q=org%3Aambiback+label%3A%22good+first+issue%22+state%3Aopen&type=issues) or [`help wanted`](https://github.com/search?q=org%3Aambiback+label%3A%22help+wanted%22+state%3Aopen&type=issues).
- Improve the English or German texts of the apps and the documentation.

## Pull requests

1. For larger changes, open an issue or a discussion first, so we can agree on the approach.
2. Fork the repository and create a branch for your change.
3. Keep a pull request to one topic. Describe what you changed and how you tested it, and say whether it was tested on real hardware.
4. Use commit messages in the conventional style, e.g. `fix(camera): ...` or `feat(ui): ...`.
5. CI must pass. In the firmware, CI builds all boards; a change for one board must not break the others.

By contributing you agree that your contribution is published under the license of the repository (GPL v3 for the software, CC BY-NC-SA 4.0 for the hardware).

## Deutsch

Beiträge auf Deutsch sind willkommen, in Issues, Discussions und Pull Requests. Am meisten hilft im Moment ein Test auf echter Hardware: welches Board, welche Version, was funktioniert und was nicht. Für jeden offenen Test gibt es ein Issue: Boards in [#30](https://github.com/ambiback/ambiback-firmware/issues/30), [#32](https://github.com/ambiback/ambiback-firmware/issues/32), [#33](https://github.com/ambiback/ambiback-firmware/issues/33) und [#34](https://github.com/ambiback/ambiback-firmware/issues/34), Lampen für AmbiBack PC in der [Übersicht](https://github.com/ambiback/ambiback-pc/issues/58), der Web Flasher in [#16](https://github.com/ambiback/ambiback-web-flasher/issues/16), die Platine in [diesem Issue](https://github.com/ambiback/ambiback-hardware/issues/1).
