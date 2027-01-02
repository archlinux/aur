# The AUR package. A release fills in the numbers and sha256sums and pushes it (see the aur job in build.yml).
# Maintainer: Bohdan Shtoiko <nojustify.dev@gmail.com>
pkgname=rutawave-qt
# _release is the number of the release with its build: 0.0.7-1 has the tag v0.0.7, 0.0.7-2 the tag v0.0.7-2.
_release=0.0.7-2
pkgver=0.0.7
pkgrel=2
pkgdesc='Native Qt client for YouTube Music with a Plasma widget'
arch=(x86_64)
url='https://github.com/NoJustify/ruta-wave-qt'
license=(MIT)
depends=(glibc hicolor-icon-theme libgcc libstdc++ qt6-base qt6-declarative qt6-svg qt6-wayland qt6-webchannel qt6-webengine)
makedepends=(cmake ninja)
optdepends=('chromium: signing in; Chrome, Brave, Edge or Vivaldi work too'
            'plasma-workspace: the Plasma widget')
source=("$pkgname-$_release.tar.gz::$url/archive/refs/tags/v${_release%-1}.tar.gz")
sha256sums=('f66f333cd7eef2645b8379307b3922bd125607daca5bc82ce1efae477f03de1b')

build() {
  cmake -S "ruta-wave-qt-${_release%-1}" -B build -G Ninja -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
