# Maintainer: levinion <levinnion@gmail.com>

pkgname=ura
pkgver=0.4.0
pkgrel=1
pkgdesc="Minimalist Wayland compositor built on wlroots, Hierro Vulkan renderer, and QuickJS-NG"
arch=('x86_64' 'aarch64')
url="https://github.com/levinion/ura"
license=('GPL-3.0-or-later')
depends=('wlroots0.20' 'wayland' 'libxkbcommon' 'libinput' 'mesa' 'libdrm' 'pixman' 'vulkan-icd-loader' 'spdlog')
makedepends=('cmake' 'ninja' 'git' 'pkgconf' 'wayland-protocols' 'vulkan-headers' 'glaze' 'glm')
optdepends=('foot: default terminal in init.js' 'git: install and upgrade plugins via ura plugin' 'typescript: compile TypeScript plugins via ura plugin install')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a148cd3cc38a860905e689ff25033fa677ff91a832298eb320ffe2386886e931')

build() {
  cmake -B build -S "$pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_SYSCONFDIR=/etc \
    -DURA_BUILD_TESTS=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
