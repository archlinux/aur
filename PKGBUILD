# Maintainer: schaap137 <dojo86@gmail.com>

pkgname=draai
pkgver=20260817
pkgrel=4
pkgdesc="Draai is a wrapper around mpc, making playing music from the commandline more enjoyable."
arch=('x86_64')
url='http://mdcc.cx/pub/draai/draai-latest/man/draai.html'
license=('GPL3')
depends=('mpc' 'zsh')
source=(http://mdcc.cx/pub/${pkgname}/${pkgname}-${pkgver}.tar.gz{,.asc})
sha512sums=('100d6f1126e8a7655df8d30612c45e5a5230a2274c998144c5d64b1d84a5c26bd2ffbff886329db40b7391c78e4d252b87f1169e04df27b6a8f23253567d01c6'
            'SKIP')
validpgpkeys=('B8FAC2E250475B8CE940A91957930DAB0B86B067') # Joost van Baal <joostvb@mdcc.cx>

package() {
  cd "$srcdir/$pkgname-$pkgver"
  ./setup --prefix="$pkgdir/usr" install
}

# vim:set ts=2 sw=2 et:

