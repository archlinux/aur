# Maintainer: Agustin Carrasco <asermax@gmail.com>

_pkgname=projections
pkgname=gh-projections-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Map the systems inside a codebase and review how a change reshapes them"
arch=('x86_64' 'aarch64')
url="https://github.com/githubnext/projections"
license=('MIT')
depends=('git')
provides=('gh-projections' 'projections')
conflicts=('gh-projections' 'projections')
options=('!strip')
source_x86_64=("${_pkgname}-cli-x86_64-v${pkgver}.tar.xz::${url}/releases/download/v${pkgver}/${_pkgname}-cli-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${_pkgname}-cli-aarch64-v${pkgver}.tar.xz::${url}/releases/download/v${pkgver}/${_pkgname}-cli-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('bcec28c6533b8bb8a310656159d41acb6f41662b9173f55b9d144925d3b0d14c')
sha256sums_aarch64=('7e1ef495a9799626da4c72f1d1ff4bbf3a6c51c7fb29a9d94165b0078d987fa1')

package() {
  cd "${_pkgname}-cli-${CARCH}-unknown-linux-musl"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
