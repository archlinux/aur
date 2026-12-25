# Maintainer: Hakan Erduman <hakan at erduman dot de>
pkgname=xfce4-hamster-plugin
pkgver=1.18
pkgrel=1
pkgdesc="A recreation of the gnome-shell hamster extension as a xfce4 panel plugin."
url="https://github.com/projecthamster/${pkgname}"
arch=('x86_64' 'aarch64')
license=('GPL-2.0-or-later')
depends=('xfce4-panel')
optdepends=('hamster-time-tracker: time tracking backend')
makedepends=('cmake' 'gettext' 'glib2-devel' 'intltool' 'pkgconf'
             'libxfce4ui' 'libxfce4util' 'xfce4-panel' 'xfconf')
source=("https://github.com/projecthamster/${pkgname}/archive/v${pkgver}.tar.gz")
sha256sums=('b2c804dc0283311710f79d078c229e8cfe6e2ac97a52268b366f66e3a31c18c6')

build() {
  cmake -S "${pkgname}-${pkgver}" -B build \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
