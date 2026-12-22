# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clickclack-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Chat app for humans and AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/clickclack"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/clickclack_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/clickclack_${pkgver}_linux_aarch64.tar.gz")
sha256sums_x86_64=('413d1d305bb547ae134c8091653af11d1f899272a196bfed8f5c05b45929a1a9')
sha256sums_aarch64=('cb4b45cff35fcfae578de26c230d78f7ae7cef233c0b0aab60b3ad2f2fdbbd65')

package() {
  install -Dm755 "clickclack" "${pkgdir}/usr/bin/clickclack"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
