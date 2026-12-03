# Maintainer: Your Name <you@example.com>
# Contributor: ArcaneNibble <https://github.com/ArcaneNibble>

pkgname=firefox-extension-awawausb
pkgver=0.2
pkgrel=1
pkgdesc='WebUSB API for Firefox via a native-messaging host'
arch=('any')
url='https://github.com/ArcaneNibble/awawausb'
license=(0BSD)
depends=('firefox' 'awawausb-server-bin')
# Mozilla-signed XPI from the release (installs in stock Firefox); the same
# artifact is on AMO as "awawausb". LICENCE/README pin at tag v0.2 (note the
# 'v' prefix in upstream tags).
source=("${pkgname}-${pkgver}.xpi::https://github.com/ArcaneNibble/awawausb/releases/download/v${pkgver}/awawausb-signed-${pkgver}.xpi"
        "LICENSE::https://raw.githubusercontent.com/ArcaneNibble/awawausb/v${pkgver}/LICENSE")
sha256sums=('59d0e0648c16dd01d972ebeaac6854fd300b41b2dd5f15f4cd9bacbac4649950'
            'f40316e9024f9bfb3f03bf39673e81cb77861aa998b45b109407ede67735515d')

package() {
  # Firefox scans its distribution/extensions dir at startup; the file must be
  # named by the extension's ID (see browser_specific_settings.gecko.id in the
  # XPI's manifest.json).
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}.xpi" \
    "${pkgdir}/usr/lib/firefox/distribution/extensions/awawausb@arcanenibble.com.xpi"

  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
