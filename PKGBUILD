pkgname="cuppajoe"
pkgver="0.9.4"
pkgrel="1"
pkgdesc="A hot cuppa joe"
url="https://github.com/Miroaja/cuppa"
arch=("x86_64" "aarch64" "armv7h")
license=("GPL-3.0-or-later")
depends=("ncurses" "libgcc" "libstdc++" "libgomp")
makedepends=("cmake" "gcc" "git")
source=("$pkgname::git+$url.git")
sha512sums=("SKIP")

build() {
  cmake -S "$pkgname" -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CXX_COMPILER=g++ \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCUPPA_WERROR=OFF \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
