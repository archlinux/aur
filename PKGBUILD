# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=pi-ext-lean-btw
pkgver=0.1.3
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
sha256sums=('ae260b71033dd8c61add2adf392b7a456079549808652e6153d431b31bb8ce8b')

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
