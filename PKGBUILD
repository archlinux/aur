# vim:set ts=2 sw=2 et:
# Maintainer: Mahlon E. Smith <mahlon@martini.nu>

pkgname=pgdog-bin
_gitname=pgdog
pkgver=0.1.68
pkgrel=1
epoch=
pkgdesc="PostgreSQL connection pooler, load balancer and database sharder."
arch=('x86_64')
url="https://pgdog.dev/"
license=('AGPL-3.0')
groups=()
depends=()
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=("${_gitname}-v${pkgver}.tar.gz::https://github.com/pgdogdev/pgdog/releases/download/v${pkgver}/${_gitname}-v${pkgver}-${arch}-unknown-linux-gnu.tar.gz")
sha256sums=('f5cf6d57b2e3d1e2d49024df9aac1f5cd9737fa4d2e7f85c9e7604aa62d0a0b8')

package() {
  srcpath="${srcdir}/${_gitname}-v${pkgver}-${arch}-unknown-linux-gnu"
  mkdir -p "${pkgdir}/usr/bin" "${pkgdir}/usr/share/pgdog"
  cp ${srcpath}/README.md "${pkgdir}/usr/share/pgdog/"
  cp ${srcpath}/pgdog "${pkgdir}/usr/bin/"
}

