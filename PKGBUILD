# Maintainer:  WorMzy Tykashi <wormzy.tykashi@gmail.com>
pkgname=freeserf-git
pkgver=0.5_38_g9abc80b
pkgrel=1
pkgdesc="Opensource Settlers 1 clone (requires original game file)"
arch=('i686' 'x86_64')
url="http://jonls.dk/freeserf/"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'sdl3')
makedepends=('cmake' 'git' 'libxmp')
optdepends=('libxmp: Amiga audio playback')
conflicts=('freeserf')
provides=('freeserf')
install=freeserf.install
source=(git+"https://github.com/freeserf/freeserf.git")
md5sums=('SKIP')

pkgver() {
  cd freeserf
  git describe --tags | sed -e 's:^v::' -e 's:-:_:g'
}

build() {
  cmake -S freeserf -B build -DCMAKE_BUILD_TYPE="None" -DCMAKE_INSTALL_PREFIX="/usr/share/freeserf"
  cmake --build build --parallel
}

check() {
  ctest --test-dir build --output-on-failure --parallel
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -dm755 "${pkgdir}/usr/bin"
  ln -s /usr/share/freeserf/FreeSerf "${pkgdir}/usr/bin/freeserf"
}
