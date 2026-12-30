# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=igor-php-bin
pkgver=0.15.0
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
sha256sums_x86_64=('92428831e588952827c5aec7d710c271ed292140b086a02261833c76a85998ad')
sha256sums_aarch64=('02de6de447c47c61fe7bea37b891a16bf804ed5ab47828c5a691ec8b603f6ed0')

package() {
  install -Dm755 "igor-php" "${pkgdir}/usr/bin/igor-php"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
