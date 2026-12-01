# Maintainer: James Churchill <pelrun@gmail.com>
# Contributor: Steven Nyman <https://github.com/stevennyman/webbt>

pkgname=firefox-extension-webbt
pkgver=0.6.0
pkgrel=1
pkgdesc='Web Bluetooth API polyfill for Firefox (extension webbt@ff, system-wide install)'
arch=('any')
url='https://github.com/stevennyman/webbt'
license=(MIT)
depends=('firefox' 'webbt-server-bin')
# XPI from the upstream GitHub release (also available on AMO:
# https://addons.mozilla.org/firefox/addon/webbt/).
# Release tag is the bare version (no 'v' prefix).
source=("webbt-${pkgver}.xpi::https://github.com/stevennyman/webbt/releases/download/${pkgver}/webbt-${pkgver}.xpi")
sha256sums=('dbcef04489ca67b0d54d9601b8b639cb84f7a54a98b27e21668b65082a3ea166')

package() {
  # Firefox scans its distribution/extensions dir at startup; the file must be
  # named by the extension's ID (see browser_specific_settings.gecko.id in the
  # XPI's manifest.json).
  install -Dm644 "${srcdir}/webbt-${pkgver}.xpi" \
    "${pkgdir}/usr/lib/firefox/distribution/extensions/webbt@ff.xpi"
}
