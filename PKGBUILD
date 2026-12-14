# Maintainer: jenrant <jera_aur@protonmail.com>

_pkgname=xenia-libretro
pkgname=libretro-xenia-git
pkgver=20261208.0.r11954.g7835b9e52
pkgrel=1
pkgdesc='Xbox 360 emulator core for RetroArch'
arch=('x86_64' 'aarch64')
url='https://github.com/WizzardSK/xenia-libretro'
license=('BSD-3-Clause')
groups=('libretro')
depends=('fontconfig' 'glibc>=2.35' 'libretro-core-info' 'lz4')
makedepends=('clang' 'cmake' 'git' 'lld' 'ninja' 'python')
provides=('libretro-xenia')
conflicts=('libretro-xenia')
source=("git+${url}.git#branch=libretro")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  printf '%s.r%s.g%s' \
    "$(tr -d '\n' < upstream.version | sed 's/-.*//')" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgname"
  git submodule update --init --recursive
}

build() {
  cd "$srcdir/$_pkgname"
  export CXXFLAGS="${CXXFLAGS} -Wno-error=unused-result"
  ./xenia-build.py slang
  ./xenia-build.py fetchdata
  ./xenia-build.py build --config=Release --target=xenia-libretro
}

package() {
  cd "$srcdir/$_pkgname"
  install -Dm755 build/bin/Linux/Release/xenia_edge_libretro.so \
    "$pkgdir/usr/lib/libretro/xenia_edge_libretro.so"
}
