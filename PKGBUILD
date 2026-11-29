# Maintainer: Vadim Yanitskiy <fixeria@osmocom.org>

pkgname=osmo-hnbgw-git
pkgver=1.9.0.r3.g76bd150
pkgrel=2
pkgdesc="Osmocom's 3G Home NodeB Gateway"
url="https://osmocom.org/projects/osmohnbgw"
arch=('i686' 'x86_64' 'aarch64' 'armv7h')
license=('AGPL-3.0-or-later')
depends=('libasn1c-git'
         'libosmocore-git'
         'libosmo-netif-git'
         'libosmo-sigtran-git'
         'libosmo-pfcp-git'
         'osmo-iuh-git'
         'osmo-mgw-git'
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
