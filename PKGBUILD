# Maintainer: Austin Choi <austin.c.percussion@gmail.com>
pkgname=geas
pkgver=1.23.1
pkgrel=1
pkgdesc="Language for durable obligations: contracts with deadlines, remedies, and signals, enforced by a runtime with a C ABI any language can load"
arch=('x86_64')
url="https://github.com/choice404/geas"
license=('MIT')
# geas shells out to cc to compile the C it emits, so a C compiler is a
# runtime dependency, not just a build one, and the compiler itself links
# libstdc++. The runtime's SQLite is vendored and compiled in, so the store
# adds nothing here.
depends=('gcc' 'glibc' 'libstdc++')
# The compiler and the runtime are C++23, the compiler built by CMake; the g++
# they need comes with gcc above, which has to be 13 or newer for
# std::expected. The runtime links nothing past libc.
makedepends=('cmake')
conflicts=('geas-git' 'geas-bin')
source=("geas-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2ab702b487df85dd676a763c6b311ad1c0478e1074d3e13f011d94554975e726')

build() {
  cd "geas-$pkgver"
  make compiler runtime
}

check() {
  cd "geas-$pkgver"
  # The binary must agree with the package about what version it is
  test "$(target/bin/geas version)" = "geas $pkgver"
  # The front end and codegen goldens, the smoke walk, and two runtime gates,
  # under a minute. The probe library the runtime gates preload is linked
  # shared, so it needs position independent code under makepkg's flags
  CFLAGS="$CFLAGS -fPIC" make quick
}

package() {
  cd "geas-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 spec.md "$pkgdir/usr/share/doc/$pkgname/spec.md"
}
