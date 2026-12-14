# Maintainer: Oguz Kaganer Eren <oguzkaganeren@gmail.com>

pkgname=openrgb-ruler
pkgver=3.1.0
pkgrel=1
pkgdesc="GUI for automated RGB lighting control rules via OpenRGB (Rust + GPUI Kit)"
arch=('x86_64')
url="https://github.com/oguzkaganeren/openrgb-ruler"
license=('GPL3')
depends=(
  'dbus'
  'desktop-file-utils'
  'fontconfig'
  'freetype2'
  'hicolor-icon-theme'
  'libxkbcommon'
  'openrgb'
)
install=${pkgname}.install
source=("https://github.com/oguzkaganeren/openrgb-ruler/releases/download/v${pkgver}/openrgb-ruler-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('e60e6aad62a2de77cc7e0ed3de2503f8fbce3f6a8ba6ca019bcc44f4c2e6058a')

package() {
  install -Dm755 "${srcdir}/openrgb-ruler" \
    "${pkgdir}/usr/bin/openrgb-ruler"

  install -Dm644 "${srcdir}/openrgb-ruler.desktop" \
    "${pkgdir}/usr/share/applications/openrgb-ruler.desktop"

  install -Dm644 "${srcdir}/icons/32x32.png" \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/openrgb-ruler.png"

  install -Dm644 "${srcdir}/icons/64x64.png" \
    "${pkgdir}/usr/share/icons/hicolor/64x64/apps/openrgb-ruler.png"

  install -Dm644 "${srcdir}/icons/128x128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/openrgb-ruler.png"

  install -Dm644 "${srcdir}/icons/icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/openrgb-ruler.png"
}
