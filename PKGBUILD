# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adguardhome-sync-bin
pkgver=0.10.3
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
sha256sums_x86_64=('d02f4aa5bad10459da2af03da78ef2ccbd36b5b90f990cd4b5fcecd31037c7e7')
sha256sums_aarch64=('28f0e34ffbd6df39efcca46bdcb9b01085dcedcb086785c1ab82c42513fec363')

package() {
  install -Dm755 "adguardhome-sync" "${pkgdir}/usr/bin/adguardhome-sync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
