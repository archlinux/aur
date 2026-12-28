# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=xtool
pkgver=1.27.0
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
b2sums=('be7ec3a8eca4e6c1476744de5bea4485372d8f9f518249768e5989ef09190502407f12dc7cb04f1e0ba22d3db9b85d1b53ad3c766983fd596f9d54ff5731cd2d')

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
