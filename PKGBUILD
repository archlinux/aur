# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agf-bin
pkgver=0.19.2
pkgrel=1
pkgdesc="Find, search and resume local AI coding agent sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/subinium/agf"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/subinium/agf/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agf-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agf-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('26b7182e9a87bcd2c752aba2ded58aafa25f766a7f8de7460184bc0f0f53b33a')
sha256sums_x86_64=('166c9ed66764d3a6a8f559724e9081005946e5418e1b300949d2110d79cacc8d')
sha256sums_aarch64=('1cae133c31e975539d7cbe2fcc90e157124177716d93b7ce9c282d917bbd94e4')

package() {
  install -Dm755 "agf" "${pkgdir}/usr/bin/agf"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
