# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=luch
pkgver=0.3.0
pkgrel=1
pkgdesc="Link router for Linux/Wayland - pick which browser opens a URL"
arch=('x86_64' 'aarch64')
url="https://github.com/atmosphera-dev/luch"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'layer-shell-qt' 'qt6-xdgiconqml'
         'qt6-wayland' 'libseccomp' 'hicolor-icon-theme')
makedepends=('cmake' 'extra-cmake-modules' 'wayland-protocols')
optdepends=('wl-clipboard: Ctrl+C copy survives the popup exiting')
conflicts=('luch-git')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('65fc01d74062e5e694829b9d3ed2a72111f79041c13eefe6df2b1e6fd40144b0')

build() {
    cmake -B build -S "${srcdir}/${pkgname}-${pkgver}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
