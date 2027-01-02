# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=meo-kde-460fbe612ac0bb760e3467e4e147039b398e524e
pkgname=meo-icons-beta
pkgver=0.4.0
pkgrel=8
pkgdesc="Meo Symbols Material Design 3 icon theme (Beta channel)"
arch=('any')
conflicts=('meo-icons')
provides=('meo-icons=0.4.0')
url='https://github.com/QwQdoge/meo-kde'
license=('Apache-2.0')
depends=('breeze-icons' 'hicolor-icon-theme')
source=('meo-kde-460fbe612ac0bb760e3467e4e147039b398e524e.tar.gz::https://codeload.github.com/QwQdoge/meo-kde/tar.gz/460fbe612ac0bb760e3467e4e147039b398e524e')
sha256sums=('e8cbb7d37f187c529b1f014ceb6486ed3c4ee2d21ec11d1a3a5df17a2fe98471')

package() {
  for theme in MeoSymbols MeoSymbolsDark; do
    install -d "$pkgdir/usr/share/icons/$theme"
    cp -a "$srcdir/$_srcdir/themes/icons/$theme/." "$pkgdir/usr/share/icons/$theme/"
  done
}
