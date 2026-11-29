# Maintainer: Vadim Yanitskiy <fixeria@osmocom.org>

pkgname=osmo-hnbgw
pkgver=1.9.0
pkgrel=1
pkgdesc="Osmocom's 3G Home NodeB Gateway"
url="https://osmocom.org/projects/osmohnbgw"
arch=('i686' 'x86_64' 'aarch64' 'armv7h')
license=('AGPL-3.0-or-later')
depends=('libasn1c>=0.9.30'
         'libosmocore>=1.14.2'
         'libosmo-netif>=1.8.0'
         'libosmo-sigtran>=2.3.0'
         'libosmo-pfcp>=0.7.0'
         'osmo-iuh>=1.8.1'
         'osmo-mgw>=1.16.0'
         'nftables'
         'talloc')
conflicts=("${pkgname}-git")
backup=('etc/osmocom/osmo-hnbgw.cfg')
source=("https://downloads.osmocom.org/releases/${pkgname}/${pkgname}-${pkgver}.tar.bz2")
sha256sums=('a5632b2db690f1c230f43bcd354d011c0d8ceb70b112fa7385b334e65ee0b919')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  ./configure --prefix=/usr \
              --sysconfdir=/etc \
              --localstatedir=/var \
              --enable-pfcp \
              --enable-nftables
  make
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make check
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make DESTDIR=${pkgdir} install
}

# vim:set ts=2 sw=2 et:
