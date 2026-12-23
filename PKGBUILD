# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clickclack-bin
pkgver=0.13.0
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
sha256sums_x86_64=('a057c03d19c56bc121144f033491db41413f7ddf3a746d62e9a3e0f5fb147cfe')
sha256sums_aarch64=('5690ab4240664a911de1b1f13853b0604764eda552509aabde28983ef17ac7c7')

package() {
  install -Dm755 "clickclack" "${pkgdir}/usr/bin/clickclack"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
