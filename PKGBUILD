# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: MIT
#
# This file is part of antigravity-usage-lxl and is licensed under
# the MIT License. See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=antigravity-usage-lxl
pkgver=0.4.1
pkgrel=1
pkgdesc='Show the five-hour and weekly Antigravity quota in the terminal'
arch=('any')
url='https://github.com/eserlxl/antigravity-usage-lxl'
license=('MIT')
validpgpkeys=('2B0541BF62E91D538C55739DF677BC1E3BD7246E')
depends=('nodejs' 'procps-ng' 'iproute2')
makedepends=('npm')
optdepends=('antigravity-cli: read the quota with agy while the IDE is closed')
source=("https://github.com/eserlxl/antigravity-usage-lxl/releases/download/v0.4.1/antigravity-usage-lxl-0.4.1.tar.gz" "https://github.com/eserlxl/antigravity-usage-lxl/releases/download/v0.4.1/antigravity-usage-lxl-0.4.1.tar.gz.sig")
b2sums=('0ad6317ced2b6a3551b5fa0c7b9109643397c189e275cdf3cc2f5a582a2306be7bc7742b0492080d1b5793164d9d0c88810c4323ace128fd82a34404d9670590'
        'SKIP')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    local workspace_count
    local -a workspace_root=()
    # npm returns the root name as a string and selected workspaces as a map.
    workspace_count=$(set -o pipefail && npm pkg get name --json | node -p 'const n = JSON.parse(require("fs").readFileSync(0, "utf8")); typeof n === "string" ? 0 : Object.keys(n).length') || return 1
    if (( workspace_count > 1 )); then
        workspace_root=(--include-workspace-root)
    fi
    npm ci "${workspace_root[@]}" || return 1
    npm run build --if-present "${workspace_root[@]}"
}

package() {
    [[ -n "${srcdir:-}" ]] || return 1
    cd "$srcdir/$pkgname-$pkgver" || return 1
    local project_root src_root
    IFS= read -r -d '' project_root < <(realpath -ez .) || return 1
    IFS= read -r -d '' src_root < <(realpath -ez -- "$srcdir") || return 1
    if [[ "$project_root" != "$src_root" && "$project_root" != "${src_root%/}/"* ]]; then
        printf 'Source root %s resolves outside srcdir %s\n' "$project_root" "$src_root" >&2
        return 1
    fi
    # Install license file
    for name in LICENSE LICENSE.txt LICENSE.md LICENCE COPYING COPYING.md; do
        if [[ -f "$name" ]]; then
            install -Dm644 "$name" "$pkgdir/usr/share/licenses/$pkgname/LICENSE" || return 1
            break
        fi
    done
    local workspace_count tarball pack_dir
    local -a pack_target=()
    # npm returns the root name as a string and selected workspaces as a map.
    workspace_count=$(set -o pipefail && npm pkg get name --json | node -p 'const n = JSON.parse(require("fs").readFileSync(0, "utf8")); typeof n === "string" ? 0 : Object.keys(n).length') || return 1
    if (( workspace_count > 1 )); then
        pack_target=("$PWD")
    fi
    # npm leaves out what a .gitignore lists, such as the build output, unless an .npmignore is beside it.
    find . -name node_modules -prune -o -name .gitignore -exec rm -f -- {} + || return 1
    pack_dir=$(mktemp -d -- "$srcdir/.aurgen-npm-pack.XXXXXX") || return 1
    tarball=$(npm pack "${pack_target[@]}" --pack-destination "$pack_dir" --no-json --foreground-scripts=false) ||
        { rm -rf -- "$pack_dir"; return 1; }
    if [[ "$tarball" != *.tgz || "$tarball" == */* || "$tarball" == *$'\n'* || ! -f "$pack_dir/$tarball" ]]; then
        echo "Expected npm pack to produce a single tarball in $pack_dir" >&2
        rm -rf -- "$pack_dir"
        return 1
    fi
    npm install -g --prefix "$pkgdir/usr" "$pack_dir/$tarball" || { rm -rf -- "$pack_dir"; return 1; }
    rm -rf -- "$pack_dir"
}
