#!/usr/bin/env bash
# Write the upstream pins for the pkgver in PKGBUILD into PKGBUILD, read from
# Strata's source at the release tag:
#
#   _harness_commit                  app/desktop/harness-pin.json
#   _pbs_release, _python_version,   tools/packaging/package_terminal.py
#   _pbs_sha256                      (PBS_RELEASE, PYTHON_VERSION, PYTHON_PINS)
#   _node_version, _node_sha256      app/desktop/scripts/fetch-node.sh
#
# then the checksums of the two git sources, which upstream doesn't publish:
#
#   _src_sha256, _harness_sha256     makepkg -g (a git archive of the pinned
#                                    tag and commit; clones them if needed)
#
# Needs curl, jq and makepkg.
set -euo pipefail

cd "$(dirname "$0")"
for cmd in curl jq makepkg; do
    command -v "$cmd" >/dev/null || { echo "update-pins: $cmd is required" >&2; exit 1; }
done

pkgver=$(awk -F= '/^pkgver=/ { print $2 }' PKGBUILD)
repo=Niko1221/Strata
tag="v${pkgver}"

echo "==> Reading the pins of Strata ${tag}"

upstream() { curl -fsSL "https://raw.githubusercontent.com/${repo}/${tag}/$1"; }

# the harness pin: upstream's stage-harness.mjs refuses to stage any other
# commit. Strata's own patches on top of it ("Strata Harness") are in that
# file too, and stage-harness.mjs applies them itself during build()
harness_pin=$(upstream app/desktop/harness-pin.json)
harness_component=$(jq -r '.component // empty' <<<"$harness_pin")
harness_commit=$(jq -r '.commit // empty' <<<"$harness_pin")
# the PKGBUILD's harness source is deepseek-harness: a different component
# needs a PKGBUILD change, so stop instead of building the wrong source
if [ "$harness_component" != deepseek-harness ]; then
    echo "update-pins: harness-pin.json names component '${harness_component}', not deepseek-harness" >&2
    exit 1
fi
[[ $harness_commit =~ ^[0-9a-f]{40}$ ]] || { echo "update-pins: harness-pin.json commit '${harness_commit}' is not a full commit ID" >&2; exit 1; }

package_terminal=$(upstream tools/packaging/package_terminal.py)
pbs_release=$(sed -n 's/^PBS_RELEASE = "\([0-9]*\)"$/\1/p' <<<"$package_terminal")
python_version=$(sed -n 's/^PYTHON_VERSION = "\([0-9.]*\)"$/\1/p' <<<"$package_terminal")
# the sha256 line inside the "linux-x86_64": { ... } entry of PYTHON_PINS
pbs_sha256=$(sed -n '/^ *"linux-x86_64": {/,/^ *},/ s/^ *"sha256": "\([0-9a-f]\{64\}\)",$/\1/p' <<<"$package_terminal")

fetch_node=$(upstream app/desktop/scripts/fetch-node.sh)
node_version=$(sed -n 's/^NODE_VERSION="\${STRATA_NODE_VERSION:-\([0-9.]*\)}"$/\1/p' <<<"$fetch_node")
node_sha256=$(sed -n 's/^ *linux-x64) *echo "\([0-9a-f]\{64\}\)".*/\1/p' <<<"$fetch_node")

# write _<name>=<value> into PKGBUILD, printing what changed
set_pin() {
    local var=$1 value=$2 old
    [ -n "$value" ] || { echo "update-pins: could not read ${var}" >&2; exit 1; }
    old=$(awk -F= -v k="_${var}" '$1 == k { print $2 }' PKGBUILD)
    [ -n "$old" ] || { echo "update-pins: _${var}= not found in PKGBUILD" >&2; exit 1; }
    if [ "$old" = "$value" ]; then
        printf '  %-16s %s\n' "_${var}" "$value"
    else
        printf '  %-16s %s -> %s\n' "_${var}" "$old" "$value"
        sed -i "s|^_${var}=.*|_${var}=${value}|" PKGBUILD
    fi
}

for var in harness_commit pbs_release python_version pbs_sha256 node_version node_sha256; do
    set_pin "$var" "${!var}"
done

# makepkg -g hashes every source in source order; the git sources are the
# first two, and are hashed at the tag and commit written above
echo "==> Hashing the git sources"
mapfile -t sums < <(makepkg -g 2>/dev/null | grep -o '[0-9a-f]\{64\}')
[ "${#sums[@]}" -ge 2 ] || { echo "update-pins: makepkg -g gave no checksums" >&2; exit 1; }
set_pin src_sha256 "${sums[0]}"
set_pin harness_sha256 "${sums[1]}"
