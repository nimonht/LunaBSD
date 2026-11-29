---
title: For developers
nav_order: 11
permalink: /developers/
---

# For developers

LunaBSD is a few repositories, each owning one part of a single tree that
every LunaBSD system keeps at `/usr/local/share/freebsd-setup`:

| Repository | What |
|---|---|
| [lunabsd-setup](https://github.com/nimonht/lunabsd-setup) | the setup that turns FreeBSD into a desktop, the text installer, hardware detection, the system files, the user guide and docs |
| [lunabsd-installer](https://github.com/nimonht/lunabsd-installer) | the graphical installer (PyQt6 and QML) and its Wi-Fi helper |
| [lunabsd-iso](https://github.com/nimonht/lunabsd-iso) | the live ISO: build, live session, tests in virtual machines, releases |
| [lunabsd-branding](https://github.com/nimonht/lunabsd-branding) | the artwork, all drawn by one script |
| [lunabsd-caelestia](https://github.com/nimonht/lunabsd-caelestia) | the Caelestia shell built for FreeBSD |
| [LunaBSD](https://github.com/nimonht/LunaBSD) | this website and the issue tracker |

Clone the ones you need side by side; `sh lunabsd-setup/tools/compose.sh DIR`
puts the tree together (parts not cloned come from GitHub).

- **Rules and layout**: `CLAUDE.md` in lunabsd-setup (POSIX `sh`, two
  targets, never overwrite the user's files, decide from the hardware at run
  time) and in each repository.
- **Building the ISO** (on FreeBSD, or on Linux through a FreeBSD virtual
  machine) and testing it: [lunabsd-iso: docs/BUILDING.md](https://github.com/nimonht/lunabsd-iso/blob/main/docs/BUILDING.md).
- **Where the project is going**: [Roadmap](../roadmap/).

This website is in [LunaBSD/site](https://github.com/nimonht/LunaBSD/tree/main/site).
The user guide and the documentation pages come from lunabsd-setup's
`README.md` and `docs/` at every build, so they are written once, next to the
code they describe: change them there.
