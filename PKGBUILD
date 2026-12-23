# Maintainer:
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>

_pkgname="fish-autopair"
pkgname="$_pkgname"
pkgver=2.1.0
pkgrel=1
pkgdesc="Auto-complete matching pairs in the Fish command line"
url="https://github.com/jorgebucaran/autopair.fish"
license=('MIT')
arch=('any')

depends=('fish>=4.1')
makedepends=('git')

conflicts=('fish-pisces')

_pkgsrc="$_pkgname"
source=("$_pkgsrc"::"git+$url.git#tag=$pkgver?signed")
sha256sums=('f08b102a2cb53c11fe578b71dfd5803ed4212ac9069f68dd29a047f5d79c4e7e')
validpgpkeys=('CA88B7CBEDCEE375F2376C53E54BA3C0E646DB30')

package() {
  cd "$_pkgsrc"
  install -Dm644 conf.d/autopair.fish -t "$pkgdir/usr/share/fish/vendor_conf.d/"
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
