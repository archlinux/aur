# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=luch
pkgver=0.3.1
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
sha256sums=('958bc2d108d16d7d03e4c62412b82ea5b212e0340cdbeec3152320ef7bcdbf4e')

build() {
    cmake -B build -S "${srcdir}/${pkgname}-${pkgver}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
