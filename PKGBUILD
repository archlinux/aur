# Maintainer: Bohdan Shtoiko <nojustify.dev@gmail.com>
pkgname=rutawave-qt
pkgver=0.0.4
pkgrel=1
pkgdesc='Native Qt client for YouTube Music with a Plasma widget'
arch=(x86_64)
url='https://github.com/NoJustify/ruta-wave-qt'
license=(MIT)
depends=(glibc hicolor-icon-theme libgcc libstdc++ qt6-base qt6-declarative qt6-svg qt6-wayland qt6-webchannel qt6-webengine)
makedepends=(cmake ninja)
optdepends=('chromium: signing in; Chrome, Brave, Edge or Vivaldi work too'
            'plasma-workspace: the Plasma widget')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8d1534532ceffe36246cd605b4933913de895ff64e6c54d34d3f7f25b79fd99c')

build() {
  cmake -S "ruta-wave-qt-$pkgver" -B build -G Ninja -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
