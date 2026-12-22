# Maintainer: storbake
pkgname=plasmaspan
pkgver=1.8.0
pkgrel=2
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
sha256sums=('5a861dbc1748725817e8613471de5751f951487c269473f8042cc33e921f6302')

build() {
  # AUR helpers may reuse a CMake cache from the previous Makefiles build.
  local -a configure_flags=()
  if [[ -f build/CMakeCache.txt ]] && ! grep -qx 'CMAKE_GENERATOR:INTERNAL=Ninja' build/CMakeCache.txt; then
    configure_flags+=(--fresh)
  fi
  cmake -S "${pkgname}-${pkgver}" -B build -G Ninja "${configure_flags[@]}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
