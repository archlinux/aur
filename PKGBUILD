# Maintainer: Oguz Kagan Eren <oguzkaganeren@gmail.com>

pkgname=8bitdo-ultimate2-linux-rs-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Native Linux desktop configurator for 8BitDo Ultimate 2 controllers (Rust + GPUI Kit)"
arch=('x86_64')
url="https://github.com/oguzkaganeren/8bitdo-ultimate2-linux-rs"
license=('GPL-3.0-or-later')
provides=('8bitdo-ultimate2-linux-rs' 'ultimate2-gpui')
conflicts=('8bitdo-ultimate2-linux-rs' 'ultimate2-gpui')
depends=(
  'desktop-file-utils'
  'fontconfig'
  'freetype2'
  'hicolor-icon-theme'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
)
install=${pkgname}.install
source=("https://github.com/oguzkaganeren/8bitdo-ultimate2-linux-rs/releases/download/v${pkgver}/8bitdo-ultimate2-linux-rs-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('765ef59335c2b90a7b43eacd0942588b70135f65e9ac65c09dfca0ef0edcbcab')

package() {
  install -Dm755 "${srcdir}/ultimate2-gpui" \
    "${pkgdir}/usr/bin/ultimate2-gpui"

  install -Dm644 "${srcdir}/ultimate2-gpui.desktop" \
    "${pkgdir}/usr/share/applications/ultimate2-gpui.desktop"

  install -Dm644 "${srcdir}/99-8bitdo-ultimate2.rules" \
    "${pkgdir}/usr/lib/udev/rules.d/99-8bitdo-ultimate2.rules"

  install -Dm644 "${srcdir}/icons/32x32.png" \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/ultimate2-gpui.png"

  install -Dm644 "${srcdir}/icons/64x64.png" \
    "${pkgdir}/usr/share/icons/hicolor/64x64/apps/ultimate2-gpui.png"

  install -Dm644 "${srcdir}/icons/128x128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/ultimate2-gpui.png"

  install -Dm644 "${srcdir}/icons/256x256.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/ultimate2-gpui.png"

  install -Dm644 "${srcdir}/icons/ultimate2-gpui.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/ultimate2-gpui.svg"
}
