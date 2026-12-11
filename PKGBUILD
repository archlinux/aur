# Maintainer: ROllerozxa <rollerozxa@voxelmanip.se>
pkgname=hare-message
pkgver=0.26.3.0
pkgrel=1
pkgdesc='Internet message format implementation for Hare '
arch=('any')
url='https://git.sr.ht/~sircmpwn/hare-message'
license=('MPL-2.0')
depends=('hare')
source=("$pkgname-$pkgver.tar.gz::https://git.sr.ht/~sircmpwn/${pkgname}/archive/${pkgver}.tar.gz")
b2sums=('5a8b7bc4c72e454b45ac6718fe5e1bf71a21ec5a9d69bf33353513086328e4eade514a65497937c345f00e129da3bd749755d733763146c53d6c561486164837')

check() {
  cd "$pkgname-$pkgver"

  make check
}

package() {
  cd "$pkgname-$pkgver"

  make DESTDIR="$pkgdir" PREFIX=/usr install
}
