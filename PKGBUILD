pkgname=ww-launcher-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Wuthering Waves desktop launcher (prebuilt)"
arch=('x86_64')
url="https://github.com/timetetng/ww-launcher"
license=('MPL-2.0')
depends=('ww-manager' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=('ww-launcher')
conflicts=('ww-launcher')
options=('!debug')
source_x86_64=("${pkgname}-${pkgver}.tar.gz::https://github.com/timetetng/ww-launcher/releases/download/v0.2.1/ww-launcher-v0.2.1-x86_64-linux.tar.gz")
sha256sums_x86_64=('6790c9d87b0d01dc7141ab3d8a6e12489c8d7066bbbc5329197c6c6094925304')

package() {
  install -Dm755 "${srcdir}/ww-launcher" "${pkgdir}/usr/bin/ww-launcher"
  install -d "${pkgdir}/usr/share/ww-launcher"
  cp -r "${srcdir}/assets" "${pkgdir}/usr/share/ww-launcher/"
  install -Dm644 "${srcdir}/ww-launcher.desktop" "${pkgdir}/usr/share/applications/ww-launcher.desktop"
  for size in 48 64 128 256; do
    install -Dm644 "${srcdir}/icons/ww-launcher-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/ww-launcher.png"
  done
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
