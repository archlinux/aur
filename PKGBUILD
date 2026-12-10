# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=obituary-bin
pkgver=2.8.0
pkgrel=1
pkgdesc="Trash bin and lifespan guard for files deleted by AI coding agents (FileTomb)"
arch=('x86_64' 'aarch64')
url="https://github.com/woodfishhhh/obituary"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/obituary_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/obituary_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c438c11a5d445e52cac73eda3f9095c8fa34bf2cab158ea55599080cb7cc8f66')
sha256sums_aarch64=('85c9df9bc742e9bd6607537ef71d464c0733718249c03c57270fa968101359e5')

package() {
  install -Dm755 "obitd" "${pkgdir}/usr/bin/obitd"
  install -Dm755 "obit" "${pkgdir}/usr/bin/obit"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
