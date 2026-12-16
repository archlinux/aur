# Maintainer: levinion <levinnion@gmail.com>

pkgname=ura-git
pkgver=0.4.0.r0.g0000000
pkgrel=1
pkgdesc="Minimalist Wayland compositor built on wlroots, Hierro Vulkan renderer, and QuickJS-NG"
arch=('x86_64' 'aarch64')
url="https://github.com/levinion/ura"
license=('GPL-3.0-or-later')
provides=('ura')
conflicts=('ura')
depends=('wlroots0.20' 'wayland' 'libxkbcommon' 'libinput' 'mesa' 'libdrm' 'pixman' 'vulkan-icd-loader' 'spdlog')
makedepends=('cmake' 'ninja' 'git' 'pkgconf' 'wayland-protocols' 'vulkan-headers' 'glaze' 'glm')
optdepends=('foot: default terminal in init.js' 'git: install and upgrade plugins via ura plugin' 'typescript: compile TypeScript plugins via ura plugin install')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  ( set -o pipefail; git describe --long --tags --abbrev=7 2>/dev/null \
      | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ) \
    || printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cmake -B build -S "$srcdir/$pkgname" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_SYSCONFDIR=/etc \
    -DURA_BUILD_TESTS=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
