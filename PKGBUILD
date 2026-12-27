# Contributor: Dylon Edwards <deltaecho at archlinux dot us>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: haawda
# Maintainer: eDgar <edgar `not@` openmail cc>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=TetGen
pkgname=${_name,,}
pkgver=1.6.3
pkgrel=1
pkgdesc='A Quality Tetrahedral Mesh Generator and a 3D Delaunay Triangulator'
arch=('x86_64')
url="https://codeberg.org/$_name/$_name"
license=('AGPL-3.0-only')
depends=('glibc'
         'libgcc'
         'libstdc++')
makedepends=('cmake'
             'git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "git+https://codeberg.org/$_name/${_name}Tests.git#commit=a265044be07059da908e50bb8312a108fe2ce542")
sha256sums=('e0cba97bdbcbf8663c40fbce17be5dce37efbd06eae4fd73df7e07dea2cf57f8'
            'fe0718556c46bc52c5d7bae6ee230e7382809052c5f3f8b3fe44e706e7cdca17')

prepare() {
  cd "$pkgname"
  # Build libtet as a shared library
  sed -i 's/add_library(tet STATIC/add_library(tet SHARED/' CMakeLists.txt
  # Install the shared library
  sed -i 's/ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}/LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}/' CMakeLists.txt
}

build() {
  cd "$pkgname"
  local _cmake_options=(-DCMAKE_INSTALL_PREFIX=/usr
                        -DCMAKE_BUILD_TYPE=None
                        -DTETGEN_ENABLE_TESTING=ON
                        -DTESTFILES_REPO="$srcdir/${_name}Tests"
                        -DTESTFILES_BRANCH=makepkg
                        -Wno-dev)
  cmake -S . -B build "${_cmake_options[@]}"
  cmake --build build
}

check() {
  cd "$pkgname"
  ctest --test-dir build --output-on-failure
}

package() {
  cd "$pkgname"
  DESTDIR="$pkgdir" cmake --install build
}
