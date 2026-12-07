# Maintainer:  charlie5 on #ada @ libera irc
# Contributor: Julian Leyh <julian@vgai.de>

pkgname=sphinxcontrib-adadomain
pkgver=26.1
pkgrel=1
pkgdesc="Adds Ada domain support to Sphinx."

arch=(any)
url=https://github.com/AdaCore/sphinxcontrib-adadomain
license=(BSD-2-Clause)
depends=(python-sphinx)
makedepends=(git python-setuptools)
optdepends=('libadalang: for parsing Ada declarations in the documented sources')

source=("git+$url.git#branch=26.1")
sha256sums=(SKIP)


package()
{
  cd $srcdir/$pkgname
  
  python setup.py install --root="$pkgdir/" --optimize=1

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
