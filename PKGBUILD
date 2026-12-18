# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openflare-bin
pkgver=4.4.1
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
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('99eac0f5fa7ae71c70c4035ef859aaa13139ea338cbee9727c619d4beca27d01')
sha256sums_aarch64=('ef8c9ed79d83d0a73b5310e0502969230fb7dffbeec8017969b10e20f081068d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openflare_cli_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="openflare_cli_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/openflare" "${pkgdir}/usr/bin/openflare"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
