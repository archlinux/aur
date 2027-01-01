# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of loganalyzer and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=loganalyzer
pkgver=1.1.1
pkgrel=1
pkgdesc='Filter, summarize and export log files from the command line'
arch=('x86_64')
url='https://github.com/eserlxl/logAnalyzer'
license=('GPL-3.0-or-later')
validpgpkeys=('2B0541BF62E91D538C55739DF677BC1E3BD7246E')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'cli11' 'nlohmann-json')
source=("https://github.com/eserlxl/logAnalyzer/releases/download/v1.1.1/loganalyzer-1.1.1.tar.gz" "https://github.com/eserlxl/logAnalyzer/releases/download/v1.1.1/loganalyzer-1.1.1.tar.gz.sig")
b2sums=('c058a268f1b4e96891805a641cc82362dbe67d91c46da832fd67ff6227b4cbfcf9c53f19340a9771277876bcb518398921bddb269ef86cc1e86ef8f86431dead'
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
    rm -r "$pkgdir/usr/include" "$pkgdir/usr/lib"
    install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname"
}
