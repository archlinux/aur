# Maintainer: Blaadick <https://blaadick.blaadworks.org/>

pkgname="mingw-w64-libde265"
pkgver="1.1.3"
pkgrel=1
pkgdesc="Open h.265 video codec implementation (mingw-w64)"
arch=("any")
url="https://github.com/strukturag/libde265"
license=("LGPL3")
depends=("mingw-w64-crt")
makedepends=("mingw-w64-cmake")
options=("!buildflags" "staticlibs" "!strip")
source=("https://github.com/strukturag/libde265/releases/download/v$pkgver/libde265-$pkgver.tar.gz")
sha512sums=("2068396658d43f0b1a52f96d6ffc6836271cc39e0fad89ce21980445be04da2792e2191bfc49130b2c6f640c7592010594dce1d5928c9eaa7e3290cc3e4f81d8")

_architectures=("i686-w64-mingw32" "x86_64-w64-mingw32")

build() {
    cd "libde265-$pkgver"

    for _arch in ${_architectures[@]}; do
        $_arch-cmake \
            -B "build-$_arch" \
            -S . \
            -DCMAKE_BUILD_TYPE=Release \
            -DCMAKE_POLICY_VERSION_MINIMUM=3.5

        cmake --build "build-$_arch" --parallel
    done
}

package () {
    cd "libde265-$pkgver"

    for _arch in ${_architectures[@]}; do
        cmake --install "build-$_arch" --prefix "$pkgdir/usr/$_arch"
    done
}
