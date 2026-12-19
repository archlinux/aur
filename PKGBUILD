# Maintainer: Boris Barbulovski <bbarbulovski@gmail.com>
pkgname=('stress_solver')
pkgver='1.1.0'
pkgrel=1
options=(!debug)
pkgdesc='Structural analysis solver for CIVILSOFT Plus .DAT files.'
arch=('x86_64' 'i686' 'pentium4' 'armv7h' 'aarch64')
url='https://github.com/bokic/stress'
license=('MIT')
makedepends=('cmake' 'ninja' 'gcc')
depends=('glibc')

source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/bokic/$pkgname/archive/refs/tags/${pkgver}.tar.gz"
)

sha512sums=("ab9ea7a0c401b0eae259a4aaa6907bb0ab4c70eb83d5eec7fb6f356ec8868c3081d9b15b6e625a95b2682e18caa97b25e20716014a88d7f6bc11e79070659b32")

build() {
    export STRESS_VERSION="$pkgver"
    cmake -DCMAKE_INSTALL_PREFIX="/usr" -DCMAKE_BUILD_TYPE=Release -DSTRESS_BUILD_TESTS=OFF -B"$pkgname-$pkgver/build" -G Ninja "$pkgname-$pkgver"
    cmake --build "$pkgname-$pkgver/build"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/$pkgname-$pkgver/build"
    install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/stress_solver/LICENSE"
}
