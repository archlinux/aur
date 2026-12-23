# Maintainer: storbake
pkgname=plasmaspan
pkgver=1.9.1
pkgrel=1
pkgdesc="Span one wallpaper across multiple monitors on KDE Plasma"
url="https://github.com/kstorbakken/plasmaspan"
license=('GPL-3.0-only')
arch=('x86_64')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'kconfig'
  'kconfigwidgets'
  'qt6-base'
  'qt6-imageformats'
  'qt6-svg'
  'qt6-wayland'
)
makedepends=('cmake' 'extra-cmake-modules' 'ninja')
conflicts=('wallpaper_splitter')
replaces=('wallpaper_splitter')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('987ee18388ff2d55dbbdcde340ba35995878418722cb90173e1eba18ed235e1d')

build() {
  cmake -S "${pkgname}-${pkgver}" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
