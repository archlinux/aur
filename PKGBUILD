# Maintainer: lucinhu <lucinhu@qq.com>
pkgname=nano-j2me
pkgver=0.6.0
pkgrel=1
pkgdesc="J2ME (CLDC 1.1 / MIDP 2.0) runtime and desktop emulator client"
arch=('x86_64' 'aarch64')
url="https://github.com/lucinhu/nano_j2me"
license=('MIT')
depends=('sdl2' 'curl' 'zlib')
makedepends=('cmake' 'ninja' 'python')
optdepends=('retroarch: run the bundled libretro core')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bcc47bb6d5f27470fb9443233c4361d09d6181292d3f0d7d0cd8ced3e2635b11')

build() {
  cmake -S "nano_j2me-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DNJ_BUILD_TESTS=OFF \
    -DNJ_MIDI_GM=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "nano_j2me-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
