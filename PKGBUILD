# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adsbdb-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Public API server for aircraft, airline and flight route data"
arch=('x86_64' 'aarch64')
url="https://github.com/mrjackwills/adsbdb"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mrjackwills/adsbdb/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/adsbdb_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/adsbdb_linux_aarch64.tar.gz")
sha256sums=('29bd87d6eb6b22e949bd6e5a3387ddb667ca9381d51d06d33485a0155cac155a')
sha256sums_x86_64=('934ab512226cd776d87517ea9546fa81fc0da1f9dcdb870b876eb874372b1d90')
sha256sums_aarch64=('8021a164371393a14e1ff734c8239b8fbb8034dd3bb9fb9f44c48e37b53e11f4')

package() {
  install -Dm755 "adsbdb" "${pkgdir}/usr/bin/adsbdb"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
