# Maintainer : luke@coldmail.xyz

pkgname=openmw-physics-git
pkgver=0.51.0.r37915.gca83967300
pkgrel=2
pkgdesc="OpenMW 0.51 with cloth and character physics"
arch=('x86_64' 'aarch64')
url="https://github.com/lukerb52/openmw"
license=('GPL-3.0-or-later' 'MIT' 'custom')
depends=('openal' 'openscenegraph' 'mygui' 'bullet-dp' 'qt6-base' 'qt6-svg' 'qt6-tools' 'qt6-declarative' 'ffmpeg' 'sdl2' 'unshield' 'libxt' 'boost-libs' 'luajit' 'recastnavigation' 'yaml-cpp' 'sqlite')
makedepends=('git' 'cmake' 'ninja' 'boost' 'debugedit')
conflicts=('openmw' 'openmw-git' 'openmw-physics')
provides=('openmw' 'openmw-physics')
source=("openmw-physics::git+https://github.com/lukerb52/openmw.git#branch=openmw-0.51-physics")
sha1sums=('SKIP')
options=(debug strip)

pkgver() {
  cd "$srcdir/openmw-physics"
  printf '0.51.0.r%s.g%s' \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

build() {
  cmake \
    -G Ninja \
    -B _build \
    -S "${srcdir}/openmw-physics" \
    -D CMAKE_INSTALL_PREFIX=/usr \
    -D CMAKE_BUILD_TYPE=RelWithDebInfo \
    -D OPENMW_USE_SYSTEM_RECASTNAVIGATION=ON \
    -D OPENMW_USE_SYSTEM_MYGUI=ON \
    -D OPENMW_LTO_BUILD=OFF \
    -D LICDIR=/usr/share/licenses/${pkgname}

  ninja -C _build -j6
}

package() {
  DESTDIR="$pkgdir" cmake --install _build

  install -Dm644 \
    "${srcdir}/openmw-physics/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
