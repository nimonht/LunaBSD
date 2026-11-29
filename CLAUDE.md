# LunaBSD: the front page (website and issue tracker)

This repository is LunaBSD's website (https://nimonht.github.io/LunaBSD/,
`site/`) and the issue tracker for all of LunaBSD. The code is in
lunabsd-setup, -installer, -iso, -branding and -caelestia (checkouts next to
this one); the project's rules are in lunabsd-setup's CLAUDE.md. Until
2026-11 all of LunaBSD was here: tag `monorepo-final`.

- The user guide and documentation pages (guide, hardware, dual-boot,
  secure-boot, troubleshooting, roadmap) are NOT written here:
  `tools/import-docs.py` brings them in from lunabsd-setup's README.md and
  docs/ at every build (gitignored). Change them there. Pages written here:
  home, download, FAQ, help, developers.
- Every claim must be true and say where it was tested (virtual machine,
  which real hardware); the FAQ repeats facts from lunabsd-setup's docs, so
  keep the two in step.
- Look: lunabsd-branding's docs/BRANDING.md (parchment, ink, IBM Plex; the
  signal colour only for what is dangerous). Theme: Just the Docs
  (remote_theme), colours in `site/_sass/color_schemes/luna.scss`.
- `bootstrap.sh` forwards the old one-liner to lunabsd-setup's bootstrap;
  `docs/DUAL-BOOT.md` is a pointer for an old link. Keep both.

Build and check locally (the image GitHub Pages builds with):

```sh
python3 tools/import-docs.py ../lunabsd-setup ../lunabsd-branding site
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/github/workspace" -w /github/workspace \
  -e INPUT_SOURCE=./site -e INPUT_DESTINATION=./_site -e INPUT_FUTURE=false \
  -e INPUT_VERBOSE=false -e INPUT_BUILD_REVISION=local -e GITHUB_WORKSPACE=/github/workspace \
  -e PAGES_REPO_NWO=nimonht/LunaBSD ghcr.io/actions/jekyll-build-pages:v1.0.13
```

The site lives under /LunaBSD/ (baseurl): serve a folder that has `_site`
as its `LunaBSD` subfolder.
