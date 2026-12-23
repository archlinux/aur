# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=xtool
pkgver=1.25.1
pkgrel=1
pkgdesc="Cross-platform Xcode replacement."
arch=('x86_64')
url="https://xtool.sh/"
license=('MIT')
depends=(
  'usbmuxd'
  'swift-bin'
  'unzip'
  'xadi'
)
makedepends=(
  'git'
  'clang'
)
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/xtool-org/$pkgname/archive/refs/tags/$pkgver.tar.gz"
)
b2sums=('c6d72120906b922510b974a998b9acd1dbf10062913af882f7e446fcd021e481c2505ee8c87e1545d2708f0acfae4a29c51c4a78bebf8b6155047d551553991d')

build() {
  cd "$pkgname-$pkgver"

  # Swift Build cannot locate swift-bin's relocated macro plugins reliably.
  # Use SwiftPM's native engine, which discovers the installed toolchain paths.
  XTOOL_VERSION="$pkgver" swift build --build-system native -c release --product xtool
}

package() {
  cd "$pkgname-$pkgver"

  # xtool.desktop
  install -Dm644 "Linux/xtool.desktop" "$pkgdir/usr/share/applications/xtool.desktop"
  # xtool.png
  install -Dm644 "Linux/xtool.png" "$pkgdir/usr/share/pixmaps/xtool.png"

  install -Dm755 ".build/release/xtool" "$pkgdir/usr/bin/xtool"

  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
