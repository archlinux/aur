# Maintainer: Alexey Manukhin <axxapy at gmail dot com>
# SPDX-License-Identifier: 0BSD

pkgname=hypr-share-picker-bin
_pkgname=hypr-share-picker
pkgver=0.1.0
pkgrel=1
pkgdesc='Live window, display and region picker for xdg-desktop-portal-hyprland (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/axxapy/hypr-share-picker'
license=('MIT' 'LGPL-3.0-only' 'BSD-3-Clause' 'GPL-3.0-or-later WITH GCC-exception-3.1')
# The published v0.1.0 binaries still dynamically link libgcc_s.
depends=('glibc' 'libgcc' 'hyprland')
optdepends=('xdg-desktop-portal-hyprland: portal integration')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("$pkgname-v$pkgver-x86_64.tar.gz::$_release/$_pkgname-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-v$pkgver-aarch64.tar.gz::$_release/$_pkgname-linux-aarch64.tar.gz")
sha256sums_x86_64=('4dc85ae1070c0b17b16806dcbfbb5cbefdbc22381c0ea82f08decde264e46f33')
sha256sums_aarch64=('16e8e0a205cd81ec4d5631bb82e9cf36fee34d91a1a4ada2deb610ef4bee4717')

package() {
    cd "$_pkgname-linux-$CARCH"
    install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cp -r licenses/. "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$_pkgname.conf" "$pkgdir/usr/share/doc/$pkgname/$_pkgname.conf"
    # Retain the upstream LGPL relinking kit, including both native source archives.
    install -Dm644 RELINK.md "$pkgdir/usr/share/doc/$pkgname/RELINK.md"
    cp -r source "$pkgdir/usr/share/doc/$pkgname/"
    ln -s "../../licenses/$pkgname" "$pkgdir/usr/share/doc/$pkgname/licenses"
}
