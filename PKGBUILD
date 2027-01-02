# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=obituary-bin
pkgver=2.10.0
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
sha256sums_x86_64=('3df5e3238b66c935ff2463b5ce05760f0748922fa04bc20ef24336b8a8e51b0b')
sha256sums_aarch64=('bdb3c76ccc3503a87b670f986e8ba68dfa52a39adfb9bb3d415e732f952c3567')

package() {
  install -Dm755 "obitd" "${pkgdir}/usr/bin/obitd"
  install -Dm755 "obit" "${pkgdir}/usr/bin/obit"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
