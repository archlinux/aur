# Maintainer: Zhen Ju (crystaldust) <crystaldust@users.noreply.github.com>

pkgname=fcitx5-sogou-wayland-fix
pkgver=0.2.0
pkgrel=1
pkgdesc='Wayland & Hyprland fixes for Fcitx 5 Sogou Input (punctuation & panel drag/pos)'
arch=('x86_64' 'aarch64')
url='https://github.com/crystaldust/fcitx5-sogou-wayland-fix'
license=('MIT')
depends=(
  'bash'
  'fcitx5'
  'wayland'
  'gcc-libs'
  'glibc'
)
optdepends=(
  'fcitx5-sogou: Sogou Pinyin input method for Fcitx 5'
  'hyprland: Wayland compositor IPC for Sogou XWayland panel placement & drag'
)
makedepends=(
  'cmake'
  'pkgconf'
)
install="$pkgname.install"
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=(
  'e569a9afb9c4e6d59e14fa37671f2a9b0f8e0d0f88e30d351d700ff201b38631'
)

build() {
  cmake -S "${srcdir}/${pkgname}-${pkgver}" -B "${srcdir}/build" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTS=ON
  cmake --build "${srcdir}/build"
}

check() {
  ctest --test-dir "${srcdir}/build" --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"
}
