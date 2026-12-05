# Maintainer: konung_yaropolk <yaro.andrianov@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=fasttiff-bin
pkgver=1.28.5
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
source=("$_archive::$url/releases/download/v1.28.5/FastTIFF-x86_64.pkg.tar.zst")
sha256sums=('bf7da79d57c89bf1ac7a2c2e406f382dbe169bcf0896dbe43b36e27843410b94')
noextract=("$_archive")

package() {
    bsdtar -xpf "$srcdir/$_archive" -C "$pkgdir" usr/
}
