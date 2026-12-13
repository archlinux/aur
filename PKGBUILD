# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix

pkgname=openloco-git
pkgver=26.12.r2.g4333159ab
pkgrel=1
pkgdesc="An open source re-implementation of Chris Sawyer's Locomotion"
arch=(x86_64)
url="https://github.com/OpenLoco/OpenLoco"
license=(MIT)
depends=(
    fmt
    glibc
    hicolor-icon-theme
    libgcc
    libpng
    libstdc++
    onetbb
    openal
    sdl3
    yaml-cpp
    )
makedepends=(
    cmake
    git
    gtest
    ninja
    )
optdepends=(
    'libpipewire: audio output'
    'libpulse: audio output'
    )
provides=(openloco)
conflicts=(openloco)
source=("git+https://github.com/openloco/openloco.git")
sha256sums=('SKIP')

pkgver() {
  cd openloco
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  local _flags=(
    -DFETCHCONTENT_QUIET=OFF
  )

  cmake -B build -S "openloco" -Wno-author --preset posix \
    -DCMAKE_INSTALL_PREFIX=/usr \
    "${_flags[@]}"

  cmake --build build --preset posix-release
}

check() {
  ctest --test-dir build --output-on-failure --build-config Release
}

package() {
  DESTDIR="${pkgdir}" cmake --install build --config Release
  install -D "openloco/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"

  ln -s /usr/bin/OpenLoco "${pkgdir}/usr/bin/openloco"
}
