# Maintainer: Benjamin Abendroth <braph93@gmx.de>
# Contributor: Francesco Minnocci <ascoli dot minnocci at gmail dot com>

pkgname=nbfc-linux
pkgver=1.2.0
pkgrel=1
pkgdesc="Lightweight C port of NoteBook FanControl (no Mono required)"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-linux"
license=('GPL-3.0-or-later')
conflicts=('nbfc')
provides=('nbfc')
depends=('curl' 'openssl' 'acpica' 'acpi_call' 'libxml2' 'lua' 'stress-ng')
makedepends=('curl' 'openssl' 'libxml2' 'lua')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-linux/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('9501f4c04bfbcd01a1e453791199a0bf5bde4ddf286993b5abbd14c9d4c52cdb')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  ./autogen.sh && ./configure --prefix=/usr --sysconfdir=/etc --bindir=/usr/bin && make
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
