# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faynosync-bin
pkgver=2.14.0
pkgrel=1
pkgdesc="Self-hosted update server for desktop apps"
arch=('x86_64' 'aarch64')
url="https://github.com/ku9nov/faynoSync"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('eed695146088280cc78b9ac4681740e14939ea11d818abf6a0473134fed0c756')
sha256sums_aarch64=('89632021f4309b65722168a57e922a2d5258959ed9c00b1bdc73e817de3481a2')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="faynoSync_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="faynoSync_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/faynoSync" "${pkgdir}/usr/bin/faynoSync"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
