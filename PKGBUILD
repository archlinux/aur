# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kumo-bin
pkgver=0.34.0
pkgrel=1
pkgdesc="Lightweight AWS service emulator"
arch=('x86_64' 'aarch64')
url="https://github.com/sivchari/kumo"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kumo_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kumo_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1c3de9859c4ea89bb6486e26dab3cbbb0d8b8c7f6b0b6e0bbff2ce57aa665afd')
sha256sums_aarch64=('c26de8c7095693d1c3dbce6eb6e24830599b5bcbbe819de3c13cb66aad777978')

package() {
  install -Dm755 "kumo" "${pkgdir}/usr/bin/kumo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
