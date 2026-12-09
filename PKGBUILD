# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=artifact-keeper-bin
_pkgname=artifact-keeper
pkgver=1.13.0
pkgrel=1
pkgdesc="Self-hosted universal artifact registry, an alternative to Artifactory and Nexus"
arch=('x86_64' 'aarch64')
url="https://github.com/artifact-keeper/artifact-keeper"
license=('MIT')
depends=('glibc' 'libgcc' 'xz' 'zlib')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/artifact-keeper/artifact-keeper/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/artifact-keeper-linux-amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/artifact-keeper-linux-arm64.tar.gz")
sha256sums=('505c94f6ffb3543d93e5a33271566c22a8830664855e5ac0ac098a95b76020a2')
sha256sums_x86_64=('3a3d7d195cc4f6d6da2efeb959036966afe3d4c3acf72761ac3a1ab7ce9d832d')
sha256sums_aarch64=('7ff3c5474d101a068a4f4c2d544730a8c0ee24b70f1c137dd837dbb022827b09')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "artifact-keeper-linux-${_arch}" "${pkgdir}/usr/bin/artifact-keeper"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
