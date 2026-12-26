# Maintainer: Groctel <aur@taxorubio.com>
# shellcheck disable=SC1091,SC2034,SC2154,SC2164


pkgname=earcut.hpp
pkgver=3.2.5
pkgrel=1
pkgdesc="Fast, header-only polygon triangulation"

arch=("x86_64")
license=("ISC")
url="https://github.com/mapbox/earcut.hpp"

source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha512sums=('f38bedb520e2f467286acfe39f3b0201f66f82790961f4d3a055a6c48eda9a1b440583ebc1a548b36919eb2a0523c770d6187cefc00a7dd3d8b2d3a6114f37a3')

makedepends=("cmake")

build() {
    cd "$srcdir/$pkgname-$pkgver"
    cmake -B build -DCMAKE_BUILD_TYPE=Release
    cmake --build build -j
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    ./build/tests
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm644 include/mapbox/earcut.hpp "$pkgdir/include/mapbox/earcut.hpp"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
