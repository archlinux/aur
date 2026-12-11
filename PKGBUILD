# Maintainer: Zorbatron <46525467+Zorbatron@users.noreply.github.com>

pkgname=mcjoin
pkgver=2.13
pkgrel=1

pkgdesc="A simple and easy-to-use tool to test IPv4 and IPv6 multicast"
arch=('x86_64')
url='https://github.com/troglobit/mcjoin'
license=('ISC')
makedepends=('git')
depends=('glibc')
conflicts=('mcjoin')
source=("git+${url}#tag=v${pkgver}")
sha256sums=('d6dba11895db4e40a8561984d723d055b5a2c73564b1225a6004c0a07e77d485')

build() {
  cd "${pkgname}"
  ./autogen.sh
  ./configure --prefix=/usr
  make
}

package() {
  cd "${pkgname}"
  make DESTDIR="${pkgdir}" install-strip
  mkdir -p "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "../../doc/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et
