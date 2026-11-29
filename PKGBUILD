# Maintainer: marlonn <marlonn.dev@proton.me>
pkgname=carafe
pkgver=0.2.3
pkgrel=1
pkgdesc='A KDE Plasma-native game launcher for Windows games via Proton/UMU'
arch=('x86_64')
url="https://github.com/SlowNicoFish/${pkgname}"
license=('MIT')
depends=(
  'qt6-base'
  'qt6-declarative'
  'kirigami'
  'kcoreaddons'
  'umu-launcher'
)

makedepends=(
  'cmake'
  'extra-cmake-modules'
  'ninja'
  'clang'
)

optdepends=(
  'kwallet: secure SteamGridDB API key storage'
  'icoutils: extract icons from Windows executables'
  'xdg-desktop-portal-kde: desktop file and folder dialogs'
)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/SlowNicoFish/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7c00075ccfafe3a368622ce2addbda275d4f064aa3e0123bfd7517ef56ff20b8')
build() {
  cmake -S "$srcdir/${pkgname}-${pkgver}" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=clang \
    -DCMAKE_CXX_COMPILER=clang++ \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build --parallel
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  ls
  install -Dm644 "$srcdir/${pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
