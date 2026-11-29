#!/usr/bin/env python3
"""Bring LunaBSD's user guide and documentation into the website.

They are written once, in lunabsd-setup (README.md and docs/), next to the
code they describe. This copies them into the site as pages, with links that
work there (between the pages, to the code on GitHub), their images, and the
artwork from lunabsd-branding. The pages it writes are not kept in git.

    python3 tools/import-docs.py LUNABSD_SETUP LUNABSD_BRANDING SITE
"""
import os
import posixpath
import re
import shutil
import sys

SETUP_URL = "https://github.com/nimonht/lunabsd-setup"

# file in lunabsd-setup -> (page, title, place in the menu)
PAGES = {
    "README.md": ("guide", "User guide", 3),
    "docs/HARDWARE.md": ("hardware", "Hardware", 4),
    "docs/DUAL-BOOT.md": ("dual-boot", "Dual boot", 5),
    "docs/SECUREBOOT.md": ("secure-boot", "Secure Boot", 6),
    "docs/TROUBLESHOOTING.md": ("troubleshooting", "Troubleshooting", 7),
    "docs/DISTRO.md": ("roadmap", "Roadmap", 10),
}
IMAGES = "docs/images"
BRAND = ["lunabsd-lockup.svg", "lunabsd-lockup-reverse.svg", "lunabsd-logo.svg",
         "lunabsd-logo-small.svg", "lunabsd-wallpaper-preview.jpg"]

# [text](target) and src="target" / href="target"; fenced code is left alone
LINK = re.compile(r'(\]\()([^)\s]+)(\))|(\b(?:src|href|srcset)=")([^"]+)(")')
FENCE = re.compile(r"^(```|~~~)")


def site_link(target, here, setup):
    """Where a link in lunabsd-setup's file `here` points to on the website."""
    if re.match(r"^([a-z]+:|#|/)", target):
        return target
    path, _, frag = target.partition("#")
    frag = "#" + frag if frag else ""
    full = posixpath.normpath(posixpath.join(posixpath.dirname(here), path))
    if full in PAGES:
        return "../%s/%s" % (PAGES[full][0], frag)
    if full.startswith(IMAGES + "/"):
        return "../assets/images/" + posixpath.basename(full)
    if full.startswith("../"):
        return target
    kind = "tree" if os.path.isdir(os.path.join(setup, full)) else "blob"
    return "%s/%s/main/%s%s" % (SETUP_URL, kind, full, frag)


def convert(text, here, setup):
    out, in_code = [], False
    for line in text.splitlines(keepends=True):
        if FENCE.match(line.lstrip()):
            in_code = not in_code
        if not in_code:
            line = LINK.sub(lambda m: (m.group(1) or m.group(4)) + site_link(m.group(2) or m.group(5), here, setup)
                            + (m.group(3) or m.group(6)), line)
        out.append(line)
    return "".join(out)


def readme_body(text):
    """The README without its logo (the website shows its own)."""
    text = re.sub(r'\A<p align="center">.*?</p>\s*', "", text, flags=re.S)
    return re.sub(r"\A# LunaBSD\n", "# User guide\n", text)


def main(setup, branding, site):
    for src, (page, title, order) in PAGES.items():
        with open(os.path.join(setup, src), encoding="utf-8") as f:
            text = f.read()
        if src == "README.md":
            text = readme_body(text)
        body = convert(text, src, setup)
        with open(os.path.join(site, page + ".md"), "w", encoding="utf-8") as f:
            f.write("---\ntitle: %s\nnav_order: %d\npermalink: /%s/\n---\n\n" % (title, order, page))
            # {% raw %}: the docs show shell code with {{ }} and {% %} in it
            f.write("{% raw %}\n" + body.rstrip() + "\n{% endraw %}\n\n")
            f.write("<p class=\"fs-2\">This page is <a href=\"%s/blob/main/%s\">%s in lunabsd-setup</a>: "
                    "change it there.</p>\n" % (SETUP_URL, src, src))
    images = os.path.join(site, "assets", "images")
    shutil.rmtree(images, ignore_errors=True)
    shutil.copytree(os.path.join(setup, IMAGES), images)
    brand = os.path.join(site, "assets", "brand")
    os.makedirs(brand, exist_ok=True)
    for name in BRAND:
        shutil.copy2(os.path.join(branding, name), brand)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__.strip().splitlines()[-1].strip())
    main(*sys.argv[1:])
