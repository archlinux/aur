# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=yorkie-bin
pkgver=0.7.32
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
sha256sums_x86_64=('095c63e5cc1a1fa882166694b14e63d20d97797e083f029094ebbe6c7eb65050')
sha256sums_aarch64=('022ff89ea23d39f450c5f4098265dc9d1768ed1399e57e2316146490c90a3486')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="yorkie-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="yorkie-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/yorkie" "${pkgdir}/usr/bin/yorkie"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
