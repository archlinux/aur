pkgname=ww-launcher-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Wuthering Waves desktop launcher (prebuilt)"
arch=('x86_64')
url="https://github.com/timetetng/ww-launcher"
license=('MPL-2.0')
depends=('ww-manager' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=('ww-launcher')
conflicts=('ww-launcher')
options=('!debug')
source_x86_64=("${pkgname}-${pkgver}.tar.gz::https://github.com/timetetng/ww-launcher/releases/download/v0.2.2/ww-launcher-v0.2.2-x86_64-linux.tar.gz")
sha256sums_x86_64=('b4121b6a6db453a7b50e28ec2415262ffa28791e30beb32d055c2df4567b9f0e')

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
