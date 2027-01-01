# Copyright © 2026 Eser KUBALI <eserlxl@gmail.com>
# SPDX-License-Identifier: GPL-3.0-or-later
#
# This file is part of linux-tmpcleaner and is licensed under
# the GNU General Public License v3.0 or later.
# See the LICENSE file in the project root for details.

# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=linux-tmpcleaner
pkgver=2.1.1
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
b2sums=('8155247a782da4c4fd2b8ccc8ecaff927d9e0e1c005b2ac5c930c4ce749e6b3d0f2a6d8a04ee5ef089c1105ba2532cc27493b23903ba857720647a78c1a9054e')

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
    # Install Make build artifacts
    make install DESTDIR="$pkgdir" PREFIX=/usr UNITDIR=/usr/lib/systemd/system
    rm -f "$pkgdir/etc/tmpcleaner/tmpcleaner.conf.default"
}
