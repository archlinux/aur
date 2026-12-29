# Maintainer: Agustin Carrasco <asermax@gmail.com>

_pkgname=projections
pkgname=gh-projections-bin
pkgver=0.14.0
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
sha256sums_x86_64=('cc6fda0bc929e1de8709392de65998f88e4bbb737a7f8b799582ac509b4ddb38')
sha256sums_aarch64=('e8b873a6eed62887a51ebec1baa1eb530ed5171b04ae3467665826fc3f3673c2')

package() {
  cd "${_pkgname}-cli-${CARCH}-unknown-linux-musl"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
