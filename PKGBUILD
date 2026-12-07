# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=salvanza_client-bin
pkgver=2.1.0
pkgrel=1
pkgdesc="Backup client for Proxmox Backup Server"
arch=('x86_64' 'aarch64')
url="https://github.com/Salvanza/salvanza_client"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/salvanza-cli-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/salvanza-cli-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('15048674e12b8eea377468548b799918cfbb594bb070815ba1f21e0a552c0bb0')
sha256sums_aarch64=('548563f93c27999a6092f3a498addb59be2f9fefe1a0797d97edc23366e2aa2a')

package() {
  install -Dm755 "salvanza-cli" "${pkgdir}/usr/bin/salvanza-cli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
