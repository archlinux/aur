# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink-bin
pkgver=0.3.0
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
sha256sums=('011c83890c2129178b3b75db511785da124c74f9b7ecf47b6c6c4f1fe3802905')

package() {
    bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" usr
}
