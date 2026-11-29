# Maintainer: Alex Indigo <ai at aegis dot one>

pkgname=qt6-configqml
_projname=configqml
pkgver=0.5.6
pkgrel=1
pkgdesc="Layered configuration for Qt and QML"
arch=('x86_64')
url="https://github.com/alexindigo/configqml"
license=('LGPL-3.0-or-later')
depends=('qt6-base>=6.12' 'qt6-declarative>=6.12' 'libgcc' 'libstdc++' 'glibc')
makedepends=('cmake')
provides=("qt6-configqml=${pkgver}")
conflicts=('qt6-configqml-git')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9138579c904652c040f049f10320e2e6c0fab6ab3ee9babde3dfba3da233d2d6')

build() {
    cmake -B build -S "${srcdir}/${_projname}-${pkgver}" -G "Unix Makefiles" \
        -DCMAKE_BUILD_TYPE=Release \
        -DBUILD_TESTING=OFF \
        -DCMAKE_SKIP_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build --parallel 4
}

package() {
    local _qtver
    # Source metadata resolves build prerequisites; the binary must match the
    # private ABI CMake actually selected, even after a Qt patch upgrade.
    _qtver=$(sed -n 's/^Core=//p' build/configqml-qt-build.txt) || return 1
    if [[ ! $_qtver =~ ^6\.[0-9]+\.[0-9]+$ ]]; then
        printf 'Invalid ConfigQml Qt build version: %s\n' "$_qtver" >&2
        return 1
    fi
    depends[0]="qt6-base=${_qtver}"
    depends[1]="qt6-declarative=${_qtver}"
    DESTDIR="${pkgdir}" cmake --install build
}
