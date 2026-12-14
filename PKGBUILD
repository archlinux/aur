# Maintainer: konung_yaropolk <yaro.andrianov@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=fasttiff-bin
pkgver=1.29.0
pkgrel=1
pkgdesc="Multi-frame TIFF viewer with ImageJ-compatible GPU rendering (precompiled)"
arch=('x86_64')
url="https://github.com/konung-yaropolk/FastTIFF"
license=('GPL-3.0-only')
provides=("fasttiff=$pkgver")
conflicts=('fasttiff')
depends=( gcc-libs glibc vulkan-icd-loader vulkan-driver libxkbcommon libxkbcommon-x11 libx11 libxcursor libxi libxrandr wayland fontconfig zstd desktop-file-utils hicolor-icon-theme dbus xdg-desktop-portal xdg-desktop-portal-impl )
options=('!strip' '!debug')
_archive="fasttiff-$pkgver-$pkgrel-x86_64.pkg.tar.zst"
source=("$_archive::$url/releases/download/v1.29.0/FastTIFF-x86_64.pkg.tar.zst")
sha256sums=('0fc640ddc7a1485cb696d25ce431022c2a128526501ac902f18ad32880f158c5')
noextract=("$_archive")

package() {
    bsdtar -xpf "$srcdir/$_archive" -C "$pkgdir" usr/
}
