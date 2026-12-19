# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quotatool
pkgver=1.8.0
pkgrel=1
pkgdesc="Set filesystem quotas from the command line, without an editor"
arch=('x86_64' 'aarch64')
url="https://quotatool.ekenberg.se/"
license=('GPL-2.0-or-later')
depends=('glibc')
optdepends=('quota-tools: turn quotas on and report usage')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ekenberg/quotatool/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('07fbb64317632a482d6db413a38f8a48d340bdc5dd9de81d2dc651c0b5eeb853')

build() {
  cd "${pkgname}-${pkgver}"
  ./configure --prefix=/usr --sbindir=/usr/bin --mandir=/usr/share/man
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 README.md ChangeLog -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
