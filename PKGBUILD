# Maintainer:  charlie5 on #ada @ libera irc
# Contributor: Julian Leyh <julian@vgai.de>

pkgname=sphinxcontrib-adadomain
pkgver=26.1
pkgrel=2
pkgdesc="Adds Ada domain support to Sphinx."

arch=(any)
url=https://github.com/AdaCore/sphinxcontrib-adadomain
license=(BSD-2-Clause)
depends=(python-sphinx)
makedepends=(git python-build python-installer python-setuptools python-wheel)
optdepends=('libadalang: for parsing Ada declarations in the documented sources')

source=("git+$url.git#commit=9edb4cb25f76a5d7e489013e5e8264dc14e541d4")   # Branch 26.1.
sha256sums=(SKIP)


build()
{
  cd $srcdir/$pkgname

  python -m build --wheel --no-isolation
}


package()
{
  cd $srcdir/$pkgname

  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
