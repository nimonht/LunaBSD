#!/bin/sh
# LunaBSD's code moved to nimonht/lunabsd-setup. This keeps the one-liner
# that pointed here working:
#   fetch -qo- https://raw.githubusercontent.com/nimonht/LunaBSD/main/bootstrap.sh | sh
# It runs lunabsd-setup's bootstrap.sh, with the same arguments and FBS_*
# settings (FBS_REF then names a branch, tag or commit of lunabsd-setup).
set -eu
[ "${FBS_REPO:-}" = nimonht/LunaBSD ] && unset FBS_REPO
url="https://raw.githubusercontent.com/nimonht/lunabsd-setup/${FBS_REF:-main}/bootstrap.sh"
tmp=$(mktemp "${TMPDIR:-/tmp}/lunabsd-bootstrap.XXXXXX")
trap 'rm -f "$tmp"' EXIT
if command -v fetch > /dev/null 2>&1; then
	fetch -qo "$tmp" "$url"
else
	curl -fsSL -o "$tmp" "$url"
fi
sh "$tmp" "$@"
