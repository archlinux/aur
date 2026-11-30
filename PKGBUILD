# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openscience-bin
pkgver=2.0.154
pkgrel=1
pkgdesc="The open-source AI workbench for scientific research"
arch=('x86_64' 'aarch64')
url="https://github.com/synthetic-sciences/openscience"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/synthetic-sciences/openscience/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openscience-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openscience-linux-arm64.tar.gz")
sha256sums=('d8ac5e917b2099e5cbe2999f297b56e2cc946e545f39aebc1e1aa91dd5cb0e9f')
sha256sums_x86_64=('3728362aa8d10339ff5dba8bcec7b913ddb78347772fb65c999aec2d335dbfff')
sha256sums_aarch64=('5770b0e1629cca207833970126330965d607508588effca64303f9c597401d67')

package() {
  install -Dm755 "openscience" "${pkgdir}/usr/bin/openscience"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
