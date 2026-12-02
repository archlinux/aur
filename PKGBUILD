# Maintainer: Conrad Hoffmann <ch@bitfehler.net>

pkgname=hare-ev
pkgver=0.26.3.0
pkgrel=1
pkgdesc='Event loop for Hare'
arch=('any')
url='https://git.sr.ht/~sircmpwn/hare-ev'
license=('MPL-2.0')
depends=('hare')
source=("$pkgname-$pkgver.tar.gz::https://git.sr.ht/~sircmpwn/${pkgname}/archive/${pkgver}.tar.gz")
b2sums=('eb32c9d6ed2b1a4ff38450fc96bdc7378cbc6affa3038e5edb9e0d7c58f22a9dbaabfd4fff91bfda13217e7b4f2acccd6bca4a34f2d5a5b212566e193333aad2')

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
