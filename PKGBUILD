# Maintainer: SlobCoder <slobcoder@slobcompany.com>
pkgname=xpad-kk3-dkms
pkgver=0.1.0
pkgrel=1
pkgdesc="Patched Linux xpad DKMS driver fixing GuliKit KK3 Max wired USB phantom inputs"
arch=('any')
url="https://github.com/SlobCoder/xpad-kk3-dkms"
license=('GPL-2.0-or-later')
depends=('dkms')
provides=('xpad-dkms')
conflicts=('xpad-dkms' 'xpad-noone-dkms')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('65c30446f564faa4f970c6e117f0dbebca5b51a58013dbaf01da93d6256b4768')

package() {
  local src="${srcdir}/${pkgname}-${pkgver}"
  local dest="${pkgdir}/usr/src/xpad-kk3-${pkgver}"

  install -Dm644 "${src}/xpad.c" "${dest}/xpad.c"
  install -Dm644 "${src}/Kbuild" "${dest}/Kbuild"
  install -Dm644 "${src}/Makefile" "${dest}/Makefile"
  install -Dm644 "${src}/dkms.conf" "${dest}/dkms.conf"
  install -Dm644 "${src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
