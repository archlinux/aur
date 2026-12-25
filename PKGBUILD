# Maintainer: Martin Fritzsche <aur at mafri dot org>
# Contributor: Eric DeStefano <eric at ericdestefano dot com>
# Co-Maintainer: Fermín Olaiz <fermin@olaiz.net>

# Todo:
# - I haven't found Peter's key in any common keyserver, but there are PGP signatures available.

pkgname=prips
pkgver=1.4.0
pkgrel=1
pkgdesc="Prints IP subnet ranges by list or CIDR"
arch=('x86_64')
url="https://devel.ringlet.net/sysutils/${pkgname}/"
license=('GPL-2.0-or-later')
depends=('glibc')
# See also https://packages.debian.org/stable/net/prips
source=("https://devel.ringlet.net/files/sys/${pkgname}/${pkgname}-${pkgver}.tar.xz"{,.asc})
sha256sums=('f2278ccd3dd3656a4f3ed5bd983b04719c24880ab2b87972d972f005bc138943'
            'SKIP')
validpgpkeys=('2EE7A7A517FC124CF115C354651EEFB02527DF13') # Peter Pentchev <roam@ringlet.net>

build() {
  cd "$pkgname-$pkgver/c"
  make
}

package() {
  cd "$pkgname-$pkgver/c"
  install -Dm755 prips "$pkgdir/usr/bin/prips"
  install -Dm644 prips.h "$pkgdir/usr/include/prips.h"
}

# vim:set ts=2 sw=2 et:
