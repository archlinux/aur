# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=meo-kde-1b2f4747b04ca76094689d94b8707f437ca8142b
pkgname=meo-icons-beta
pkgver=0.4.0
pkgrel=7
pkgdesc="Meo Symbols Material Design 3 icon theme (Beta channel)"
arch=('any')
conflicts=('meo-icons')
provides=('meo-icons=0.4.0')
url='https://github.com/QwQdoge/meo-kde'
license=('Apache-2.0')
depends=('breeze-icons' 'hicolor-icon-theme')
source=('meo-kde-1b2f4747b04ca76094689d94b8707f437ca8142b.tar.gz::https://codeload.github.com/QwQdoge/meo-kde/tar.gz/1b2f4747b04ca76094689d94b8707f437ca8142b')
sha256sums=('1d98dfe631144734d151b110f1707456a5e04e35176e17070a866300199b84e8')

package() {
  for theme in MeoSymbols MeoSymbolsDark; do
    install -d "$pkgdir/usr/share/icons/$theme"
    cp -a "$srcdir/$_srcdir/themes/icons/$theme/." "$pkgdir/usr/share/icons/$theme/"
  done
}
