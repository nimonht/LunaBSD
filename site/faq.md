---
title: FAQ
nav_order: 8
permalink: /faq/
---

# Questions and answers

### Is LunaBSD a Linux distribution?

No. It is FreeBSD 15 underneath, unchanged: FreeBSD's kernel, base system,
package repositories and security updates. LunaBSD adds the live USB stick,
the installer, the setup that turns FreeBSD into a desktop, and small
services for things desktops expect from Linux.

### Why not install FreeBSD directly?

You can, and you get a text console. LunaBSD does the desktop part for you:
graphics and Wi-Fi drivers, KDE Plasma or Hyprland, sound, printing, the
Wi-Fi country, snapshots, Secure Boot. Already on FreeBSD 15?
[One command](../guide/#without-the-iso-stock-freebsd-plus-one-command)
adds it.

### Will it run on my computer?

Start the live USB stick: the installer checks your hardware first and says
what works, and nothing is written to your disk before its last
confirmation. Graphics decides most: Intel, AMD Radeon and NVIDIA GTX 750 or
newer. Details: [Hardware](../hardware/) and the
[comparison with Linux and Windows](../guide/#is-lunabsd-right-for-you).

### Do I have to turn Secure Boot off?

No. The stick and the installed system each ask you once, on a blue screen,
to trust their key. [How it works](../secure-boot/).

### Can I keep Windows or Linux?

Yes: the installer can install next to them, and you choose the system at
every start. [Dual boot](../dual-boot/).

### My Wi-Fi network is missing

Which Wi-Fi channels may be used depends on the country. The live stick
reads it from the access points around you; not all of them say. On the
installer's network page, type your country's two-letter code (for example
`DE`, `VN`, `US`) next to *Wi-Fi country* and choose *Use*. An installed
system takes the country from its time zone. Wi-Fi cards that work:
[Hardware](../hardware/#other-parts).

### How do I update?

`sysup` in a terminal: it keeps a boot environment of the system before the
update, so a bad update is undone by choosing it in the boot menu.
[Everyday use](../guide/#everyday-use).

### Can I run Steam, Discord, Flatpak apps?

Steam runs through a compatibility layer: many games work, games with
anti-cheat do not. Discord, Spotify, Netflix and Zoom work in the browser.
Flatpak, Snap and AppImage do not exist on FreeBSD.

### Does hibernate work?

No: FreeBSD cannot hibernate on PCs. Sleep (suspend to memory) works on many
laptops, not all.

### Something does not work. What now?

[Troubleshooting](../troubleshooting/) covers the common problems.
Otherwise, [tell us](../help/): every start of the live USB stick saves a
report on the stick itself, which says most of what is needed.

### Who makes LunaBSD?

An independent project, not affiliated with or endorsed by The FreeBSD
Foundation. The code is on [GitHub](https://github.com/nimonht/LunaBSD),
under the BSD 2-Clause license.
