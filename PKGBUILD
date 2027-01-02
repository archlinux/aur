# Maintainer: Peter Justin <peter.justin@outlook.com>
pkgname=d2rloader
pkgver=2.0.2
pkgrel=2
pkgdesc='Launch and manage several Diablo II: Resurrected accounts'
arch=('x86_64')
url='https://github.com/sh4nks/d2rloader'
license=('MIT')
depends=(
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
  libstdc++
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
sha256sums=('0dec5ba48a023d2cd597e596adabbf1902c8fdd4392979f1952b83a032e97c6e')

build() {
  cmake -B build -S d2rloader-$pkgver \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 d2rloader-$pkgver/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
