pkgname=attack-shark-linux
pkgver=2.2
pkgrel=1
pkgdesc="Attack Shark mouse configuration utility for Linux"
arch=('x86_64')
url="https://github.com/iago-fragnan/attack-shark-linux"
license=('GPL3')
depends=(
    'qt6-base'
    'systemd'
    'libusb'
)
makedepends=('cmake')
provides=('attackshark-x11')
conflicts=('attackshark-x11')
replaces=('attackshark-x11')
source=(
    "$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=('fbd691fbc6139d696af2a8bb165035f3ac9c5b449c38675ed9b1ff001d59300d')

build() {
    cd "$srcdir/$pkgname-$pkgver"

    cmake -B build \
          -S . \
          -DCMAKE_BUILD_TYPE=Release

    cmake --build build
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    DESTDIR="$pkgdir" cmake --install build
}
