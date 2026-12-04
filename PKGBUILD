# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tokenrouter-bin
pkgver=0.8.4
pkgrel=1
pkgdesc="tokenrouter is the next generation llm gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/TokenFlux/TokenRouter"
license=('LGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tokenrouter_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tokenrouter_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('58583a8acdae71f36c7d9977d70ec7436311eaea5a0dfb5d14b90a5e1f064a16')
sha256sums_aarch64=('17ca9b852d10f24ee809e4037dd5adfafb94914ddcb0630f97864a4159cc6161')

package() {
  install -Dm755 "tokenrouter" "${pkgdir}/usr/bin/tokenrouter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
