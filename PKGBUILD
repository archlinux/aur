# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adguardhome-sync-bin
pkgver=0.10.4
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
sha256sums_x86_64=('5898da060b6c0d442fde56de9f07049bf7320dc790baf44299a261a5fd1434e8')
sha256sums_aarch64=('cc36ace03a1a8827488570c587b680aafda034525974e70bf8d0eb1ce4e324db')

package() {
  install -Dm755 "adguardhome-sync" "${pkgdir}/usr/bin/adguardhome-sync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
