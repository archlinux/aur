# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=obituary-bin
pkgver=2.8.2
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
sha256sums_x86_64=('262726f16ce37887682e1d71b513b188ca47c77afc4db4583e14b2a2f4e43b47')
sha256sums_aarch64=('41a5a503fe263612944fd57019d8c13c8891edd8a54f06691e0c31589b443827')

package() {
  install -Dm755 "obitd" "${pkgdir}/usr/bin/obitd"
  install -Dm755 "obit" "${pkgdir}/usr/bin/obit"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
