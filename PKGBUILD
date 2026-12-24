# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of linux-tmpcleaner and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=linux-tmpcleaner
pkgver=2.0.0
pkgrel=1
pkgdesc='Systemd timer that deletes old /tmp entries while protecting files in use'
arch=('any')
url='https://github.com/eserlxl/tmpCleaner'
license=('GPL-3.0-or-later')
depends=('systemd>=256' 'coreutils>=8.32' 'findutils' 'gawk' 'grep' 'sed' 'util-linux' 'bash')
conflicts=('tmpcleaner')
backup=('etc/tmpcleaner/tmpcleaner.conf')
install='linux-tmpcleaner.install'
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('ff68e3dd1d5b72c936a657b58736ea9a32ea62d3bed277fc2fff18bf65794e35db6e0377d7e8869683cca2f0bb66d72acdebfe95230d7614c500be85827676de')

build() {
    cd "$srcdir/tmpCleaner-$pkgver"
    # No build steps required
    :
}

check() {
    cd "$srcdir/tmpCleaner-$pkgver"
    make check-package
}

package() {
    [[ -n "${srcdir:-}" ]] || return 1
    cd "$srcdir/tmpCleaner-$pkgver" || return 1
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
    # Install Make build artifacts
    make install DESTDIR="$pkgdir" PREFIX=/usr UNITDIR=/usr/lib/systemd/system
    rm -f "$pkgdir/etc/tmpcleaner/tmpcleaner.conf.default"
}
