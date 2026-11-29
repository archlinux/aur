# Maintainer: Vadim Yanitskiy <fixeria@osmocom.org>

pkgname=osmo-hnbgw-git
pkgver=1.9.0.r3.g76bd150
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
makedepends=('git')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
backup=('etc/osmocom/osmo-hnbgw.cfg')
source=("git+https://gitea.osmocom.org/cellular-infrastructure/${pkgname%-git}")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname%-git}"
  autoreconf -fi
}

build() {
  cd "${pkgname%-git}"
  ./configure --prefix=/usr \
              --sysconfdir=/etc \
              --localstatedir=/var \
              --enable-pfcp \
              --enable-nftables
  make
}

package() {
  cd "${pkgname%-git}"
  make check
}

package() {
  cd "${pkgname%-git}"
  make DESTDIR=${pkgdir} install
}

# vim:set ts=2 sw=2 et:
