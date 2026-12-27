# Maintainer: SteamedFish <steamedfish@hotmail.com>

pkgname=libmirisdr6-git
pkgver=r210.134a7e9
pkgrel=4
pkgdesc="Support of Mirics MSi001 + MSi2500 SDR devices, including all SDRplay devices (git)"
arch=('x86_64' 'aarch64')
url="https://github.com/BertoldVdb/libmirisdr-6"
license=('GPL-2.0-or-later' 'GPL-3.0-or-later' 'MIT')
depends=('glibc' 'libstdc++' 'libusb' 'soapysdr')
makedepends=('cmake' 'git')
provides=('libmirisdr6' 'libmirisdr.so=5-64')
conflicts=('libmirisdr6' 'libmirisdr' 'libmirisdr4' 'libmirisdr5' 'libmirisdr-git' 'libmirisdr4-git' 'libmirisdr4-v1' 'libmirisdr5-git')
source=("git+https://github.com/BertoldVdb/libmirisdr-6.git")
md5sums=('SKIP')

pkgver() {
  cd "$srcdir/libmirisdr-6"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cmake -S "$srcdir/libmirisdr-6" -B build \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None \
    -DSOAPY_ROM_ON_CLOSE=ON
  cmake --build build
}

check() {
  "$srcdir/build/src/miri_test" --list > /dev/null
}

package() {
  DESTDIR="$pkgdir" cmake --install build --prefix /usr
  rm -f "$pkgdir/usr/lib/libmirisdr.a"
  # miri_test is a stateful hardware diagnostic (and embeds the build-tree module
  # path). It is built and run in check(), but not installed.
  rm -f "$pkgdir/usr/bin/miri_test"

  install -Dm644 "$srcdir/libmirisdr-6/COPYING" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  install -Dm644 "$srcdir/libmirisdr-6/debian/copyright" "$pkgdir/usr/share/licenses/$pkgname/copyright"
  install -Dm644 "$srcdir/libmirisdr-6/mirisdr.rules" "$pkgdir/usr/lib/udev/rules.d/99-mirisdr.rules"
}
