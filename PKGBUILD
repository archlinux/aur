# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: Mr.Smith1974

pkgname=openloco
pkgver=26.12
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
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/OpenLoco/OpenLoco/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4dd74ca7f43d6b3843655727cd719feda83c504c2c0a7b90aceec0d5f561fc5b')

build() {
  local _flags=(
    -DFETCHCONTENT_QUIET=OFF
  )

  cmake -B build -S "OpenLoco-${pkgver}" -Wno-author --preset posix \
    -DCMAKE_INSTALL_PREFIX=/usr \
    "${_flags[@]}"

  cmake --build build --preset posix-release
}

check() {
  ctest --test-dir build --output-on-failure --build-config Release
}

package() {
  DESTDIR="${pkgdir}" cmake --install build --config Release
  install -D "OpenLoco-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"

  ln -s /usr/bin/OpenLoco "${pkgdir}/usr/bin/openloco"
}
