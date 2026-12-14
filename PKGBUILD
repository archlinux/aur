# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=pi-ext-lean-rewind
pkgver=0.1.0
pkgrel=1
pkgdesc='File rewind for the Pi coding agent: restores files to how they were at an earlier message in /tree'
arch=('any')
url='https://github.com/awesamarth/pi-lean-rewind'
license=('MIT')
install="${pkgname}.install"

_pi_pkgroot=/usr/share/pi/extensions
_piname=pi-lean-rewind
_npmname=pi-lean-rewind

source=("${_npmname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/${_npmname}-${pkgver}.tgz")
sha256sums=('4357a7c323d791cd154d1de29edee0cdac148efa8eb200199503984ab02e5a8a')

latestver() {
  curl -fsSL "https://registry.npmjs.org/${_npmname}/latest" | jq -r '.version'
}

package() {
  # Plain TypeScript with no build step and no runtime dependencies; its only
  # peer is the host-provided Pi package, so there is nothing to npm install.
  install -dm755 "${pkgdir}${_pi_pkgroot}"
  cp -a --no-preserve=ownership "${srcdir}/package" "${pkgdir}${_pi_pkgroot}/${_piname}"
  install -Dm644 "${srcdir}/package/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
