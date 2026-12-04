# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=easygen-bin
pkgver=5.3.0
pkgrel=1
pkgdesc="Easy to use universal code/text generator"
arch=('x86_64' 'aarch64')
url="https://github.com/go-easygen/easygen"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/go-easygen/easygen/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/easygen_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/easygen_${pkgver}_linux_arm64.tar.gz")
sha256sums=('3e0482c3a2906dc1519cdd3fefc55d429958b07319b353138fe392d573f17d4d')
sha256sums_x86_64=('16913cb1eec2157234c35e42675e061aaadb042fb1ef24944124a0fd9e06103c')
sha256sums_aarch64=('78ff89d353346a1ddd9472e7294d28eb66013b14e3b3ef784afc69f700048931')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="easygen_${pkgver}_linux_amd64" ;;
    aarch64) _dir="easygen_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/easygen" "${pkgdir}/usr/bin/easygen"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
