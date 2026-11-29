---
title: Download
nav_order: 2
permalink: /download/
---

# Download

LunaBSD 0.1 "Crescent" is a preview. The ISO (about 1.9 GB) is published on
the [release page of lunabsd-iso](https://github.com/nimonht/lunabsd-iso/releases):
take `lunabsd-…-amd64.iso` and its `.sha256` file from the newest release.
{: .fs-5 .fw-300 }

[Go to the releases](https://github.com/nimonht/lunabsd-iso/releases){: .btn .btn-primary }

<p class="luna-note">If no release is listed yet, the first one is still being tested.
Until then you can <a href="https://github.com/nimonht/lunabsd-iso/blob/main/docs/BUILDING.md">build the ISO yourself</a>,
or install FreeBSD and add LunaBSD's desktop with
<a href="../guide/#without-the-iso-stock-freebsd-plus-one-command">one command</a>.</p>

## 1. Check the download

The `.sha256` file catches a broken download. In the folder with both files:

| System | Command |
|---|---|
| Linux, FreeBSD | `sha256sum -c lunabsd-*.iso.sha256` |
| macOS | `shasum -a 256 -c lunabsd-*.iso.sha256` |
| Windows (PowerShell) | `Get-FileHash lunabsd-*.iso`, then compare with the number in the `.sha256` file |

Every released ISO also carries a signed build attestation: it shows the ISO
was built by LunaBSD's own public workflow, from public code, and nothing
changed it since. With GitHub's command-line tool:
`gh attestation verify lunabsd-*.iso -R nimonht/lunabsd-iso`.

## 2. Write it to a USB stick

A stick of 4 GB or more; everything on it is erased. The
[guide](../guide/#3-write-the-usb-stick) shows how, on Windows (a USB image writer in DD
mode, or a USB image writer), macOS and Linux.

## 3. Start the computer from it

Choose the stick in your computer's boot menu; with Secure Boot on, you
confirm LunaBSD's key once on a blue screen. Then try the desktop or install:
[guide, step 4](../guide/#4-start-from-the-stick).

## What you need

A 64-bit PC with 8 GB of memory (4 GB at least: the live system runs from
memory), a real graphics card (Intel, AMD Radeon, or NVIDIA GTX 750 and
newer), 40 GB of free disk space, and an internet connection while
installing. The [full list](../guide/#what-you-need), and
[which hardware works](../hardware/).
