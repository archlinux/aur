# Maintainer: mel-edo <https://github.com/mel-edo>
pkgname=fpixiv-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="Fast, lightweight desktop Pixiv artwork viewer"
arch=('x86_64')
url="https://github.com/mel-edo/fpixiv"
license=('MIT')
depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'dbus'
  'hicolor-icon-theme'
)
provides=('fpixiv')
conflicts=('fpixiv')
options=('!strip')
source=(
  "${pkgname}-${pkgver}.deb::https://github.com/mel-edo/fpixiv/releases/download/v${pkgver}/fpixiv_${pkgver}_amd64.deb"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/mel-edo/fpixiv/v${pkgver}/LICENSE"
)
sha256sums=(
  '16aee2d6aa2be8cd46abd975d3ed995b78ca22fa4ddc3b49e2dfb7c0dcab5972'
  '1cafcbf86ff7fa74174214095e75d5f699c6895a99216fee215626fc707fec69'
)

package() {
  bsdtar -xf "${srcdir}/data.tar."* -C "${pkgdir}"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
