# Maintainer: Peter Justin <peter.justin@outlook.com>
pkgname=d2rloader
pkgver=2.0.1
pkgrel=1
pkgdesc='Launch and manage several Diablo II: Resurrected accounts'
arch=('x86_64')
url='https://github.com/sh4nks/d2rloader'
license=('MIT')
depends=(
  gcc-libs
  glibc
  hicolor-icon-theme
  kcolorscheme
  kconfig
  kcoreaddons
  ki18n
  kiconthemes
  kirigami
  kirigami-addons
  knotifications
  libxcb
  qqc2-desktop-style
  qt6-base
  qt6-declarative
)
makedepends=(extra-cmake-modules)
optdepends=(
  'umu-launcher: run the game through Proton'
  'steam: launch Steam accounts'
  'gamemode: run the game with GameMode'
  'breeze: Breeze widget style'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/sh4nks/d2rloader/archive/v$pkgver.tar.gz")
sha256sums=('2569571264ed417f4460ec1d9e6cc0ec594904cdc816130771b31d633d80b11e')

build() {
  cmake -B build -S d2rloader-$pkgver \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 d2rloader-$pkgver/LICENSE.md -t "$pkgdir/usr/share/licenses/$pkgname"
}
