# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Timothy Redaelli <timothy.redaelli@gmail.com>

pkgname=lichii-git
pkgver=0.r32899.g0d1788a
pkgrel=1
pkgdesc='VERY experimental Nintendo Switch 2 emulator'
arch=('x86_64')
url='https://github.com/zortos293/Lichii'
license=('GPL-3.0-or-later' 'MIT OR Apache-2.0' 'BSD-3-Clause')
depends=(
  'boost-libs'
  'brotli'
  'cubeb'
  'enet'
  'ffmpeg'
  'fmt'
  'libusb'
  'lz4'
  'openssl'
  'qt6-base'
  'sdl3'
  'vulkan-icd-loader'
)
makedepends=(
  'boost'
  'cargo'
  'cmake'
  'git'
  'glslang'
  'ninja'
  'nlohmann-json'
  'spirv-headers'
  'xbyak'
  'zlib'
)
optdepends=(
  'qt6-wayland: native Wayland support'
)
provides=('lichii')
conflicts=('lichii')
source=("lichii::git+https://github.com/zortos293/Lichii.git#branch=nx2"
        'renhdrum-libdir.patch')
sha256sums=('SKIP'
            '7e4e60f128bd2e39210151c49e5d9e8c258fce9564be9eb0b5e3e9ddd84ae823')

pkgver() {
  cd "$srcdir/lichii"
  printf '0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  patch -d "$srcdir/lichii" -Np1 -i "$srcdir/renhdrum-libdir.patch"
}

build() {
  cmake -S "$srcdir/lichii" -B "$srcdir/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DENABLE_QT=ON \
    -DENABLE_UPDATE_CHECKER=OFF \
    -DYUZU_CMD=OFF \
    -DYUZU_ROOM=OFF \
    -DYUZU_USE_BUNDLED_QT=OFF \
    -DYUZU_USE_BUNDLED_SDL3=OFF \
    -DYUZU_USE_BUNDLED_FFMPEG=OFF \
    -DYUZU_TESTS=OFF \
    -DBUILD_TESTING=OFF \
    -DENABLE_WERROR=OFF \
    -DVulkanHeaders_FORCE_BUNDLED=ON \
    -DVulkanUtilityLibraries_FORCE_BUNDLED=ON
  cmake --build "$srcdir/build" --parallel
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/licenses/renhdrum" "$pkgdir/usr/share/licenses/$pkgname/renhdrum"
}
