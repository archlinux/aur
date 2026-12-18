# Maintainer: Agustin Carrasco <asermax@gmail.com>

_pkgname=projections
pkgname=gh-projections-bin
pkgver=0.9.0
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
sha256sums_x86_64=('d762d7266ba557735b43924e7d32fab530ea340bcb2da3fe30f04bc327dad51f')
sha256sums_aarch64=('46ec5b92f0ee713f107b560c6ab85fb9b15ec2e654cfa2d391de2ff4dae41dfd')

package() {
  cd "${_pkgname}-cli-${CARCH}-unknown-linux-musl"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
