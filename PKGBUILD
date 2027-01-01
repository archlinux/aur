# Copyright © 2025 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of vglog-filter and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=vglog-filter
pkgver=11.0.2
pkgrel=1
pkgdesc='Filter Valgrind, AddressSanitizer and LeakSanitizer logs, with diffs and reports'
arch=('x86_64' 'aarch64')
url='https://github.com/eserlxl/vglog-filter'
license=('GPL-3.0-or-later')
validpgpkeys=('2B0541BF62E91D538C55739DF677BC1E3BD7246E')
depends=('glibc' 'libstdc++')
makedepends=('cmake')
optdepends=('gzip: read and write .gz files' 'zstd: read and write .zst files')
source=("https://github.com/eserlxl/vglog-filter/releases/download/v11.0.2/vglog-filter-11.0.2.tar.gz" "https://github.com/eserlxl/vglog-filter/releases/download/v11.0.2/vglog-filter-11.0.2.tar.gz.sig")
b2sums=('c02f5dc83fdfffe2905f8f5367f734b91f6cf9f83546b0d4e2889a6d2ab51cddd662b9ee892ff96ee56ff0e49c4b3e1a6204703569f21bb60925d663e6864d41'
        'SKIP')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    cmake -B build -S . -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    ctest --test-dir build
}

package() {
    [[ -n "${srcdir:-}" ]] || return 1
    cd "$srcdir/$pkgname-$pkgver" || return 1
    local project_root src_root
    IFS= read -r -d '' project_root < <(realpath -ez .) || return 1
    wait "$!" 2>/dev/null || :
    IFS= read -r -d '' src_root < <(realpath -ez -- "$srcdir") || return 1
    wait "$!" 2>/dev/null || :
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
    # Install CMake build artifacts
    DESTDIR="$pkgdir" cmake --install build
}
