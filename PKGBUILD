# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=artifact-keeper-bin
_pkgname=artifact-keeper
pkgver=1.12.5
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
sha256sums_x86_64=('86e9a73e623b46bc3297415f6775ec37cb8179d7dd70718e0aaa9511f77fe61e')
sha256sums_aarch64=('d5d61ee845db276a60ca145e1d6a1e824e8cb04d7d7b84ffc8dbc701d8f93180')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "artifact-keeper-linux-${_arch}" "${pkgdir}/usr/bin/artifact-keeper"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
