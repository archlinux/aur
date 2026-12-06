# Maintainer: Akira Lyu <akira.uestc@gmail.com>

_pkgname=noctalia-desktop
pkgname=${_pkgname}-git
pkgver=0.1.0.r1795.geece95e
pkgrel=1
pkgdesc='Transparent Wayland desktop icon layer for Noctalia Shell'
arch=('x86_64' 'aarch64')
url='https://github.com/AkiraLyu/noctalia-desktop'
license=('GPL-2.0-or-later')
depends=(
  'glib2'
  'glibc'
  'kwindowsystem'
  'layer-shell-qt'
  'libfm-qt'
  'libgcc'
  'libstdc++'
  'qt6-base'
  'wayland'
)
makedepends=(
  'cmake'
  'git'
  'ninja'
  'pkgconf'
  'qt6-tools'
)
optdepends=(
  'gvfs: trash monitoring and virtual/remote volume support'
  'noctalia: theme palette sync, wallpaper picker, and desktop widget avoidance'
  'qt6-translations: localized Qt standard dialog buttons and CLI help'
  'sushi: external Quick Look file previewer'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${_pkgname}::git+https://github.com/AkiraLyu/noctalia-desktop.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    local _ver
    _ver="$(sed -nE 's/^[[:space:]]*VERSION[[:space:]]+([0-9]+\.[0-9]+\.[0-9]+).*/\1/p' CMakeLists.txt | head -n1)"
    printf '%s.r%s.g%s' "${_ver:-0.1.0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

build() {
  cmake -B build -S "${_pkgname}" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_SYSCONFDIR=/etc \
    -DBUILD_TESTING=ON \
    -Wno-dev
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
