# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=pi-ext-lean-btw
pkgver=0.1.0
pkgrel=1
pkgdesc='/btw for the Pi coding agent: ask a side question about the session without adding it to the conversation or stopping the agent'
arch=('any')
url='https://github.com/awesamarth/pi-lean-btw'
license=('MIT')
install="${pkgname}.install"

_pi_pkgroot=/usr/share/pi/extensions
_piname=pi-lean-btw
_npmname=pi-lean-btw

source=("${_npmname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/${_npmname}-${pkgver}.tgz")
sha256sums=('f81bdd334a1cbdee1dedf5f30e54c39bc4cb5458aa1e68c926a892a311b6600d')

latestver() {
  curl -fsSL "https://registry.npmjs.org/${_npmname}/latest" | jq -r '.version'
}

package() {
  # Plain TypeScript with no build step and no runtime dependencies; its only
  # peers are host-provided Pi packages, so there is nothing to npm install.
  install -dm755 "${pkgdir}${_pi_pkgroot}"
  cp -a --no-preserve=ownership "${srcdir}/package" "${pkgdir}${_pi_pkgroot}/${_piname}"
  install -Dm644 "${srcdir}/package/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
