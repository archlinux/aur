# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=immich-kiosk-bin
pkgver=0.48.1
pkgrel=1
pkgdesc="Highly configurable slideshows for displaying Immich assets on browsers and devices"
arch=('x86_64' 'aarch64')
url="https://github.com/damongolding/immich-kiosk"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/immich-kiosk_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/immich-kiosk_Linux_arm64.tar.gz")
sha256sums_x86_64=('c9d2fbcc5fe7ccb002c5c9c605e7f5fe86ecd80598af6813f3d2922251574afc')
sha256sums_aarch64=('9c86e9e3269284750593359227ec8f58f743f5f732034b618ab54d4ebb9d6b61')

package() {
  install -Dm755 "immich-kiosk" "${pkgdir}/usr/bin/immich-kiosk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
