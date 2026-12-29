# Maintainer: Boris Barbulovski <bbarbulovski@gmail.com>
pkgname=('stress_solver')
pkgver='1.2.0'
pkgrel=2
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

sha512sums=("9e43172b3d8d4819905d06eae500c5c3f129ee88780a22a1690a7722ab9b9799ace884925e6c4dbe0760a04810f91efe9f8cd7f02a1ad3c616b60821ae2419fc")

build() {
    export STRESS_VERSION="$pkgver"
    cmake -DCMAKE_INSTALL_PREFIX="/usr" -DCMAKE_BUILD_TYPE=Release -DSTRESS_BUILD_TESTS=OFF -B"$pkgname-$pkgver/build" -G Ninja "$pkgname-$pkgver"
    cmake --build "$pkgname-$pkgver/build"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/$pkgname-$pkgver/build"
    install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/stress_solver/LICENSE"
}
