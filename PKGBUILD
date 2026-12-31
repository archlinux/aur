# Maintainer: Robert Fulton
pkgname=royal-game-of-ur-git
_pkgname=royal-game-of-ur
pkgver=0.2.0.r1.ga6c4418
pkgrel=1
pkgdesc='A 3D reconstruction of the Royal Game of Ur'
arch=('x86_64')
url='https://github.com/rabfulton/Royal-Game-of-Ur'
license=('MIT' 'GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-declarative' 'qt6-quick3d' 'qt6-multimedia')
makedepends=('cmake' 'ninja' 'git' 'python')
optdepends=('qt6-wayland: Wayland platform support')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
_source_ref='branch=main'
source=("${_pkgname}::git+${url}.git#${_source_ref}")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '0.1.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  local _ver="${pkgver%%pre.*}"
  _ver="${_ver%%.r*}"
  cmake -S "${srcdir}/${_pkgname}" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DUR_VERSION="${_ver}" \
    -DUR_BUILD_PACKAGES=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure --no-tests=error
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
