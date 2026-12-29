# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of loganalyzer and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=loganalyzer
pkgver=1.0.0
pkgrel=1
pkgdesc='Filter, summarize and export log files from the command line'
arch=('x86_64')
url='https://github.com/eserlxl/logAnalyzer'
license=('GPL-3.0-or-later')
validpgpkeys=('2B0541BF62E91D538C55739DF677BC1E3BD7246E')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'cli11' 'nlohmann-json')
source=("https://github.com/eserlxl/logAnalyzer/releases/download/v1.0.0/loganalyzer-1.0.0.tar.gz" "https://github.com/eserlxl/logAnalyzer/releases/download/v1.0.0/loganalyzer-1.0.0.tar.gz.sig")
b2sums=('b5690d367893aa3b4d10c043e8c488e9af3cc902bcc13a325a0e23dd672a1f004ff18a0a7851d723e29761a69fa17a93cdd60982b6b71d5fbdf32bb4df166c59'
        'SKIP')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    cmake -B build -S . -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr '-DLOGANALYZER_OFFLINE_DEPS=ON' '-DBUILD_TESTING=OFF'
    cmake --build build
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
    rm -r "$pkgdir/usr/include" "$pkgdir/usr/lib"
    install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname"
}
