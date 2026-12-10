# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=obituary-bin
pkgver=2.7.0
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
sha256sums_x86_64=('cb35de1d10112fa729da4ec277520f634a5e1f7ac3b93c46fe7b3e6e0c3899f7')
sha256sums_aarch64=('a4202d7616dc4d3a3a370939956ba86c9835ff8ab5053e46462c62897d0831f2')

package() {
  install -Dm755 "obitd" "${pkgdir}/usr/bin/obitd"
  install -Dm755 "obit" "${pkgdir}/usr/bin/obit"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
