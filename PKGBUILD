# Maintainer: Zhen Ju (crystaldust) <crystaldust@users.noreply.github.com>

pkgname=fcitx5-sogou-wayland-fix
pkgver=0.1.0
pkgrel=1
pkgdesc='Fcitx 5 module addon fixing Sogou Input paired Chinese punctuation selection/overwrite on Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/crystaldust/fcitx5-sogou-wayland-fix'
license=('MIT')
depends=(
  'fcitx5'
  'wayland'
  'gcc-libs'
  'glibc'
)
optdepends=(
  'fcitx5-sogou: Sogou Pinyin input method for Fcitx 5'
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
  '65032bfe7b7ccaaa1feccfb66a78c99e05ee4c260c7d0b66a6052528c4ecadba'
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
