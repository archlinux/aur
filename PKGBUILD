# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=igor-php-bin
pkgver=0.14.0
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
sha256sums_x86_64=('72c4667058833f87e358e4aab9b545b96c379c971eca4c66fc9250177401736f')
sha256sums_aarch64=('c4c474e8212054e187cca14b52a00ef21cde601a7716dd9c80a3ad3b4bb6a9ce')

package() {
  install -Dm755 "igor-php" "${pkgdir}/usr/bin/igor-php"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
