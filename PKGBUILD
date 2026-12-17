# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thunderid-bin
pkgver=1.1.2
pkgrel=1
pkgdesc="Open-source identity and access management for humans, AI agents and machines"
arch=('x86_64' 'aarch64')
url="https://github.com/thunder-id/thunderid"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/thunder-id/thunderid/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/thunderid-${pkgver}-linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/thunderid-${pkgver}-linux-arm64.zip")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('6f192e9e19b85864123ad70acd1c84d4d7b3b841003e1f769c1c9fa4d4a22688')
sha256sums_aarch64=('b988b44942c38c682e0e2fa6f4ed9f53f51cf99f1b820fb7243da06693cd8de8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="thunderid-${pkgver}-linux-x64" ;;
    aarch64) _dir="thunderid-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/thunderid" "${pkgdir}/usr/bin/thunderid"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
