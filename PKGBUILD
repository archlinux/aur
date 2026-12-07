# Maintainer: Arthur McLain <mclain.it@gmail.com>
# Contributor: Nikhil Singh <nik.singh710@gmail.com>
pkgname=getnf
pkgver=0.5.0
pkgrel=1
pkgdesc='Command-line tool for installing Nerd Fonts'
url='https://github.com/getnf/getnf'
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/getnf/getnf/archive/v${pkgver}.tar.gz")
arch=('any')
license=('GPL-3.0-or-later')
makedepends=('git')
depends=('curl')
optdepends=('fzf: for "getnf -f" functionality')
sha256sums=('e87786aa409eac3f7d74c54bf7f358ef62b8d22686e26bf314b918b6718c617c')

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 getnf "$pkgdir/usr/bin/$pkgname"
  install -Dm644 man/getnf.1 "$pkgdir/usr/share/man/man1/$pkgname.1"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
