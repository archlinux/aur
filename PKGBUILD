# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=igor-php-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Static analysis for FrankenPHP worker mode state bugs"
arch=('x86_64' 'aarch64')
url="https://github.com/igor-php/igor-php"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/igor-php_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/igor-php_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8c36c682a1bac355762b56ea709ab3178683fe0f96413a9e32b0e6afdd91e839')
sha256sums_aarch64=('b723d05c09df0e2c27b35dd4270f2bd3c3c7b6d0b8066881cb0eb94812c69a1a')

package() {
  install -Dm755 "igor-php" "${pkgdir}/usr/bin/igor-php"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
