# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openflare-bin
pkgver=4.3.3
pkgrel=1
pkgdesc="Distributed reverse proxy and edge security gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/Rain-kl/OpenFlare"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Rain-kl/OpenFlare/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openflare_cli_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openflare_cli_v${pkgver}_linux_arm64.tar.gz")
sha256sums=('03dad8b088e9794d5788cca155b679e9a63efce612b6cf1707a27dbf9889eb3d')
sha256sums_x86_64=('550067bddd2dabe51d07ed7520ce5d7273e068f20f159aafa6524a0cca7cd805')
sha256sums_aarch64=('06797c1715e58f6c358c13108ddc23b8293c469396a378c17f6d367507dfcb57')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openflare_cli_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="openflare_cli_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/openflare" "${pkgdir}/usr/bin/openflare"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
