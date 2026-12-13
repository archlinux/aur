# Maintainer: osch <oliver@luced.de>
pkgname=exiflite
pkgver=0.0.1
pkgrel=1
pkgdesc="Fast read-only C99 metadata reader that reports a small set of tags exactly as exiftool does"
arch=('x86_64' 'aarch64')
url="https://github.com/blitzview-org/exiflite"
license=('Artistic-1.0-Perl OR GPL-1.0-or-later')
depends=('glibc' 'zlib')
makedepends=('git' 'cmake' 'ninja')
provides=('libexiflite.so')
# git source instead of a tarball: the build identity comes from git describe
source=("$pkgname::git+https://github.com/blitzview-org/exiflite.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
    cmake -S "$pkgname" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_SHARED_LIBS=ON \
        -DEXIFLITE_BUILD_EXAMPLES=OFF
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
