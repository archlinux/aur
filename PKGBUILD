# Maintainer: konung_yaropolk <yaro.andrianov@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=fasttiff-bin
pkgver=1.28.6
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
source=("$_archive::$url/releases/download/v1.28.6/FastTIFF-x86_64.pkg.tar.zst")
sha256sums=('91d69d7d094f68f3e17c14da3b650089c7622fa35fa74efff76b840ff5f5dce9')
noextract=("$_archive")

package() {
    bsdtar -xpf "$srcdir/$_archive" -C "$pkgdir" usr/
}
