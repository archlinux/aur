# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=yorkie-bin
pkgver=0.7.34
pkgrel=1
pkgdesc="Document store for collaborative applications"
arch=('x86_64' 'aarch64')
url="https://github.com/yorkie-team/yorkie"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/yorkie-team/yorkie/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/yorkie-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/yorkie-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('899480c14df04799ff10beb72d37f0c057f68346bee1c6b3dbf827f9e74308e5')
sha256sums_aarch64=('858ff0e68395adc39b7a41cb2adb13d6a8ec04d62b3c726cd2c4bb2912b00439')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="yorkie-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="yorkie-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/yorkie" "${pkgdir}/usr/bin/yorkie"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
