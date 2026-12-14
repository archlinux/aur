# Maintainer: Noa <coolreader18 AT gmail DOT com>
# Contributor: snakeroot <cwa AT pipeline DOT com>

pkgname='hebcal'
pkgver=5.19.0
pkgrel=1
pkgdesc='A perpetual Jewish calendar'
arch=('any')
url='https://github.com/hebcal/hebcal'
license=('GPL-2.0-or-later')
makedepends=('go>=2:1.18' make)
source=("https://github.com/hebcal/hebcal/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9e87a0a81c3a55a3153d83da7a72b9c9fadd11654aef7bab0f3b608cd07e096d')
options=(!debug)

build() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  make all
# to specify default city at build time use "make DEFAULT_CITY=[CITY] all" See upstream github issue 244 
# available cities can be listed by running "$ hebcal cities"
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm 755 "$pkgname" -t "$pkgdir/usr/bin"
  install -Dm 644 NEWS.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm 644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm 644 "$pkgname".1 -t "$pkgdir/usr/share/man/man1"
}
