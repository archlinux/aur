# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: AntiApple4life <antiapple at antiapple dot net>

pkgname=eglantine-git
pkgver=0.r32104.ge86619f
pkgrel=1
pkgdesc='Nintendo Switch emulator (development branch)'
arch=('x86_64')
url='https://github.com/Eglantine-Community/Eglantine'
license=('GPL-3.0-or-later')
depends=(
  'enet'
  'ffmpeg'
  'libusb'
  'opus'
  'openssl'
  'qt6-base'
  'qt6-charts'
  'sdl3'
  'vulkan-icd-loader'
)
makedepends=(
  'boost'
  'cmake'
  'git'
  'glslang'
  'libzip'
  'lz4'
  'ninja'
  'nlohmann-json'
  'opus'
  'qt6-base'
  'qt6-charts'
  'spirv-headers'
  'spirv-tools'
  'vulkan-headers'
  'vulkan-utility-libraries'
  'xbyak'
  'zlib'
  'zstd'
)
optdepends=(
  'qt6-wayland: native Wayland support'
)
provides=('eglantine')
conflicts=('eglantine')
source=("eglantine::git+https://github.com/Eglantine-Community/Eglantine.git#branch=nx2")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/eglantine"
  printf '0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cmake -S "$srcdir/eglantine" -B "$srcdir/build" -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++
  cmake --build "$srcdir/build" --parallel
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"

  # The desktop entry uses the Eglantine icon name; the upstream install uses
  # the older Eden filename, so install an alias that matches the desktop file.
  install -Dm644 "$srcdir/eglantine/dist/dev.eden_emu.eden.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.eglantine.eglantine.svg"
}
