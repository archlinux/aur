# Maintainer: Fikri Muhammad Iqbal <fikri.miqbal23@gmail.com>

pkgname=nui-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Free and Open Source NATS management GUI."
arch=('x86_64')
url="https://natsnui.app/"
license=('Unlicense')

depends=(
  webkit2gtk-4.1
  gtk3
)

source=(
  "nui-${pkgver}::https://github.com/nats-nui/nui/releases/download/v${pkgver}/linux-amd64-nui-app"
  "nui.desktop"
  "appicon.png"
)

sha256sums=('50c94bff7ab5da10ca8f3ebef8553544b6304cbf201ab8e0a811f430f70fb02b'
            '07066302a59c1497d0d52fcafcf340b3d48f481a52c1e06a84fa328bc2945118'
            'd6ad5ba8a51b0e180a39b1e2e7bb8c3fb6fca11859b11b8dbc68090d88440824')

package() {
  install -Dm755 "$srcdir/nui-${pkgver}" "$pkgdir/usr/bin/nui"
  install -Dm644 "$srcdir/nui.desktop" "$pkgdir/usr/share/applications/nui.desktop"
  install -Dm644 "$srcdir/appicon.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/nui.png"
}
