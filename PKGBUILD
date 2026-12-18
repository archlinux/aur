# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=igor-php-bin
pkgver=0.13.0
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
sha256sums_x86_64=('2b319800ff5e8e5027e9a619e4b5afdd5fac47b59c953cbbd4d0cdcbe391d47e')
sha256sums_aarch64=('7a3341156315be148a730cbe377470cb12357a43057155d3d29464e9debe1e68')

package() {
  install -Dm755 "igor-php" "${pkgdir}/usr/bin/igor-php"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
