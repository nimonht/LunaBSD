---
title: Home
nav_order: 1
permalink: /
description: FreeBSD, ready for your desktop. A desktop distribution of FreeBSD 15 with KDE Plasma, a live USB stick and a graphical installer.
---

<div class="luna-hero">
  <img src="{{ '/assets/brand/lunabsd-lockup.svg' | relative_url }}" alt="LunaBSD" width="420" height="120">
  <p class="luna-tagline">FreeBSD, ready for your desktop.</p>
</div>

LunaBSD is a desktop distribution of FreeBSD 15: a live USB stick that starts
KDE Plasma so you can try it, a graphical installer, and a desktop that is
set up for your hardware when it arrives.
{: .fs-5 .fw-300 }

[Download](download/){: .btn .btn-primary .mr-2 } [Read the guide](guide/){: .btn .mr-2 } [Is it right for me?](guide/#is-lunabsd-right-for-you){: .btn }

<p class="luna-note">LunaBSD 0.1 "Crescent" is a preview. It has run in virtual machines and on one
real laptop so far (an ASUS with Intel graphics: the live KDE Plasma desktop
starts there). Expect rough edges, and please <a href="help/">report what happens</a> on your computer.</p>

## What you get

- **Try before installing.** The USB stick starts a complete KDE Plasma
  desktop with Firefox. A *Welcome* window offers *Try* or *Install*.
- **An installer for non-experts.** Language and keyboard, Wi-Fi, a check of
  what works on your computer, whole disk or next to Windows or Linux,
  optional encryption, your account, desktop and apps, one summary, one
  click. Nothing is written before that click.
- **Drivers picked automatically**: Intel, AMD and NVIDIA graphics, firmware
  for graphics and Wi-Fi, CPU microcode, touchpads, hotkeys and power saving.
  Wi-Fi uses the channels of the country you are in.
- **KDE Plasma** (recommended), **Hyprland with the Caelestia shell**, or both.
- **ZFS with automatic snapshots and boot environments**: hourly and daily
  versions of your files, and every update can be undone with one restart.
- **Secure Boot can stay on**: you confirm LunaBSD's key once, on a blue
  screen ([how](secure-boot/)).
- Sound, printers and scanners, input methods for Vietnamese, Chinese,
  Japanese and Korean, a firewall; optional everyday apps, gaming (Steam,
  Wine and Proton) and developer tools.

Underneath it is stock FreeBSD: FreeBSD's kernel, base system, package
repositories and security updates, with no patches of LunaBSD's own.
FreeBSD supports less hardware and runs less software than Linux or Windows,
and no distribution can change that: the [comparison](guide/#is-lunabsd-right-for-you)
says what works and what does not.

## Pictures

<div class="luna-shots">
  <figure><img src="{{ '/assets/images/live-vm-installer.png' | relative_url }}" alt="The installer on the live USB stick" loading="lazy"><figcaption>The live USB stick in a virtual machine (no graphics driver there, so the installer runs alone)</figcaption></figure>
  <figure><img src="{{ '/assets/images/installer-disk.png' | relative_url }}" alt="Choosing where to install, next to Windows" loading="lazy"><figcaption>Installing next to Windows, with a size slider</figcaption></figure>
  <figure><img src="{{ '/assets/images/installer-desktop.png' | relative_url }}" alt="Choosing the desktop, apps and updates" loading="lazy"><figcaption>Desktop, apps and updates</figcaption></figure>
  <figure><img src="{{ '/assets/images/boot-menu.png' | relative_url }}" alt="The boot menu" loading="lazy"><figcaption>The boot menu</figcaption></figure>
  <figure><img src="{{ '/assets/brand/lunabsd-wallpaper-preview.jpg' | relative_url }}" alt="LunaBSD's wallpaper" loading="lazy"><figcaption>The wallpaper (a night version goes with dark mode)</figcaption></figure>
</div>
