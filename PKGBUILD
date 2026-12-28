# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

pkgname=subsync-studio-bin
pkgver=0.2.2
pkgrel=1
pkgdesc='Desktop editor for adjusting subtitle timing against video (prebuilt)'
arch=('x86_64')
url='https://github.com/isac322/subsync-studio'
license=('GPL-3.0-or-later')
depends=(
    'ffmpeg'
    'fontconfig'
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'mkvtoolnix-cli'
    'mpv'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
    'xdg-desktop-portal'
)
optdepends=('xdg-desktop-portal-gtk: File chooser on desktops without a file chooser portal')
provides=("subsync-studio=$pkgver")
conflicts=('subsync-studio')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/subsync-studio-$pkgver-x86_64.tar.gz")

package() {
    cp -a usr "$pkgdir/"
    mv "$pkgdir/usr/share/licenses/subsync-studio" "$pkgdir/usr/share/licenses/$pkgname"
}

sha256sums=('316f15f9bc4c77581e8be21229e21bfa032d989aaa51c2efec694fa2e69f99ae')
