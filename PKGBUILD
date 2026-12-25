pkgname=ww-launcher-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Wuthering Waves desktop launcher (prebuilt)"
arch=('x86_64')
url="https://github.com/timetetng/ww-launcher"
license=('MPL-2.0')
depends=('ww-manager' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=('ww-launcher')
conflicts=('ww-launcher')
options=('!strip')
source_x86_64=("${pkgname}-${pkgver}.tar.gz::https://github.com/timetetng/ww-launcher/releases/download/v0.1.0/ww-launcher-v0.1.0-x86_64-linux.tar.gz")
sha256sums_x86_64=('d9c3dd0c14bbb39e5b34048307dd265f599437382d2da4f80c610c81e020d58b')

package() {
  install -Dm755 "${srcdir}/ww-launcher" "${pkgdir}/usr/bin/ww-launcher"
  install -Dm644 "${srcdir}/ww-launcher.desktop" "${pkgdir}/usr/share/applications/ww-launcher.desktop"
  for size in 48 64 128 256; do
    install -Dm644 "${srcdir}/icons/ww-launcher-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/ww-launcher.png"
  done
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
