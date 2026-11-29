<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nimonht/lunabsd-branding/main/lunabsd-lockup-reverse.svg">
    <img src="https://raw.githubusercontent.com/nimonht/lunabsd-branding/main/lunabsd-lockup.svg" width="420" alt="LunaBSD">
  </picture>
</p>

<p align="center"><b>FreeBSD, ready for your desktop.</b></p>

<p align="center">
  <a href="https://nimonht.github.io/LunaBSD/">Website</a> ·
  <a href="https://nimonht.github.io/LunaBSD/download/">Download</a> ·
  <a href="https://nimonht.github.io/LunaBSD/guide/">User guide</a> ·
  <a href="https://nimonht.github.io/LunaBSD/faq/">FAQ</a> ·
  <a href="https://github.com/nimonht/LunaBSD/issues/new/choose">Report a problem</a>
</p>

LunaBSD is a desktop distribution of FreeBSD 15: a live USB stick that starts
KDE Plasma so you can try it, a graphical installer, and a desktop that is set
up for your hardware when it arrives. Underneath it is stock FreeBSD:
FreeBSD's kernel, base system, package repositories and security updates,
with no patches of its own.

> **0.1 "Crescent" is a preview.** It has run in virtual machines and on one
> real laptop so far (an ASUS with Intel graphics, where the live KDE Plasma
> desktop starts). Expect rough edges, and please
> [report what happens](https://github.com/nimonht/LunaBSD/issues/new/choose)
> on your computer.

## Get it

1. Download the ISO from the [releases of lunabsd-iso](https://github.com/nimonht/lunabsd-iso/releases)
   and check it ([how](https://nimonht.github.io/LunaBSD/download/)).
2. Write it to a USB stick of 4 GB or more, start the computer from it, and
   try the desktop or install: [user guide](https://nimonht.github.io/LunaBSD/guide/#install).

Is it right for you? FreeBSD supports less hardware and runs less software
than Linux or Windows: [the comparison](https://nimonht.github.io/LunaBSD/guide/#is-lunabsd-right-for-you).

Already on FreeBSD 15? One command adds LunaBSD's desktop:
[without the ISO](https://nimonht.github.io/LunaBSD/guide/#without-the-iso-stock-freebsd-plus-one-command).

## This repository

LunaBSD's front page: the [website](https://nimonht.github.io/LunaBSD/)
(`site/`, published by `.github/workflows/pages.yml`) and the
[issue tracker](https://github.com/nimonht/LunaBSD/issues) for all of LunaBSD.
The code lives in:

| Repository | What |
|---|---|
| [lunabsd-setup](https://github.com/nimonht/lunabsd-setup) | the setup that turns FreeBSD into a desktop, the text installer, hardware detection, the system files, the user guide and docs |
| [lunabsd-installer](https://github.com/nimonht/lunabsd-installer) | the graphical installer and its Wi-Fi helper |
| [lunabsd-iso](https://github.com/nimonht/lunabsd-iso) | the live ISO, its tests and the releases |
| [lunabsd-branding](https://github.com/nimonht/lunabsd-branding) | the artwork |
| [lunabsd-caelestia](https://github.com/nimonht/lunabsd-caelestia) | the Caelestia shell built for FreeBSD |

The website's user guide and documentation pages come from lunabsd-setup's
`README.md` and `docs/` at every build (`tools/import-docs.py`), so they are
written once, next to the code they describe. Until 2026-11 all of LunaBSD
was in this repository; that code is tagged
[`monorepo-final`](https://github.com/nimonht/LunaBSD/tree/monorepo-final).
`bootstrap.sh` here still works: it runs lunabsd-setup's.

To work on the website: `python3 tools/import-docs.py ../lunabsd-setup ../lunabsd-branding site`,
then build `site/` with Jekyll (the GitHub Pages build, as the workflow does).

## License

BSD 2-Clause ([LICENSE](LICENSE)). The IBM Plex fonts in `site/assets/fonts`
are under the SIL Open Font License 1.1. LunaBSD is an independent project,
not affiliated with or endorsed by The FreeBSD Foundation; FreeBSD is a
registered trademark of The FreeBSD Foundation.
