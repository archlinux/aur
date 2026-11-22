# Maintainer: Austin Choi <austin.c.percussion@gmail.com>
pkgname=geas
pkgver=1.0.1
pkgrel=1
pkgdesc="Language for durable obligations: contracts with deadlines, remedies, and signals, enforced by a C runtime any language can load"
arch=('x86_64')
url="https://github.com/choice404/geas"
license=('MIT')
# geas shells out to cc to compile the C it emits, so a C compiler is a
# runtime dependency, not just a build one, and the compiler itself links
# libstdc++. The runtime's SQLite is vendored and compiled in, so the store
# adds nothing here.
depends=('gcc' 'glibc' 'libstdc++')
# The compiler is C++23 built by CMake; the g++ it needs comes with gcc above,
# which has to be 13 or newer for std::expected.
makedepends=('cmake')
conflicts=('geas-git' 'geas-bin')
source=("geas-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8b26a115a52186a67fd213f428b8d8fd95f85c775c75037c60f797d26cec9f80')

build() {
  cd "geas-$pkgver"
  make compiler runtime
}

check() {
  cd "geas-$pkgver"
  # The binary must agree with the package about what version it is
  test "$(target/bin/geas version)" = "geas $pkgver"
  # The front end and codegen goldens, the smoke walk, and two runtime gates,
  # under a minute
  make quick
}

package() {
  cd "geas-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 spec.md "$pkgdir/usr/share/doc/$pkgname/spec.md"
}
