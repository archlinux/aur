# Maintainer: Peter Justin <peter.justin@outlook.com>
pkgname=d2rloader-git
pkgver=2.0.2.r196.g222bb54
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
makedepends=(extra-cmake-modules git)
optdepends=(
  'umu-launcher: run the game through Proton'
  'steam: launch Steam accounts'
  'gamemode: run the game with GameMode'
  'breeze: Breeze widget style'
)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("${pkgname%-git}::git+https://github.com/sh4nks/d2rloader.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  local version
  version=$(sed -n 's/^set(RELEASE_SERVICE_VERSION_\(MAJOR\|MINOR\|MICRO\) "\([0-9]*\)")$/\2/p' CMakeLists.txt | paste -sd.)
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cmake -B build -S "${pkgname%-git}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "${pkgname%-git}/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
