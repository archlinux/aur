# Maintainer: Conrad Hoffmann <ch@bitfehler.net>

pkgname=hare-http
pkgver=0.26.0.1
pkgrel=1
pkgdesc='HTTP support for Hare'
arch=('any')
url='https://git.sr.ht/~sircmpwn/hare-http'
license=('MPL-2.0')
depends=('hare' 'hare-ev')
source=("$pkgname-$pkgver.tar.gz::https://git.sr.ht/~sircmpwn/${pkgname}/archive/${pkgver}.tar.gz")
b2sums=('e5ecdbef6f70810f7e8aba3f1100902cd9146a4b32f447265a56813abc7a92a0ff5bd72eb591e3c855360adfc97626fa650dccca31ca2e536e47ae9d8cec2d80')

check() {
  cd "$pkgname-$pkgver"

  # remove '-Wl,' prefix if present, since it is only required when
  # the linker is invoked indirectly. Keeping it will cause the linker to
  # fail.
  export LDFLAGS=${LDFLAGS#"-Wl,"}

  make check
}

package() {
  cd "$pkgname-$pkgver"

  make DESTDIR="$pkgdir" PREFIX=/usr install
}
