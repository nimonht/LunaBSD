---
title: Get help
nav_order: 9
permalink: /help/
---

# Get help

1. **Look it up.** [Troubleshooting](../troubleshooting/) has the common
   problems: the USB stick, the installer, starting the computer, a desktop
   that does not start, hardware, games, disk space.
2. **Search the [open issues](https://github.com/nimonht/LunaBSD/issues)**:
   someone may have reported it already.
3. **Report it**: [new issue](https://github.com/nimonht/LunaBSD/issues/new/choose).
   Say what you did and what happened, and attach a report (below).

## The report to attach

**From the live USB stick.** Every start saves a report on the stick
itself: the folder `LUNALOGS` on its small EFI partition (FAT, named
*EFISYS*), one file per start. MAC addresses, serial numbers and Wi-Fi
network names are removed; passwords are never written. Shut down from the
menu (the last report is written then). Computers usually hide an EFI
partition; on Linux, `sh tests/stick-logs.sh` from
[lunabsd-iso](https://github.com/nimonht/lunabsd-iso) copies the reports and
shows the newest. Attach that file.

**From an installed system**, in a terminal:

```sh
freebsd-setup --report
tail -n 100 /var/log/freebsd-setup.log
```

For a desktop problem, also run this inside the desktop and attach the file
it writes (addresses and serial numbers removed):

```sh
sh /usr/local/share/freebsd-setup/tests/desktop-probe.sh
```
