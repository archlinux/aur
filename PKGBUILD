# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=artifact-keeper-bin
_pkgname=artifact-keeper
pkgver=1.13.6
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
sha256sums_x86_64=('367823dd477c09ecc350bb21dbada61f32f90de3e52be3a1f4dab6b9cbeaafa9')
sha256sums_aarch64=('9d04bbadc0c0e67b6fcfc474a4669a7a587419364e98ad6c754078c93cf5b956')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "artifact-keeper-linux-${_arch}" "${pkgdir}/usr/bin/artifact-keeper"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
