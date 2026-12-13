# Maintainer: konung_yaropolk <yaro.andrianov@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=fasttiff-bin
pkgver=1.28.8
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
source=("$_archive::$url/releases/download/v1.28.8/FastTIFF-x86_64.pkg.tar.zst")
sha256sums=('cfca88a9819125c3a6170094d11e78f60b57fa6f4c7e018c113de114346f4c10')
noextract=("$_archive")

package() {
    bsdtar -xpf "$srcdir/$_archive" -C "$pkgdir" usr/
}
