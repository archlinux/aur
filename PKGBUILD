# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clickclack-bin
pkgver=0.10.0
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
sha256sums_x86_64=('35f54df7a60ae5f6c7c8f68b75eb75f3f6ebbfbeb9cedd50495dced9bc5cccb1')
sha256sums_aarch64=('a32948fc2215cfdb77b9549152f2759d6fe08e76c354c57e34202328470fcdee')

package() {
  install -Dm755 "clickclack" "${pkgdir}/usr/bin/clickclack"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
