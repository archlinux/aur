# Maintainer: Alexey Manukhin <axxapy at gmail dot com>
# SPDX-License-Identifier: 0BSD

pkgname=freeze-shot-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Select regions and windows from a frozen Hyprland desktop (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/axxapy/freeze-shot'
license=('MIT' 'LGPL-3.0-only' 'BSD-3-Clause' 'GPL-3.0-or-later WITH GCC-exception-3.1')
depends=('glibc' 'hyprland')
optdepends=('wl-clipboard: copy screenshots to the clipboard'
            'libnotify: desktop notifications'
            'satty: annotate saved screenshots')
provides=("freeze-shot=$pkgver")
conflicts=('freeze-shot')
options=('!strip' '!debug')
_tag="v$pkgver"
_release="$url/releases/download/$_tag"
source_x86_64=("$pkgname-$_tag-x86_64.tar.gz::$_release/freeze-shot-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$_tag-aarch64.tar.gz::$_release/freeze-shot-linux-aarch64.tar.gz")
sha256sums_x86_64=('33f583b50f535f86798e7cd7b9dc4e6025ed69e275aed20ff7c6c097e478f302')
sha256sums_aarch64=('1615db24f2b2619ef980de255cf7f2773429871bbcef60ac3a69687dfd45e8fa')

package() {
    cd "freeze-shot-linux-$CARCH"
    install -Dm755 freeze-shot "$pkgdir/usr/bin/freeze-shot"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cp -r licenses/. "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 RELINK.md "$pkgdir/usr/share/licenses/$pkgname/RELINK.md"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 freeze-shot.conf "$pkgdir/usr/share/doc/$pkgname/freeze-shot.conf"
}
