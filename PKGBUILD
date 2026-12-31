# Maintainer: Agustin Carrasco <asermax@gmail.com>

_pkgname=projections
pkgname=gh-projections-bin
pkgver=0.15.0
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
sha256sums_x86_64=('131d496c824e060a58eaedbafecf6ed0149def02c6768ea560a724c617e99acb')
sha256sums_aarch64=('088d3394c495627413dff41288dded791ab71ff64cf01daf44cbf2940f3889b5')

package() {
  cd "${_pkgname}-cli-${CARCH}-unknown-linux-musl"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
