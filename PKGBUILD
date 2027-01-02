# Maintainer: mel-edo <https://github.com/mel-edo>
pkgname=fpixiv-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Fast, lightweight desktop Pixiv artwork viewer"
arch=('x86_64')
url="https://github.com/mel-edo/fpixiv"
license=('MIT')
depends=(
  'openssl'
  'libx11'
  'libxkbcommon'
  'wayland'
  'libglvnd'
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
  'SKIP'
  '1cafcbf86ff7fa74174214095e75d5f699c6895a99216fee215626fc707fec69'
)

package() {
  bsdtar -xf "${srcdir}/data.tar."* -C "${pkgdir}"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
