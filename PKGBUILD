# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adguardhome-sync-bin
pkgver=0.10.2
pkgrel=1
pkgdesc="Synchronize AdGuard Home config to replicas"
arch=('x86_64' 'aarch64')
url="https://github.com/bakito/adguardhome-sync"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/adguardhome-sync_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/adguardhome-sync_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('60dc3a56e480421168d5058559a4dea0c1e6a70e41a008e17c4ea6b2f971e863')
sha256sums_aarch64=('19126c7f2605859a0fa5c169780a595159a8297b606f185bd73fc792f88b8e78')

package() {
  install -Dm755 "adguardhome-sync" "${pkgdir}/usr/bin/adguardhome-sync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
