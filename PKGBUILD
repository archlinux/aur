# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=yorkie-bin
pkgver=0.7.30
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
sha256sums_x86_64=('c00a6f372f70b737b83ed81b262b1fa9de87ce2dafcf20af31c17b86cd042301')
sha256sums_aarch64=('41cfbb7ba27a72174ad749daef51df75257ec46ece1ef7cad82bece7f37954bc')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="yorkie-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="yorkie-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/yorkie" "${pkgdir}/usr/bin/yorkie"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
