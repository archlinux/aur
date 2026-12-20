# Maintainer: Marek M. Marecki <marekmareckimm@interia.pl>
pkgname=rpncalcquick-git
pkgver=1.0.r3.g84d50fc
pkgrel=1
pkgdesc="RPN calculator built with Qt Quick (Git version)"
arch=('x86_64')
url="https://github.com/marek2001/RpnCalcQuick"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-5compat' 'qt6-shadertools' 'qt6-svg')

makedepends=('git' 'cmake' 'ninja')
provides=("rpncalcquick")
conflicts=("rpncalcquick")

source=("git+https://github.com/marek2001/RpnCalcQuick.git")
sha256sums=('SKIP')

pkgver() {
    cd "RpnCalcQuick"
    if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
        git describe --long --tags --abbrev=7 | sed 's/^[vV]//;s/\([^-]*-g\)/r\1/;s/-/./g'
    else
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    fi
}

build() {
    cmake -B build -S "RpnCalcQuick" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -GNinja

    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
