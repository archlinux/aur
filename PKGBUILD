# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=qt6-topqml
_projname=topqml
pkgver=0.3.0
pkgrel=1
pkgdesc="Qt6/QML module: system monitoring collectors (btop-derived) with QML bindings"
options=(!debug)
arch=('x86_64' 'aarch64')
url="https://github.com/alexindigo/topqml"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base>=6.9' 'qt6-declarative>=6.9')
makedepends=('cmake')
provides=()
conflicts=('qt6-topqml-git')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('5d6176650633e4859809376036fc92a8cea61281a9f14ddf9665ea485d7a528b')

build() {
    cmake -B build -S "${srcdir}/${_projname}-${pkgver}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DBUILD_SHARED_LIBS=ON \
        -DBUILD_TESTING=OFF \
        -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
    install -Dm644 "${_projname}-${pkgver}/THIRD-PARTY-NOTICES" \
        "$pkgdir/usr/share/doc/$pkgname/THIRD-PARTY-NOTICES"
}
