# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink-bin
pkgver=0.6.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights (prebuilt)'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
provides=("lumalink=$pkgver")
conflicts=('lumalink')
options=('!strip' '!debug')
_archive="lumalink-$pkgver-1-x86_64.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
sha256sums=('dfe4ae45fef1f40fdef233b2a0eb35898284e40307aaf16f1274501d8bbfaca1')

package() {
    bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" usr
}
