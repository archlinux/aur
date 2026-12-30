# Copyright © 2025 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of vglog-filter and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=vglog-filter
pkgver=11.0.1
pkgrel=1
pkgdesc='Filter Valgrind, AddressSanitizer and LeakSanitizer logs, with diffs and reports'
arch=('x86_64' 'aarch64')
url='https://github.com/eserlxl/vglog-filter'
license=('GPL-3.0-or-later')
validpgpkeys=('2B0541BF62E91D538C55739DF677BC1E3BD7246E')
depends=('glibc' 'libstdc++')
makedepends=('cmake')
optdepends=('gzip: read and write .gz files' 'zstd: read and write .zst files')
source=("https://github.com/eserlxl/vglog-filter/releases/download/v11.0.1/vglog-filter-11.0.1.tar.gz" "https://github.com/eserlxl/vglog-filter/releases/download/v11.0.1/vglog-filter-11.0.1.tar.gz.sig")
b2sums=('694e74cf1ac22c36be0fcd54ef26f7760c8486469db486f925ed9dd6abeebe745707b44331f0d8141fff5bf4ca215092c041a0911df744eaf52bae8fd4e5e838'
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
    # Install CMake build artifacts
    DESTDIR="$pkgdir" cmake --install build
}
