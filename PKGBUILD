# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=photofield-bin
_pkgname=photofield
pkgver=0.25.1
pkgrel=1
pkgdesc="Self-hosted photo gallery built for browsing large collections quickly"
arch=('x86_64' 'aarch64')
url="https://github.com/smilyorg/photofield"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/smilyorg/photofield/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${_dl}/photofield_v${pkgver}_linux_amd64.zip")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.zip::${_dl}/photofield_v${pkgver}_linux_arm64.zip")
sha256sums=('56816d3e992ab0a4b70631fa2d47b1aa833898a63b49973cb14c1fafcdcb1839')
sha256sums_x86_64=('024b3e8e6eddaf13501447a8d3b84605a7f219e7c17d9959b3e76d24e0a62886')
sha256sums_aarch64=('724865d99e922e61ce85c76a2d7615cf1c35c32d7b0ba68472123e870eee2a8a')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "photofield_v${pkgver}_linux_${_arch}" "${pkgdir}/usr/bin/photofield"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
