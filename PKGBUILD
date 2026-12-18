# Maintainer: Shi Yanling <sylphenix@outlook.com>

pkgname=sff
pkgver=1.4
pkgrel=1
pkgdesc='Simple and fast terminal file manager'
arch=('x86_64')
url='https://codeberg.org/sylphenix/sff'
license=('BSD-2-Clause')
depends=()
optdepends=(
  'xdg-utils: file opening with default application'
  '7zip: additional archive formats support'
  'fzf: fast file search'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${pkgver}.tar.gz")
sha256sums=('b830d30fc0110345a3305e8dd6250dfd8d5e2b05463e7d3da92f062f638d3fdb')

build() {
  cd "${pkgname}"
  make CFLAGS="${CFLAGS} -std=c11" LDFLAGS="${LDFLAGS}"
}

package() {
  cd "${pkgname}"
  make install DESTDIR="${pkgdir}" PREFIX=/usr
  install -m 644 -Dt "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE
  install -m 644 -Dt "${pkgdir}/usr/share/doc/${pkgname}/" CHANGELOG.md README.md
}
