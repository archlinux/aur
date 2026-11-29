# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of linux-tmpcleaner and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=linux-tmpcleaner
pkgver=1.4.0
pkgrel=1
pkgdesc='Systemd timer that deletes old /tmp entries while protecting files in use'
arch=('any')
url='https://github.com/eserlxl/tmpCleaner'
license=('GPL-3.0-or-later')
depends=('systemd>=256' 'bash' 'coreutils' 'findutils' 'gawk' 'grep' 'sed')
conflicts=('tmpcleaner')
backup=('etc/tmpcleaner/tmpcleaner.conf')
install='linux-tmpcleaner.install'
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('4ca94054bf0543da72d56df458b61dea70e467fcb7cb31e3071626a52b97429f4cc2461435bff4971e456cd5def97a994b7040acd709eeab8c3efc982d09c6c9')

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
    cd "$srcdir/tmpCleaner-$pkgver"
    # Install license file
    for name in LICENSE LICENSE.txt LICENSE.md LICENCE COPYING COPYING.md; do
        [[ -f "$name" ]] && install -Dm644 "$name" "$pkgdir/usr/share/licenses/$pkgname/LICENSE" && break
    done
    # Install Make build artifacts
    make install DESTDIR="$pkgdir" PREFIX=/usr UNITDIR=/usr/lib/systemd/system
    rm -f "$pkgdir/etc/tmpcleaner/tmpcleaner.conf.default"
}
