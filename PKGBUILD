# Maintainer: Agustin Carrasco <asermax@gmail.com>

_pkgname=projections
pkgname=gh-projections-bin
pkgver=0.13.0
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
sha256sums_x86_64=('116cc60db0ba78955a2d063527b7f87d08c27c86c72edcd0c90ba262f3601c76')
sha256sums_aarch64=('e2e2045eaf4d032dd65bd354886186a1c0ba5afc8182d66f2a09bfe3f8b38672')

package() {
  cd "${_pkgname}-cli-${CARCH}-unknown-linux-musl"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
