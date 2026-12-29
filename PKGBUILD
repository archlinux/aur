# Maintainer: Boris Barbulovski <bbarbulovski@gmail.com>
pkgname=('stress_solver')
pkgver='1.2.0'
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

sha512sums=("d94ee2afb75701d05514687424621db430ce5f6f3b703c16427d6623ff96e08cb1325544cef398f2aad2b66f55dfb8e6b515a7324350665ef338c8c0758e45dc")

build() {
    export STRESS_VERSION="$pkgver"
    cmake -DCMAKE_INSTALL_PREFIX="/usr" -DCMAKE_BUILD_TYPE=Release -DSTRESS_BUILD_TESTS=OFF -B"$pkgname-$pkgver/build" -G Ninja "$pkgname-$pkgver"
    cmake --build "$pkgname-$pkgver/build"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/$pkgname-$pkgver/build"
    install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/stress_solver/LICENSE"
}
