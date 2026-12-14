# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=artifact-keeper-bin
_pkgname=artifact-keeper
pkgver=1.13.1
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
sha256sums_x86_64=('c6d37a328ae92aed19abf4857c47d39f2a4b03db1065aae9533eba4ebaf0739f')
sha256sums_aarch64=('d4e88bc3d10ba3ad292d3e6c721a262379e72237a9fcba5e9dc21453fc2474e3')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "artifact-keeper-linux-${_arch}" "${pkgdir}/usr/bin/artifact-keeper"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
